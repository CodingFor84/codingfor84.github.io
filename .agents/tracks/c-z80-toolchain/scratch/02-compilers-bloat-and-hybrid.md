# Ticket 59: Empirical Compiler, Bloat & Hybrid C+ASM Benchmarks (Monochrome TI-84+ Z80)

**Date:** 2026-12-29  
**Toolchain:** `z88dk` `v26997-37960a1a59-20261111` (`+ti83p -subtype=asm`), `sccz80`, `zsdcc` (`-compiler=sdcc`), `spasm` + `ti83plus.inc`  
**Verification:** Live execution in `ti84emu 0.2.0` (`--load-mode link --auto-wait`) with TI-84+ OS `2.55MP` ROM (`ti84plus.rom`)  
**Workspace:** `$HOME/work/c-exp-t59/` (isolated outside the git repo)

---

## Executive Summary

1. **CRT floor (`01_empty`)**: Classic `+ti83p -subtype=asm` carries a **395–400 B** baseline CRT (`fputc_cons(12)` screen clear, `IM 2` interrupt wrapper, and Ion `FastCopy` helper). Adding **`-pragma-define:CRT_ENABLE_STDIO=0`** cuts **115 B** (`__sgoioblk` removed), dropping the C floor to **280 B** (`sccz80`) / **285 B** (`zsdcc`) vs **3 B** raw (`79 B` `.8xp`) for bare `spasm` (`ret`).
2. **Output bloat (`02_hello`)**: Integer `printf("HELLO %d\n", 42)` costs **+977 to +987 B** over the default CRT (**1,377–1,382 B** raw). Stepping down to `puts` (**626 B**), `cputs` (**436 B**), or a tiny TI-OS `bcall(_PutS)` inline ASM helper (**307–309 B**, only **+22 B** over empty nostdio!) eliminates **77%** of total program size. Raw `spasm` `bcall(_PutS)` is **27 B** raw (`106 B` `.8xp`).
3. **Codegen winner (`03_constructs`)**: On realistic C without `stdio.h` (8-entity struct array, `if/else if/else`, `for`/`while`, 1–3 arg calls, 4 ticks), **`zsdcc -SO3`** beats `sccz80 -O3` by **163 B** (**749 B** vs **912 B** raw; **464 B** vs **632 B** user code over CRT — **26.6% smaller**) because `zsdcc` packs `uint8_t` args, uses 2-byte `jr` instead of 3-byte `jp`, inlines sign-extension/comparisons instead of calling `l_gcharsp`/`l_gt`/`l_gintspsp`, and uses `IX` frame pointers instead of `SP` stack juggling. Hand-written `spasm` ASM is **223 B** raw (**51.9% smaller** than `zsdcc -SO3` user code). All 7 builds produced the exact verified checksum **`0x0BFA` (`3066`)** at `appBackUpScreen` (`$9872`).
4. **Hybrid C + ASM (`04_hybrid`)**: Both inline `__asm ... __endasm;` and linked `.asm` via `__z88dk_fastcall` (single arg in `HL`/`L`, zero stack overhead) work identically across **both** `sccz80` and `zsdcc`. A linked 14-byte `LDIR` framebuffer fill drops `pure_c_fill` from 347 B → **300 B** (`sccz80`) and 312 B → **299 B** (`zsdcc`), verified live in `plotSScreen` (`$9340`–`$963F`).
5. **Compile-time & quirks**: `sccz80` compiles **~2.3–2.7× faster** (262–269 ms vs 605–737 ms on `03_constructs`). Both support C99 `for (uint8_t i = 0; ...)` and place `const` arrays in `rodata_compiler`. Neither emits `IY` references in C codegen. `zsdcc` supports struct-by-value pass/return (`sccz80` fails with `Cannot assign to aggregate`), though neither supports C99 compound literals `(Pt){1,2}`.

### Action Steps
- **Default for new C games/tools**: Start with `zcc +ti83p -subtype=asm -compiler=sdcc -SO3 -pragma-define:CRT_ENABLE_STDIO=0 -create-app`.
- **Avoid `stdio.h` `printf`** in tight RAM budgets; use TI-OS `bcall(_PutS)` / custom hex/decimal formatter or `cputs` only when needed.
- **Keep hot paths in linked `.asm` (`__z88dk_fastcall`)** for framebuffer fills, sprite blits, and tilemaps; keep game state, menus, and logic in `zsdcc` C.
- **Use uppercase alphanumeric ≤8-char filenames** for `.8xp` builds (underscores in `spasm -E` output names cause `ERR:SYNTAX` in TI-OS `Asm(prgm...)`; `z88dk` truncates at `_`).
- **Never store persistent scratch results in `saveSScreen` (`$86EC`)** when testing via `CATALOG` (`2ND,0`), which overwrites `$86EC`; use `appBackUpScreen` (`$9872`).

---

## Target & CRT0 Findings (`ti83p.cfg` & `ti83p_crt0.asm`)

From `$HOME/.local/z88dk/lib/config/ti83p.cfg`:
- Default options: `-O2 -SO2 -iquote. -D__Z80__ -D__Z80 -DTI8x -D__TI83p__ -D__TI8x__ -subtype=default -clib=default`
- Available subtypes: `default`/`ion` (startup 1), `mirage` (2), `tse` (3/4), **`asm` (10)**, `app_one_page`, `app_first_page`, `app_sub_page`.

From `$HOME/.local/z88dk/lib/target/ti83p/classic/ti83p_crt0.asm`:
- Startup unconditionally calls `fputc_cons(12)` (clears LCD) before `_main`.
- Installs an `IM 2` interrupt wrapper (`intwrap83p.asm`).
- Under `-subtype=asm` (`startup=10`), embeds Joe Wingbermuehle's Ion `FastCopy` (`cpygraph`) directly in the CRT.
- Restores `ld iy, _IY_TABLE` (`$89F0`) and `im 1` on exit before restoring `SP` and returning.
- `-pragma-define:CRT_ENABLE_STDIO=0` works on classic `+ti83p` and strips `__sgoioblk` / `__sgoioblk_end` (**-115 B**).

---

## Experiment 1: Baseline CRT Overhead (`01_empty`)

Program: `int main(void) { return 0; }` (vs `spasm`: `.org $9D93 \n .db $BB,$6D \n ret`).

| Variant | Flags | Raw bin (B) | `.8xp` (B) | `.8xp` payload (B) | `ti84emu` live |
|---|---|---:|---:|---:|:---:|
| `sccz80_def` | `-compiler=sccz80` (`-O2`) | 395 | 473 | 397 | PASS (`SP=FFE5 IY=89F0 PC=03A4`) |
| `sccz80_O3` | `-compiler=sccz80 -O3` | 395 | 473 | 397 | — |
| `sccz80_nostdio` | `-compiler=sccz80 -pragma-define:CRT_ENABLE_STDIO=0` | **280** | **358** | 282 | PASS (`SP=FFE5 IY=89F0 PC=03A4`) |
| `sdcc_def` | `-compiler=sdcc` (`-SO2`) | 400 | 478 | 402 | PASS (`SP=FFE5 IY=89F0 PC=03A4`) |
| `sdcc_SO3` | `-compiler=sdcc -SO3` | 400 | 478 | 402 | — |
| `sdcc_optsize` | `-compiler=sdcc --opt-code-size` | 400 | 478 | 402 | — |
| `sdcc_SO3_optsize` | `-compiler=sdcc -SO3 --opt-code-size` | 400 | 478 | 402 | — |
| `sdcc_nostdio` | `-compiler=sdcc -pragma-define:CRT_ENABLE_STDIO=0` | **285** | **363** | 287 | PASS (`SP=FFE5 IY=89F0 PC=03A4`) |
| `spasm_raw` | bare `ret` | **3** | **79** | 3 | PASS (`SP=FFE5 IY=89F0 PC=03A4`) |

*Note:* `.8xp` payload includes the 2-byte `$BB $6D` AsmPrgm token; `zcc` raw output excludes those 2 bytes (`payload = bin + 2`), `.8xp` total = `76 + payload` (76-byte file/var/checksum framing).

---

## Experiment 2: Output Bloat Test (`02_hello`)

Goal: print `"HELLO 42"` to the LCD.

| Variant | Raw bin (B) | `.8xp` (B) | Delta over CRT (B) | `ti84emu` OCR |
|---|---:|---:|---:|:---:|
| `sccz80_printf` | 1,382 | 1,460 | +987 | PASS (`HELLO 42`) |
| `sccz80_printf_min` (`CLIB_OPT_PRINTF=0x1`) | 1,382 | 1,460 | +987 | — (no effect on classic) |
| `sdcc_printf` | 1,377 | 1,455 | +977 | PASS (`HELLO 42`) |
| `sdcc_printf_min` (`CLIB_OPT_PRINTF=0x1`) | 1,377 | 1,455 | +977 | — (no effect on classic) |
| `sccz80_puts` | 626 | 704 | +231 | PASS (`HELLO 42`) |
| `sdcc_puts` | 626 | 704 | +226 | — |
| `sccz80_cputs` | 436 | 514 | +41 (vs def) / +156 (vs nostdio) | PASS (`HELLO 42`) |
| `sdcc_cputs` | 436 | 514 | +36 (vs def) / +151 (vs nostdio) | — |
| `sccz80_bcall` (`CRT_ENABLE_STDIO=0`) | 309 | 387 | **+29** | PASS (`HELLO 42`) |
| `sdcc_bcall` (`CRT_ENABLE_STDIO=0`) | **307** | **385** | **+22** | PASS (`HELLO 42`) |
| `spasm_bcall` (`HSPASM.8xp`) | **27** (bin) / **28** (8xp) | **106** | — | PASS (`HELLO 42`) |

*Gotcha observed:* When `spasm -E` output was named `h_spasm.8xp` (`var=H_SPASM`), TI-OS returned `ERR:SYNTAX` because underscores are invalid in TI-OS program names. Renaming to `HSPASM.8xp` (`var=HSPASM`) fixed it immediately.

---

## Experiment 3: Core C Constructs Without `stdio.h` (`03_constructs`)

Workload: 8 `Entity` structs (`x, y, vx, vy, hp`), 4 ticks (`while`), `for` loop calling `clamp_step(pos, vel, max_val)` (3 args, `uint8_t` return) and `entity_score(x, y, hp)` (3 args, `uint16_t` return, `if/else if/else`, shift `<< 2`), writing final `uint16_t` checksum to `$9872` (`appBackUpScreen`). Host Python oracle checksum: **`0x0BFA` (`3066`)**, LE bytes `FA 0B`.

| Variant | Raw bin (B) | User code+data over CRT (B) | `.8xp` (B) | Compile time | `$9872` live | Result |
|---|---:|---:|---:|---:|:---:|:---:|
| `sccz80 -O2` (`CSC2`) | 908 | 628 | 986 | 262 ms | `FA 0B` | PASS |
| `sccz80 -O3` (`CSC3`) | 912 | 632 | 990 | 269 ms | `FA 0B` | PASS |
| `zsdcc -SO2` (`CSD2`) | 783 | 498 | 861 | 605 ms | `FA 0B` | PASS |
| **`zsdcc -SO3` (`CSD3`)** | **749** | **464** | **827** | 704 ms | `FA 0B` | **PASS** |
| `zsdcc --opt-code-size` (`CSDSZ`) | 807 | 522 | 885 | 625 ms | `FA 0B` | PASS |
| `zsdcc -SO3 --opt-code-size` (`CSDSZ3`) | 767 | 482 | 845 | 737 ms | `FA 0B` | PASS |
| **`spasm` (`CNSTRASM`)** | **223** | **223** | **309** | **20 ms** | `FA 0B` | **PASS** |

*Note:* `--opt-code-size` slightly **increased** size over default `-SO2` (+24 B) and `-SO3` (+18 B) on this small benchmark. Also note `spasm -E` emitted a benign warning: `84+CE program does not begin with bytes EF 7B.`

### Codegen Disassembly Excerpts (`clamp_step` & `entity_score`)

**`sccz80 -O3` (`out_sccz80.asm`, `__smallc`, no `IX`, runtime helper calls):**
```asm
._clamp_step
	ld	hl,6	;const
	add	hl,sp
	ld	l,(hl)
	ld	h,0
	push	hl
	ld	hl,6	;const
	call	l_gcharsp	;    ; <-- library helper call for signed char load
	pop	de
	add	hl,de
	push	hl
	ld	a,h
	rla
	jp	nc,i_3		;    ; <-- 3-byte jp instead of 2-byte jr
...
.i_3
	pop	de
	push	de
	ld	hl,4	;const
	add	hl,sp
	ld	l,(hl)
	ld	h,0
	call	l_gt		;    ; <-- library helper call for signed >
	jp	nc,i_5
```

**`zsdcc -SO3` (`out_sdcc.asm`, packed `uint8_t` stack args, `IX` frame, inline ops):**
```asm
_clamp_step:
	push	ix
	ld	ix,	+0
	add	ix, sp
	ld	c,(ix+4)	;    ; <-- 1 byte per uint8_t arg!
	ld	b,0x00
	ld	a,(ix+5)
	ld	l, a
	rlca
	sbc	a, a		;    ; <-- inline sign-extension (3 bytes, no call)
	ld	h, a
	add	hl, bc
	bit	7, h
	jr	z,l_clamp_step_00105 ; <-- 2-byte jr
	ld	l,0x00
	jr	l_clamp_step_00107
l_clamp_step_00105:
	ld	a,(ix+6)
	ld	b,0x00
	sub	a, l		;    ; <-- inline 16-bit signed compare
	ld	a, b
	sbc	a, h
	jr	nc,l_clamp_step_00102
	ld	l,(ix+6)
```

**Why `zsdcc -SO3` wins (464 B vs 632 B user code, -26.6%):**
1. **Packed 8-bit args**: `zsdcc` passes `uint8_t` tightly at `(ix+4)/(ix+5)/(ix+6)` vs `sccz80`'s 2-byte-per-arg `__smallc` slots (`sp+2/4/6`).
2. **No helper calls**: `sccz80` emits `call l_gcharsp`, `call l_gt`, `call l_gintspsp` — pulling helper code into the binary and paying `call`/`ret` overhead.
3. **Better register allocation**: `zsdcc` keeps `x + y` in `BC` across branches (`entity_score`); `sccz80` repeatedly uses `push`/`pop de` and `ld hl, N; add hl, sp`.
4. **Shorter branches**: `zsdcc` uses 2-byte `jr`; `sccz80` uses 3-byte `jp`.
5. **Hand-written `spasm` advantage (223 B)**: keeps the loop counter in `B`, struct pointer in `IX`, coordinates in `C`/`H`, and avoids all stack frames entirely.

---

## Experiment 4: Hybrid C + ASM (`04_hybrid`)

| Pattern | Compiler | Raw bin (B) | `.8xp` (B) | `ti84emu` live |
|---|---|---:|---:|:---:|
| Pattern A: inline `__asm` (`_ClrLCDFull` + `_PutS`) | `sccz80` | 333 | 411 | PASS (`HYBRID A OK`) |
| Pattern A: inline `__asm` (`_ClrLCDFull` + `_PutS`) | `zsdcc` | 331 | 409 | PASS (`HYBRID A OK`) |
| Pattern B: linked `fastfill.asm` (`__z88dk_fastcall`) | `sccz80` | **300** | **378** | PASS (`9340`–`963F` all `AA`) |
| Pattern B: linked `fastfill.asm` (`__z88dk_fastcall`) | `zsdcc` | **299** | **377** | PASS (`9340`–`963F` all `AA`) |
| Baseline pure C 768-byte fill (`for (i = 0; i < 768; i++)`) | `sccz80` | 347 | 425 | PASS (`9340`–`963F` all `AA`) |
| Baseline pure C 768-byte fill (`for (i = 0; i < 768; i++)`) | `zsdcc` | 312 | 390 | PASS (`9340`–`963F` all `AA`) |

*Note:* Initial `hyb_linked.c` accidentally retained an unused `static void pure_c_fill()`, which inflated `sccz80` to 359 B (`zsdcc` 323 B). Removing the unused function yielded the clean numbers above (300 B / 299 B).

### Template A: Inline ASM Inside C (Works on Both `sccz80` and `zsdcc`)

```c
#pragma output CRT_ENABLE_STDIO = 0
#include <stdint.h>

static void os_clear(void) {
    __asm
        push iy
        ld iy, 0x89F0
        rst 0x28
        defw 0x4540     ; _ClrLCDFull
        ld hl, 0
        ld (0x844B), hl ; curRow/curCol = (0,0)
        pop iy
    __endasm;
}

static void os_puts(const char *s) __z88dk_fastcall {
    (void)s;
    __asm
        push iy
        ld iy, 0x89F0
        rst 0x28
        defw 0x450A     ; _PutS
        pop iy
    __endasm;
}
```

### Template B: Linked `.asm` File with `__z88dk_fastcall`

`fastfill.asm`:
```asm
SECTION code_user
PUBLIC _fast_fill_screen

; void fast_fill_screen(uint8_t val) __z88dk_fastcall;
; In: L = fill byte (single arg in HL/L, zero stack overhead)
_fast_fill_screen:
    ld a, l
    ld hl, 0x9340   ; plotSScreen
    ld de, 0x9341
    ld bc, 767
    ld (hl), a
    ldir
    ret
```

C declaration & build:
```c
extern void fast_fill_screen(uint8_t val) __z88dk_fastcall;
```
```bash
zcc +ti83p -subtype=asm -compiler=sdcc -SO3 -create-app main.c fastfill.asm -o MYPROG
```

---

## Experiment 5: Compiler Quirks (`sccz80` vs `zsdcc`)

| Check | `sccz80` | `zsdcc` | Notes |
|---|---|---|---|
| C99 `for (uint8_t i = 0; ...)` | PASS (333 B) | PASS (298 B) | Both accept C99 loop-header decls |
| C99 compound literals `(Pt){1,2}` | FAIL | FAIL | Syntax error on both compilers |
| Struct pass/return by value | FAIL (`Cannot assign to aggregate`) | **PASS** (412 B) | Plain `Pt a={1,2}; add_pt(a,b);` |
| `const` array section | `SECTION rodata_compiler` (357 B) | `SECTION rodata_compiler` (311 B) | No RAM copy overhead |
| `uint8_t` vs `int` loop size | 354 B vs 383 B (+29 B) | **292 B vs 295 B (+3 B)** | `zsdcc` is 62–88 B smaller here |
| `IY` register usage (`03_constructs`) | 0 matches | 0 matches | Safe with TI-OS `bcall` (still wrap `IY` defensively) |
| `IX` register usage (`03_constructs`) | 0 matches | 74 matches | `zsdcc` uses `IX` as stack frame pointer |
| Compile time (`03_constructs`) | **262–269 ms** | 605–737 ms | `sccz80` ~2.3–2.7× faster |

---

## Verdict: When to Pick Each Approach

- **`zsdcc -SO3 -pragma-define:CRT_ENABLE_STDIO=0`** — **Default choice** for C on monochrome TI-84+: 20–30% smaller user code than `sccz80`, proper `uint8_t` optimization, supports struct-by-value, fast enough (~0.6–0.7 s per file).
- **`sccz80`** — Only useful for ultra-fast edit-compile cycles on huge C files or legacy `z88dk` code written for `__smallc` quirks.
- **Hybrid (`zsdcc` + linked `.asm` via `__z88dk_fastcall`)** — **Sweet spot for real TI-84+ games & apps**: C owns state machines, math, and UI logic while tiny 10–50 B Z80 helpers handle `LDIR` fills, sprite blitting, keypad polling, and `bcall`s at full hardware speed.
- **Pure `spasm` Z80 ASM** — Pick when every byte counts (e.g., <500 B utilities, avoiding the 280 B CRT floor altogether), or for ultra-tight interrupt-driven / full-frame-rate engines.

---

UNVERIFIED / GAPS:
- Runtime cycle/T-state counts were not measured directly in `ti84emu` (size, codegen, and functional outputs were verified live; `LDIR` fill speed of ~16,100 T-states / ~2.7 ms at 6 MHz is the Z80 spec calculation `767 * 21` T-states).
- z88dk classic `miniprintf` / custom `CRT_PRINTF` pragmas were not exhaustively enumerated beyond confirming `CLIB_OPT_PRINTF=0x1` has no effect on classic `+ti83p`.
