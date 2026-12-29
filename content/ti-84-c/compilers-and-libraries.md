---
title: Compilers, Alternatives & Libraries for TI-84+ C
---

# Compilers, Alternatives & Libraries

`z88dk` is the only actively maintained C toolchain with out-of-the-box support for the monochrome TI-84+ (Z80). Inside `z88dk`, you get a choice between **two C compilers** — `sccz80` and `zsdcc`.

**Short recommendation:** Use **`zsdcc`** (`-compiler=sdcc -SO3 -Cs--reserve-regs-iy`) as your default for smaller, tighter code and struct-by-value support. Reach for **`sccz80`** when you want the fastest possible compile times during rapid prototyping.

## `sccz80` vs. `zsdcc` (Inside `z88dk`)

Both compilers target the same `+ti83p` runtime and libraries, so you can switch between them with a single `-compiler=` flag.

| Feature | `z88dk-sccz80` (`-compiler=sccz80`) | `z88dk-zsdcc` (`-compiler=sdcc`) |
| --- | --- | --- |
| **Lineage** | `z88dk`'s native compiler (extended Small-C) | Patched fork of SDCC (Z80-only) |
| **C standard** | Near C90 with extensions; **no `long long`** | Higher C compliance; supports `long long` (bulky on Z80) |
| **C99 loop headers** | Supported (`for (uint8_t i = 0; ...)`) | Supported (`for (uint8_t i = 0; ...)`) |
| **Struct by value** | **Fails** (`Cannot assign to aggregate`) | **Supported** (pass and return) |
| **Compound literals** | Not supported (`(Pt){1,2}`) | Not supported (`(Pt){1,2}`) |
| **Optimisation flags** | `-O1`, `-O2` (default), `-O3` (`copt` peephole) | `-SO0`–`-SO3` (SDCC peephole); `--opt-code-size` |
| **Frame pointer** | None (`SP`-relative with runtime helpers) | `IX` frame pointer (compact local indexing) |
| **8-bit argument packing** | 2 bytes per argument (`__smallc` slots) | 1 byte per `uint8_t` argument |
| **Code size (user code)** | Baseline (`632 B` on our 8-entity benchmark) | **26.6% smaller** (`464 B` with `-SO3`) |
| **Compile speed** | **~2.3–2.7× faster** (`262–269 ms`) | Slower (`605–737 ms`) |
| **`IY` register safety** | Does not emit `IY` in C code | Pass `-Cs--reserve-regs-iy` as a safety belt |

::: details Known `sccz80` quirks to watch out for
- `sccz80` does not support 64-bit `long long` integers.
- Some Z80 projects have reported `sccz80` codegen bugs with ternary expressions (`cond ? a : b`) always taking the false branch.
- `sccz80` cannot pass or return structs by value — use pointers instead if you need both compilers to build your code.
:::

## Calling Conventions

When mixing C with assembly (or calling into another Flash page), choose the calling convention that avoids stack juggling:

- **`__z88dk_fastcall`:** Passes a single argument (up to 32 bits) directly in registers (`L` / `HL` / `DEHL`) with zero stack setup. Works identically on both `sccz80` and `zsdcc`, making it the best choice for assembly helpers and Flash page trampolines.
- **`__z88dk_callee`:** The called function cleans up stack parameters instead of the caller, saving a few bytes at every call site.
- **`__sdcccall(1)`** (SDCC 4.1.12+ default; revert with `--sdcccall 0`):
  - **Returns:** 8-bit in `A`, 16-bit in `DE`, 24-bit in `LDE`, 32-bit in `HLDE`. Larger values and structs return through a hidden caller pointer.
  - **Arguments (non-variadic):** First argument uses `A` (8-bit), `HL` (16-bit), or `HLDE` (32-bit). Second argument uses `L` (8-bit, if first is in `A`) or `DE` (16-bit, if first is in `A`/`HL`). Remaining arguments, variadic arguments, and structs go on the stack right-to-left.

## Watch Out for `IY` on `+ti83p`

TI-OS reserves **`IY`** to point to system `flags` at **`$89F0`**. Every TI-OS `bcall` and the Mode 1 interrupt handler rely on `IY = $89F0`.

Unlike some other `z88dk` targets (`rc2014`, `zx`, `cpm`), `+ti83p` does **not** pass `--reserve-regs-iy` automatically in `ti83p.cfg`. Pass **`-Cs--reserve-regs-iy`** to `zcc` (note `-Cs`, not `-Cc`, so the flag reaches `zsdcc`). Even then, keep `push iy / ld iy, 0x89F0 / ... / pop iy` around inline `bcall` blocks for safety.

## Other C Compilers & Toolchains

If you're searching for TI-84+ C compilers online, you'll run into several tools meant for *different* calculators or older systems.

::: warning Don't confuse CEdev or GCC4TI with monochrome TI-84+
- **CEdev (`ez80-clang`)** targets the **TI-84+ CE / TI-83 Premium CE** (24-bit eZ80 CPU, 320×240 colour LCD). Its binaries, headers, and libraries **cannot** run on the monochrome Z80 TI-84+.
- **TIGCC / GCC4TI** targets the **Motorola 68000** calculators (TI-89, TI-89 Titanium, TI-92+, V200). Different CPU entirely.
:::

| Compiler / Toolchain | Target CPU | Monochrome TI-84+ viability | Notes |
| --- | --- | --- | --- |
| **`z88dk` (`sccz80` / `zsdcc`)** | Z80 | **Recommended** | Built-in `+ti83p` CRT, `.8xp` packager, and signed `.8xk` Flash App builder. |
| **Standalone SDCC** | Z80 (generic) | Viable (DIY) | Modern optimizer, but requires a custom `crt0`, linker flags, TI-OS `bcall` wrappers, and `.8xp` packager. |
| **Small-C / TI-83/86 SmallC** | Z80 | Obsolete | Late-1990s DOS utilities (`8xccb5.zip`). Tiny C subset, unmaintained for ~25 years. |
| **LLVM-Z80** | Z80 / SM83 | Experimental | Active LLVM fork (`llvm-mos` lineage), no built-in TI-84+ CRT or packager yet, very large host binaries. |
| **HI-TECH C / BDS C / ACK** | Z80 (CP/M) | Not practical | Legacy CP/M compilers with no TI-OS runtime or `.8xp` tooling. |
| **CEdev (`ez80-clang`)** | eZ80 (24-bit) | **Incompatible** | TI-84+ CE only. |
| **TIGCC / GCC4TI** | Motorola 68000 | **Incompatible** | TI-89 / TI-92+ / V200 only. |

## Existing TI-84+ (Z80) C Libraries

Be realistic about libraries before starting a big project: there is **no monochrome Z80 equivalent** to CEdev's `graphx`, `keypadc`, or `fileioc`.

**What `z88dk` ships for `+ti83p`:**
- **`<stdio.h>` & VT-ANSI terminal:** Cross-platform console output with configurable column widths (`12, 13, 16, 19, 24, or 32` via `-pragma-define:ansicolumns=24`). Convenient for quick tools, but heavy for tight RAM budgets.
- **Grayscale (`<gray.h>` / `tigray83p`):** Historical grayscale support for RAM programs. Disallowed in Flash Apps (`ti83papp_crt0.asm`), and incompatible with 15 MHz `GimmeSpeed` without a custom high-speed IM2 interrupt.
- **Ion `FastCopy` (`cpygraph`):** Embedded automatically under `-subtype=asm` for copying `plotSScreen` (`$9340`–`$963F`) to the LCD.
- **Inline `bcall` wrappers:** No complete high-level C wrapper exists for every TI-OS routine; call ROM routines with a small inline assembly block or `#define` macro.
- **Not included on TI-84+:** `sp1` (the `z88dk` sprite engine) targets the **ZX Spectrum and clones**, not `+ti83p`.

**What the community archive has:**
- On `ticalc.org` (`pub/83plus/asm/libs/`), third-party monochrome libraries (`xLib`, `Celtic III`, `SpriteLib`, `Zedd`, `AVLIB`, `Doors CS`) target **Assembly, Axe, or TI-BASIC**, not C. For sprites, tiles, and direct keypad polling, plan to write small `__z88dk_fastcall` helpers.

### Wrapping Existing Z80 Assembly Libraries

You can still call third-party Z80 assembly routines from C with a thin wrapper:

- **Source-code `.asm` / `.inc` libraries** (such as `SpriteLib`, fast-copy, tilemap, decompression, or fixed-point math routines) can be linked straight into your `zcc` build behind a 5–15 line `__z88dk_fastcall` or `__z88dk_callee` shim that loads the registers the library expects and moves the return value into `HL` (or `L`). When porting a library into `z88dk-z80asm`, check three things: assembler directive differences (`SECTION code_user`, `PUBLIC`, `defb`/`defw`), preserving `IX` (`zsdcc` frame pointer) and `IY = $89F0` (TI-OS flags), and ensuring the library's scratch RAM does not collide with `z88dk`'s `statVars` interrupt table (`$8A3A`–`$8C4C`) or a Flash App's **BSS** (zero-initialised global/`static` variables) at `$9872`. For multi-argument routines, passing a pointer to a small `struct` via `__z88dk_fastcall` keeps the ABI identical across both `sccz80` and `zsdcc`.
- **Shell jump-table libraries** (`Ion`, `MirageOS`, `Doors CS`) can be wrapped if you target that shell subtype (e.g., `-subtype=ion`), though users must have that shell installed.
- **TI-BASIC parser-hook apps** (`xLib`, `Celtic III`) intercept TI-BASIC calls and are not designed to be linked into native C code.
- **Calling Flash App libraries *from* TI-BASIC:** If you want to go the other direction and expose routines from your Flash App to TI-BASIC programs, see [Writing a Flash App That Intercepts `OpenLib(` and `ExecLib`](/ti-84-asm/writing-execlib-flash-apps) and [Calling Flash App Libraries with `OpenLib(` and `ExecLib`](/ti-basic/openlib-and-execlib).

Next: see exact byte counts and hybrid wrapper patterns in [Code Size, Bloat Myths & Hybrid C + Assembly](/ti-84-c/size-benchmarks-and-hybrid).
