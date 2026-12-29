# Ticket 58b — Monochrome TI-84+ (Z80) C Ecosystem & Libraries Survey

### Executive Summary + Action Steps

- **Primary viable toolchain:** **`z88dk`** is the only mature, actively maintained C toolchain with out-of-the-box target support (`+ti8x`) for the monochrome **TI-83+ / TI-84+ (Z80 CPU)**, shipping two C compilers: **`sccz80`** (native Small-C derivative, near C90) and **`zsdcc`** (patched SDCC fork, Z80-only) ([z88dk GitHub README](https://github.com/z88dk/z88dk?ref=retrofun.pl), [platform:ticalc](https://www.z88dk.org/wiki/doku.php?id=platform:ticalc)).
- **Hardware constraint separation:** Do not confuse the monochrome Z80 **TI-84+** with the eZ80 **TI-84+ CE** (`CEdev` / `ez80-clang` targets 24-bit eZ80 ADL mode and explicitly does *not* support monochrome TI-84+ models) ([CEdev Hardware Overview](https://ce-programming.github.io/toolchain/v10.1/static/hardware.html), [CE-Menu-Locker](https://github.com/Lord-Funion/CE-Menu-Locker)) or the Motorola 68k **TI-89 / TI-92+ / V200** (`TIGCC` / `GCC4TI`) ([GCC4TI Info](https://debrouxl.github.io/gcc4ti/info.html)).
- **Top practitioner traps on `+ti8x`:**
  1. **`IY` register reservation:** TI-OS reserves `IY` to point to system `flags` at `$89F0h` for `bcall`s and the ~140 Hz Mode 1 interrupt ([tilibs romdump.z80](https://github.com/debrouxl/tilibs/blob/master/libticalcs/trunk/src/romdump_84p_usb/romdump.z80), [ASMin28Days Day 23](https://tutorials.eeems.ca/ASMin28Days/lesson/day23.html)).
  2. **Stdio bloat:** Default `printf()` pulls in >2,000 bytes for a simple hello world; switching to `cputs()` drops the binary to **414 bytes** ([z88dk Issue #1622](https://github.com/z88dk/z88dk/issues/1622)).
  3. **`.8xp` packager quirks:** Historical `appmake +ti8x` issues around the `AsmPrgm` `$BB $6D` token bytes, header lengths, and `-Cz--altfmt` broke direct `Asm(prgmNAME)` / Wabbitemu / TI Connect loading (note: Issue #1622 was closed after commit `563cdef` adjusted `base_size` and token handling) ([z88dk Issue #1622](https://github.com/z88dk/z88dk/issues/1622), [z88dk Issue #984](https://github.com/z88dk/z88dk/issues/984)).
  4. **8,811-byte RAM execution limit:** Executing RAM code above `$BFFF` crashes the calculator on TI-83+/84+ unless using a shell or Flash app ([Mimas Manual](https://f.eeems.ca/Resources/program%20readmes/Mimas/manual.html), [Omnimaga](https://www.omnimaga.org/the-axe-parser-project/sprite-helpers/60/)).

**Action Steps:**
1. **Standardize on `z88dk` `+ti8x` (classic library)** for monochrome Z80 builds; empirically benchmark both `sccz80` and `zsdcc` in Ticket 59 and verify `IY` safety live in `ti84emu`.
2. **Test `stdio` vs lean I/O** (`-pragma-define:CRT_ENABLE_STDIO=0`, `cputs()`, `printk()`, direct TI-OS `bcall(_PutS)`).
3. **Verify `.8xk` Flash app (`ti8xk`) & multi-page banking** directly on our installed `z88dk` in Ticket 61.

---

### 1. `z88dk`'s Two Compilers (`sccz80` vs `zsdcc`)

| Attribute | `z88dk-sccz80` | `z88dk-zsdcc` | Source |
| :--- | :--- | :--- | :--- |
| **Architecture & Lineage** | `z88dk`'s native C compiler; Small-C lineage extended by `z88dk` | `z88dk`'s patched fork of SDCC (some changes later upstreamed into SDCC) | [z88dk GitHub README](https://github.com/z88dk/z88dk?ref=retrofun.pl), [z88dk Forum t=11444](https://z88dk.org/forum/viewtopic.php?t=11444) |
| **Target CPUs** | Z80 and 8085 (where applicable) | Z80-class only | [z88dk GitHub README](https://github.com/z88dk/z88dk?ref=retrofun.pl) |
| **C Standard / Features** | Near C90 with extensions; **does NOT support `long long` (64-bit int)** | Higher C compliance; supports `long long` (inlined, bloaty: e.g., 25B to zero, 72B to add) | [z88dk GitHub README](https://github.com/z88dk/z88dk?ref=retrofun.pl), [z88dk Forum t=9265](https://z88dk.org/forum/viewtopic.php?t=9265) |
| **Compile Speed** | Fast (favored for rapid development/prototyping) | Significantly slower, especially with high `--max-allocs-per-node` (default `3000`, upper bound `~200000`) | [z88dk Forum t=11444](https://z88dk.org/forum/viewtopic.php?t=11444), [z88dk temp:front](https://www.z88dk.org/wiki/doku.php?id=temp:front) |
| **Backend / Peephole** | `copt` peephole rules `-O1`/`-O2` (default)/`-O3`, assembled by `z80asm` | SDCC peephole rules `-SO0`..`-SO3`; translates `asz80` syntax to Zilog syntax for `z80asm` | [z88dk temp:front](https://www.z88dk.org/wiki/doku.php?id=temp:front) |
| **Library Compatibility** | Default for many `classic` and `newlib` recipes | Classic can mix `sccz80` & `zsdcc` objects more freely; `newlib` requires one compiler per link | [z88dk GitHub README](https://github.com/z88dk/z88dk?ref=retrofun.pl) |
| **Alternate note** | `z88dk` also ships `z88dk-80cc` (`-compiler=80cc`), `-compiler=multi`, and experimental `ez80-clang` | Selected via `-clib=sdcc_iy` (preferred on targets that allow it) or `-clib=sdcc_ix` | [z88dk GitHub README](https://github.com/z88dk/z88dk?ref=retrofun.pl) |

**Calling Conventions (Z80):**
- **`__sdcccall(1)`** (SDCC 4.1.12+ default; `--sdcccall 0` reverts):
  - **Return values:** 8-bit in `A`, 16-bit in `DE`, 24-bit in `LDE`, 32-bit in `HLDE`; larger values / `struct` / `union` via hidden caller pointer ([SDCC_MSX_fR3eL Issue #5](https://github.com/mvac7/SDCC_MSX_fR3eL/issues/5), [SDCC User Guide](https://sdcc.sourceforge.net/doc/sdccman.pdf)).
  - **Parameters (non-variadic):** 1st param: 8-bit in `A`, 16-bit in `HL`, 32-bit in `HLDE`. 2nd param: if 1st in `A` and 2nd is 8-bit -> `L`; if 1st in `A`/`HL` and 2nd is 16-bit -> `DE`. Remaining params on stack right-to-left. Variadic functions and `struct`/`union` params pass on the stack ([SDCC_MSX_fR3eL Issue #5](https://github.com/mvac7/SDCC_MSX_fR3eL/issues/5)).
- **`__z88dk_fastcall`:** Single parameter <=32 bits passed in registers (matches `__sdcccall(0)` return value) ([SDCC_MSX_fR3eL Issue #5](https://github.com/mvac7/SDCC_MSX_fR3eL/issues/5), [SDCC User Guide](https://sdcc.sourceforge.net/doc/sdccman.pdf)).
- **`__z88dk_callee`:** Callee cleans up stack parameters instead of caller; combinable with `__smallc`, `__sdcccall(0)`, or `__sdcccall(1)` ([SDCC_MSX_fR3eL Issue #5](https://github.com/mvac7/SDCC_MSX_fR3eL/issues/5)).

**Critical TI-84+ `IY` Register Conflict:**
- TI-OS reserves **`IY`** to point to system `flags` at **`$89F0h`**; both `bcall` ROM routines and the default ~140 Hz Mode 1 interrupt (`$0038`) rely on `IY` ([tilibs romdump.z80](https://github.com/debrouxl/tilibs/blob/master/libticalcs/trunk/src/romdump_84p_usb/romdump.z80), [ASMin28Days Day 23](https://tutorials.eeems.ca/ASMin28Days/lesson/day23.html)).
- In `z88dk`'s SDCC modes:
  - **`-clib=sdcc_ix`:** Library uses `IX`, which conflicts with SDCC's `IX` frame pointer (requiring save/restore overhead).
  - **`-clib=sdcc_iy`:** Library uses `IY` and automatically passes **`--reserve-regs-iy`** so SDCC does not allocate `IY` (smaller executables when `IX` doesn't need saving) ([z88dk temp:front](https://www.z88dk.org/wiki/doku.php?id=temp:front)).
  - **Caveat:** Even with `--reserve-regs-iy`, practitioners on the `z88dk` forums have reported cases where SDCC/library code could still modify `IY` ([z88dk Forum t=10020](https://z88dk.org/forum/viewtopic.php?t=10020)). On TI-84+, if user code or libraries touch `IY`, interrupts **must** be disabled (`DI`) or `IY` restored to `$89F0h` before calling any TI-OS `bcall` or re-enabling interrupts.

**Known Bugs / Codegen Notes:**
- `z88dk` explicitly states general C-on-Z80 overhead: *"C compiled code is in general three to five times larger and slower than hand-assembled code"*, which is why `z88dk` relies on assembly-written libraries ([z88dk temp:front](https://www.z88dk.org/wiki/doku.php?id=temp:front)).
- `sccz80` lacks `long long` ([z88dk Forum t=9265](https://z88dk.org/forum/viewtopic.php?t=9265)), and at least one real-world 2026 Z80 project warns of an `sccz80` codegen bug with ternary expressions (`cond ? a : b`) always producing the false branch ([zx3-drive-tester AGENTS.md](https://github.com/corbym/zx3-drive-tester/blob/main/AGENTS.md)).

**`+ti8x` Subtypes & `.8xk` Flash App Support:**
- Supported `-startup=` / `-subtype=` modes on `+ti8x`:
  - `-startup=1` (default): **Ion**
  - `-startup=2` (`-subtype=mirage`): **MirageOS** (without quit key)
  - `-startup=4` (`-subtype=tse`): **TSE Kernel**
  - `-startup=10` (`-subtype=asm`): **`Asm(`** executable (nostub, runs directly from TI-OS via `Asm(prgmNAME)`) ([platform:ticalc](https://www.z88dk.org/wiki/doku.php?id=platform:ticalc), [z88dk Issue #1622](https://github.com/z88dk/z88dk/issues/1622)).
- Shell metadata pragmas: `#pragma string name <name>`, `#pragma data icon ...`, `#pragma data mirage_icon <30 bytes>`, `#pragma output GimmeSpeed` (switches SE models to 15 MHz on supported ROMs) ([platform:ticalc](https://www.z88dk.org/wiki/doku.php?id=platform:ticalc), [z88dk previous/application.html](https://z88dk.org/previous/application.html)).
- **`.8xk` Flash App (`ti8xk`):** `z88dk/src/appmake/appmake.h` explicitly includes **`ti8xk`** (`"Creates a .8xk file. This is for ti83p/ti84p flash apps. Requires to use the 83/84 app crt"`, disabled for msbuild) ([z88dk appmake.h](https://github.com/z88dk/z88dk/blob/master/src/appmake/appmake.h)).

---

### 2. Other C Compilers for Monochrome TI-84+ (Z80)

| Compiler / Toolchain | Target CPU / Platform | Viability for Monochrome TI-84+ (Z80) | Key Pros / Cons & Notes | Source |
| :--- | :--- | :--- | :--- | :--- |
| **Standalone SDCC** | Z80 (generic) | **Viable (DIY)** | Better ANSI C / optimizer than Small-C; used in custom projects (e.g. `GlassOS`, `tisdcc`). **Con:** You must supply your own `crt0.s`, linker flags (`--no-std-crt0 --code-loc`), TI-OS headers/bcall wrappers, and `.8xp` packager. | [Omnimaga](https://www.omnimaga.org/general-calculator-help/ti-84-os-language/), [Omnimaga Small-C](https://www.omnimaga.org/calculator-c-language/small-c-confused/) |
| **Small-C / TI-83/86 SmallC** | Z80 (TI-82/83/86) | **Obsolete (Historical)** | Late-1990s DOS utilities (`8xccb5.zip` Beta 5, 1999; `accash.zip` TI-82). Only a tiny subset of C; unmaintained for ~25 years; superseded by `z88dk`. | [ticalc.org DOS ASM Utils](https://www.ticalc.org/pub/dos/asm/), [ticalc.org mail archive](https://www.ticalc.org/archives/oldmail/assembly-86/2000_November/msg00037.html) |
| **CEdev (`ez80-clang` / LLVM)** | eZ80 (24-bit ADL) | **NOT compatible** | Targets **TI-84+ CE / TI-83 Premium CE** only. Incompatible CPU mode, memory map, and 320x240 color LCD. | [CEdev Hardware Overview](https://ce-programming.github.io/toolchain/v10.1/static/hardware.html), [CE-Menu-Locker](https://github.com/Lord-Funion/CE-Menu-Locker) |
| **TIGCC / GCC4TI** | Motorola 68000 | **NOT compatible** | Targets **TI-89, TI-89T, TI-92+, V200** only (different ISA entirely). | [GCC4TI Info](https://debrouxl.github.io/gcc4ti/info.html), [GCC4TI GitHub](https://github.com/debrouxl/gcc4ti) |
| **LLVM-Z80** | Z80 / SM83 | **Experimental / DIY** | Active LLVM fork (based on `llvm-mos`) offering Small-C-compatible ABI option and local-to-global optimization. No built-in TI-84+ CRT/packager yet; multi-hundred MB binaries. | [r/Compilers LLVM-Z80](https://www.reddit.com/r/Compilers/comments/1xukomg/introduce_llvm_z80_backend/) |
| **HI-TECH C / BDS C / ACK** | Z80 (CP/M / generic) | **Not practical** | Legacy CP/M or retro compilers; no TI-OS runtime, headers, or `.8xp` support. | [z80.info](http://www.z80.info/z80sdt.htm), [CROSS-CHASE](https://github.com/miguelqvd/CROSS-CHASE) |

---

### 3. Existing TI-84+ (Z80) C Libraries

- **Built-in `z88dk` `+ti8x` libraries:**
  - **`<stdio.h>` / VT-ANSI terminal:** Provides cross-platform console output with configurable column widths (`12, 13, 16, 19, 24, or 32` via `-pragma-define:ansicolumns=24`) ([platform:ticalc](https://www.z88dk.org/wiki/doku.php?id=platform:ticalc)).
  - **Grayscale (`<gray.h>` / `tigray83p`):** Historical `z88dk` grayscale library support (`doc/ti.txt` lists `tigray82`/`tigray83`/`tigray83p`); note incompatibility with 15 MHz `GimmeSpeed` without a high-speed IM2 interrupt ([z88dk previous/application.html](https://z88dk.org/previous/application.html), [z88dk Forum t=3243](https://z88dk.org/forum/viewtopic.php?t=3243)).
  - **ROM `bcall` access:** No complete high-level C wrapper for all TI-OS catalog/math routines exists out of the box; developers use inline assembly macros like `#define bcall(romcall) asm("rst $28\ndefw "#romcall)` ([z88dk Forum t=5788](https://z88dk.org/forum/viewtopic.php?t=5788), [Stack Overflow 15665621](https://stackoverflow.com/questions/15665621/ti-84-call-a-function-from-the-catalog-with-z88dk)).
  - **`sp1` sprite engine:** Targeted at **ZX Spectrum and clones** (`include/arch/zx/sprites/sp1.h`), *not* documented as a `+ti8x` library ([Classic-Overview.md](https://github.com/pombredanne/https-github.com-z88dk-z88dk.wiki-/blob/master/Classic-Overview.md), [FreshPorts z88dk](https://www.freshports.org/devel/z88dk)).
- **Community / Third-party TI-83+/84+ libraries:**
  - The monochrome TI-83+/84+ library archive on `ticalc.org` (`pub/83plus/asm/libs/`) is overwhelmingly **Assembly, Axe, and TI-BASIC** libraries (e.g., `xLib`, `Celtic III`, `SpriteLib`, `Zedd`, `AVLIB`, `Doors CS`), not C libraries ([ticalc.org 83plus asm libs](https://www.ticalc.org/pub/83plus/asm/libs/)).
  - There is **no monochrome Z80 equivalent** to the modern CEdev C library ecosystem (`graphx`, `keypadc`, `fileioc`).

---

### 4. Practitioner Traps & Historical "C Is Too Bloated" Context

- **8,811-byte RAM execution limit:** Standard TI-83+/84+ assembly/C programs run in RAM cannot execute code above `$BFFF` (8,811 bytes max executable code on TI-83+ without shell/app workarounds) ([Mimas Manual](https://f.eeems.ca/Resources/program%20readmes/Mimas/manual.html), [Omnimaga](https://www.omnimaga.org/the-axe-parser-project/sprite-helpers/60/)). Note: data can exceed this limit, or you can target a Flash app (`.8xk`) or shell.
- **`printf()` bloat vs lean I/O:** In `z88dk`, a minimal hello world using `printf()` produces **>2,000 bytes**, whereas switching to **`cputs()`** shrinks the binary to **414 bytes**. Additional trims documented by `z88dk` maintainers:
  - `#pragma printf ""` (strip unused formatters)
  - `-pragma-define:CRT_ENABLE_STDIO=0` and use `printk()`
  - `-pragma-define:CRT_INITIALIZE_BSS=0` (skip zeroing BSS if unneeded) ([z88dk Issue #1622](https://github.com/z88dk/z88dk/issues/1622)).
- **`.8xp` header & `$BB $6D` token pitfalls:** Historically, `z88dk` Issue #984 and #1622 documented `appmake +ti8x` emitting malformed `.8xp` headers or omitting the 2-byte `AsmPrgm` token (`$BB $6D`), causing `ERR: INVALID` or transfer errors (`8C010001`) in Wabbitemu and TI Connect. Issue #1622 was closed after commit `563cdef` adjusted `base_size` ([z88dk Issue #1622](https://github.com/z88dk/z88dk/issues/1622), [z88dk Issue #984](https://github.com/z88dk/z88dk/issues/984)).
- **`IY` corruption crashes:** TI-OS expects `IY = $89F0h` during `bcall`s and Mode 1 interrupts. Any C library or compiler output that alters `IY` while interrupts are enabled crashes the calculator ([ASMin28Days Day 23](https://tutorials.eeems.ca/ASMin28Days/lesson/day23.html), [z88dk Forum t=10020](https://z88dk.org/forum/viewtopic.php?t=10020)).
- **Shadow registers & Mode 2 interrupt quirks:** TI-OS's `$0038` Mode 1 ISR swaps shadow registers with `EX AF, AF'` and `EXX`. In Mode 2 ISRs, TI hardware puts random bits in bits 7-6 and `%111111` in bits 5-0 (requiring a 257-byte vector table or 4 specific entries in `appBackUpScreen`), and failing to restore `IM 1` / re-enable port 3 crashes on exit ([ASMin28Days Day 23](https://tutorials.eeems.ca/ASMin28Days/lesson/day23.html), [z80 Heaven Interrupts](https://z80-heaven.wikidot.com/interrupts)).
- **`static` vs stack locals on Z80:** Converting small scalar locals to `static` avoids `IX` frame-pointer setup overhead on Z80, reducing code size in many functions ([z88dk Forum t=8892](https://z88dk.org/forum/viewtopic.php?t=8892&start=25)). However, making large `struct` locals `static` can actually *increase* code size under `sccz80` `-SO3` ([zx3-drive-tester AGENTS.md](https://github.com/corbym/zx3-drive-tester/blob/main/AGENTS.md)).
