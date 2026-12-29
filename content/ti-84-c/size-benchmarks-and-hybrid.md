---
title: Code Size, Bloat Myths & Hybrid C + Assembly
---

# Code Size, Bloat Myths & Hybrid C + Assembly

The old advice that "C is too bloated for the TI-84+" mixes up **two separate things**: the cost of C's runtime and control flow versus the cost of `printf()`.

On monochrome TI-84+ (`+ti83p -subtype=asm`), **`printf()` alone adds nearly 1,000 bytes** on top of the default C runtime. Drop `stdio.h` and call TI-OS [`PutS`](/tios-system/PutS) instead, and a hello-world C program shrinks by **77%** — down to **307 bytes** raw.

## 1. Empty Program Floor (CRT Overhead)

Even `int main(void) { return 0; }` pulls in `z88dk`'s classic `ti83p_crt0.asm` startup code: it clears the screen (`fputc_cons(12)`), installs an `IM 2` interrupt wrapper, and embeds Ion `FastCopy` (`cpygraph`) under `-subtype=asm`.

Adding **`-pragma-define:CRT_ENABLE_STDIO=0`** removes `__sgoioblk` and saves **115 bytes** immediately.

| Variant | Flags | Raw binary (B) | `.8xp` file (B) | `.8xp` payload (B) |
| --- | --- | ---: | ---: | ---: |
| `sccz80` default | `-compiler=sccz80` (`-O2`) | 395 | 473 | 397 |
| `sccz80 -O3` | `-compiler=sccz80 -O3` | 395 | 473 | 397 |
| **`sccz80` no stdio** | `-compiler=sccz80 -pragma-define:CRT_ENABLE_STDIO=0` | **280** | **358** | 282 |
| `zsdcc` default | `-compiler=sdcc` (`-SO2`) | 400 | 478 | 402 |
| `zsdcc -SO3` | `-compiler=sdcc -SO3` | 400 | 478 | 402 |
| `zsdcc --opt-code-size` | `-compiler=sdcc --opt-code-size` | 400 | 478 | 402 |
| **`zsdcc` no stdio** | `-compiler=sdcc -pragma-define:CRT_ENABLE_STDIO=0` | **285** | **363** | 287 |
| `spasm` raw `ret` | bare `.db $BB, $6D` + `ret` | **3** | **79** | 3 |

*(Each `.8xp` file adds 76 bytes of file/var/checksum framing plus the 2-byte `$BB $6D` `AsmPrgm` token.)*

## 2. Why `printf()` Is the Real Bloat Culprit

Printing `"HELLO 42"` to the LCD shows how much size comes from output routines rather than C compilation:

| Variant | Raw binary (B) | `.8xp` file (B) | Cost over CRT (B) |
| --- | ---: | ---: | ---: |
| `sccz80` + `printf("HELLO %d\n", 42)` | 1,382 | 1,460 | +987 |
| `zsdcc` + `printf("HELLO %d\n", 42)` | 1,377 | 1,455 | +977 |
| `sccz80` + `puts()` | 626 | 704 | +231 |
| `zsdcc` + `puts()` | 626 | 704 | +226 |
| `sccz80` + `cputs()` | 436 | 514 | +41 (vs. default) / +156 (vs. no stdio) |
| `zsdcc` + `cputs()` | 436 | 514 | +36 (vs. default) / +151 (vs. no stdio) |
| `sccz80` + `bcall(_PutS)` (`CRT_ENABLE_STDIO=0`) | 309 | 387 | **+29** |
| **`zsdcc` + `bcall(_PutS)` (`CRT_ENABLE_STDIO=0`)** | **307** | **385** | **+22** |
| `spasm` + `bcall(_PutS)` | **27** (28 in `.8xp`) | **106** | — |

Setting `CLIB_OPT_PRINTF=0x1` had **no effect** on classic `+ti83p` (`1,382 B` / `1,377 B` unchanged). For tight RAM programs, drop `stdio.h` and use TI-OS [`PutS`](/tios-system/PutS) (or a tiny custom hex/decimal formatter).

## 3. Core C Constructs Without `stdio.h`

To measure real game-style logic without `printf()`, this benchmark updates an 8-entity struct array (`x, y, vx, vy, hp`) across 4 ticks using `while`, `for`, `if/else if/else`, bit shifts, and 3-argument helper functions (`clamp_step` and `entity_score`), writing checksum `0x0BFA` (`3066`) to `appBackUpScreen` (`$9872`).

| Compiler & flags | Raw binary (B) | User code over CRT (B) | `.8xp` file (B) | Compile time |
| --- | ---: | ---: | ---: | ---: |
| `sccz80 -O2` | 908 | 628 | 986 | 262 ms |
| `sccz80 -O3` | 912 | 632 | 990 | 269 ms |
| `zsdcc -SO2` | 783 | 498 | 861 | 605 ms |
| **`zsdcc -SO3`** | **749** | **464** | **827** | 704 ms |
| `zsdcc --opt-code-size` | 807 | 522 | 885 | 625 ms |
| `zsdcc -SO3 --opt-code-size` | 767 | 482 | 845 | 737 ms |
| **`spasm` hand-written ASM** | **223** | **223** | **309** | **20 ms** |

**Why `zsdcc -SO3` cuts user code by 26.6% vs. `sccz80 -O3` (`464 B` vs. `632 B`):**

1. **Packed 8-bit arguments:** `zsdcc` stores `uint8_t` arguments tightly at `(ix+4)`, `(ix+5)`, and `(ix+6)`. `sccz80` allocates a 2-byte slot per argument (`sp+2`, `sp+4`, `sp+6`).
2. **Inline operations instead of helper calls:** `sccz80` emits calls to runtime helpers (`call l_gcharsp`, `call l_gt`, `call l_gintspsp`). `zsdcc` inlines sign-extension (`rlca; sbc a, a`) and 16-bit signed compares.
3. **Better register reuse:** `zsdcc` keeps intermediate totals in `BC` across branches; `sccz80` juggles `push`/`pop de` and `ld hl, N; add hl, sp`.
4. **Shorter branches:** `zsdcc` uses 2-byte `jr` relative jumps; `sccz80` emits 3-byte `jp` jumps.

::: details Disassembly contrast (`clamp_step` excerpt)
`sccz80 -O3` calls helper routines and uses 3-byte `jp`:

```asm
._clamp_step
	ld	hl,6	;const
	add	hl,sp
	ld	l,(hl)
	ld	h,0
	push	hl
	ld	hl,6	;const
	call	l_gcharsp	; library helper call for signed char load
	pop	de
	add	hl,de
	push	hl
	ld	a,h
	rla
	jp	nc,i_3		; 3-byte jp instead of 2-byte jr
```

`zsdcc -SO3` reads packed 1-byte arguments via `IX`, sign-extends inline, and uses 2-byte `jr`:

```asm
_clamp_step:
	push	ix
	ld	ix,	+0
	add	ix, sp
	ld	c,(ix+4)	; 1 byte per uint8_t arg
	ld	b,0x00
	ld	a,(ix+5)
	ld	l, a
	rlca
	sbc	a, a		; inline sign-extension (3 bytes, no call)
	ld	h, a
	add	hl, bc
	bit	7, h
	jr	z,l_clamp_step_00105 ; 2-byte jr
	ld	l,0x00
	jr	l_clamp_step_00107
```
:::

Notice one counter-intuitive result on this benchmark: `--opt-code-size` slightly **increased** binary size over default `-SO2` (+24 B) and `-SO3` (+18 B). Always benchmark each project before assuming `--opt-code-size` shrinks it.

## 4. Hybrid C + Assembly (The Sweet Spot)

You can keep your game state, menus, and rules in C while dropping into small Z80 helpers for LCD fills, sprite blits, and TI-OS `bcall`s. Both patterns below work identically on **`sccz80` and `zsdcc`**.

### Pattern A: Inline `__asm` for TI-OS `bcall` Wrappers

Wrap [`ClrLCDFull`](/tios-system/ClrLCDFull) (`$4540`) and [`PutS`](/tios-system/PutS) (`$450A`) inside small C functions, saving and restoring `IY = $89F0` around each call:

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

Compiled size with both helpers printing `"HYBRID A OK"`: **333 B** (`sccz80`) / **331 B** (`zsdcc`).

### Pattern B: Linked `.asm` Helper with `__z88dk_fastcall`

For hot loops like clearing or filling the 768-byte framebuffer (`plotSScreen` at `$9340`), put a standalone `.asm` file next to your C code. `__z88dk_fastcall` passes the single `uint8_t` argument directly in `L` with zero stack overhead.

Save this as `fastfill.asm`:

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

Declare it in C and pass both files to `zcc`:

```c
extern void fast_fill_screen(uint8_t val) __z88dk_fastcall;
```

```bash
zcc +ti83p -subtype=asm -compiler=sdcc -SO3 -Cs--reserve-regs-iy \
  -pragma-define:CRT_ENABLE_STDIO=0 -create-app main.c fastfill.asm -o MYPROG
```

**Measured size vs. a pure C `for (i = 0; i < 768; i++)` fill:**

| Implementation | `sccz80` raw (B) | `zsdcc` raw (B) |
| --- | ---: | ---: |
| Pure C 768-byte loop | 347 | 312 |
| **Linked 14-byte `LDIR` (`fastfill.asm`)** | **300** (-47 B) | **299** (-13 B) |

The `LDIR` helper is smaller on both compilers and executes in `767 × 21` ≈ **16,100 T-states** (~2.7 ms at 6 MHz), avoiding any C loop-counter overhead.

Next: keep your stack, heap, and safe RAM intact in [RAM Management & Safe C Guidelines](/ti-84-c/ram-management-and-safety).
