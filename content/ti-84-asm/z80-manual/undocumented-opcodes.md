---
title: Undocumented Z80 Opcodes & spasm
---

# Undocumented Z80 Opcodes & `spasm`

If you run a TI-84+ ROM or program through a disassembler, you'll eventually spot instructions that don't appear in Zilog's official manual: things like `in (c)`, `sll a`, `ld ixh, b`, or `rlc (ix+1), b`. They aren't disassembler glitches. Every real Z80 processor decodes those byte sequences in hardware, even though Zilog never promised to support them.

When you assemble code with `spasm` (`spasm-ng`), some of these instructions work out of the box and others throw **`error SE110`** (`invalid operands`). This page covers what each one does on Z80 hardware, whether it's actually worth using on a TI-84+, and clean, tested `#define` macros for emitting the ones `spasm` rejects.

::: tip Reading raw opcode bytes?
If byte templates like `DD CB d oo` or 3-bit register codes (`r = 0..7`) look unfamiliar, skim [How to Read Z80 Opcode & Register Tables](reading-opcode-tables) first.
:::

## Quick Support Matrix

| Instruction | Opcode Bytes | `spasm` Support | Worth Using on TI-84+? |
| --- | --- | --- | --- |
| `in f, (c)` *(alias for `in (c)`)* | `ED 70` | **Yes** *(as `in f, (c)` only)* | Sometimes: poll a port's flags without touching `A` |
| `in (c)` | `ED 70` | **No** (`SE110`) | Rewrite as `in f, (c)` or use `in_c` macro |
| `out (c), 0` | `ED 71` | **Yes** | **Avoid**: outputs `$00` on NMOS, `$FF` on CMOS |
| `sll r` / `sll (hl)` / `sll (ix+d)` / `sll (iy+d)` | `CB 30–37`, `DD/FD CB d 36` | **Yes** *(also `sl1`; not `sli`)* | Occasionally: shifts left and sets bit 0 to `1` |
| `ixh`, `ixl`, `iyh`, `iyl` | `DD` / `FD` + `H`/`L` opcode | **Yes** | Yes: `ixh`/`ixl` are handy 8-bit scratch registers |
| `im 0/1` | `ED 4E`, `ED 6E` | **No** (`SE110`) | **Never**: use `im 1` or `im 2` |
| `rlc`/`rrc`/`rl`/`rr`/`sla`/`sra`/`sll`/`srl (ix+d), r` | `DD CB d 00–3F` *(r ≠ 6)* | **No** (`SE110`) | Rarely: fuses shift + load in tight loops |
| `res b, (ix+d), r` *(and `iy`)* | `DD/FD CB d 80–BF` *(r ≠ 6)* | **No** (`SE110`) | Rarely: fuses bit clear + load in tight loops |
| `set b, (ix+d), r` *(and `iy`)* | `DD/FD CB d C0–FF` *(r ≠ 6)* | **No** (`SE110`) | Rarely: fuses bit set + load in tight loops |

## Opcodes `spasm` Accepts Natively

These work directly in `spasm` with zero macros.

### `in f, (c)` — Test a Port Without Clobbering `A`

**Bytes:** `ED 70` · **Timing:** 12 T-states · **Flags:** `S`, `Z`, `P/V` from the byte read; `H = 0`, `N = 0`; `C` unchanged.

`in f, (c)` reads a byte from I/O port `C` (with `B` on the upper address lines, just like [`IN r, (C)`](instructions/in-r-c-ind)), updates the CPU flags from that byte, and throws the byte itself away. Every general-purpose register (including `A`) stays untouched.

- **On a TI-84+:** Handy inside tight polling loops where you only care whether a port value is zero (`Z`) or has bit 7 set (`S`/`M`).
- **`spasm` quirk:** `spasm` rejects the shorter spelling `in (c)` with `error SE110`, **but accepts `in f, (c)` natively** and emits `ED 70`.

### `ixh`, `ixl`, `iyh`, `iyl` — 8-Bit Index Register Halves

**Bytes:** Same as the `H`/`L` version, plus a `DD` (`IX`) or `FD` (`IY`) prefix · **Timing:** +4 T-states over the `H`/`L` version.

The Z80 splits `IX` into `IXH` (high byte) and `IXL` (low byte), and `IY` into `IYH` and `IYL`. Most 8-bit `LD`, `INC`, `DEC`, `ADD`, `SUB`, `AND`, `OR`, `XOR`, and `CP` instructions that take `H` or `L` work on those halves once prefixed with `DD` or `FD`.

- **On a TI-84+:** `ixh` and `ixl` give you two extra 8-bit scratch registers when `B`–`L` are full.
- **Avoid `iyh`/`iyl` unless `IY` is saved:** TI-OS points `IY` at its system `flags` table. Changing `IY` (or either half) without `push iy` / `pop iy` breaks OS routines and interrupts.
- **Hardware limits:** One prefix byte can't switch only *one* operand. Instructions that mix `H`/`L` with `IXH`/`IXL` (like `ld h, ixh`), mix `IX` with `IY` (`ld ixh, iyl`), or combine `IXH`/`IXL` with `(HL)` (`ld ixh, (hl)`) don't exist on the Z80, and `spasm` rejects them with `error SE106`.

### `sll` (also `sl1`) — Shift Left, Fill Bit 0 With `1`

**Bytes:** `CB 30–37` (`sll r` / `sll (hl)`), `DD CB d 36` (`sll (ix+d)`), `FD CB d 36` (`sll (iy+d)`) · **Timing:** 8 T-states (`r`), 15 (`(hl)`), 23 (`(ix+d)`/`(iy+d)`) · **Flags:** `C` ← old bit 7, bit 0 ← `1`; `S`, `Z`, `P/V` updated; `H = 0`, `N = 0`.

Slot `110` (`30–37`) in the `CB` table is the undocumented sibling of [`SLA`](instructions/sla-m). Instead of shifting a `0` into bit 0, `sll` shifts a **`1`** into bit 0, effectively computing `(x << 1) | 1`.

- **On a TI-84+:** Useful for bit-packing or multiplying by 2 and adding 1 in a single instruction.
- **`spasm` alias note:** `spasm` accepts both `sll` and `sl1`, and rejects `sli` with `error SE113`.

### `out (c), 0` — Write a Constant Byte to a Port

**Bytes:** `ED 71` · **Timing:** 12 T-states · **Flags:** unchanged.

On classic **NMOS** Z80 chips, `out (c), 0` writes `$00` to port `C`. On **CMOS** Z80 chips, it writes **`$FF`** instead.

::: warning Portability Trap
Don't rely on `out (c), 0` in TI-84+ software. Because NMOS and CMOS parts disagree between `$00` and `$FF`, load a register explicitly (`xor a` then `out (c), a`) unless you're matching an existing binary dump byte-for-byte.
:::

### Verified Native `spasm` Examples

This snippet assembles with zero errors or warnings in `spasm -N`, emitting the exact bytes shown in each comment:

```asm
 in f, (c)          ; ED 70
 out (c), 0         ; ED 71
 sll a              ; CB 37
 sll (hl)           ; CB 36
 sll (ix+1)         ; DD CB 01 36
 sl1 a              ; CB 37 (alias for sll a)
 ld ixh, $12        ; DD 26 12
 ld ixl, b          ; DD 68
 ld a, ixh          ; DD 7C
 ld iyh, $34        ; FD 26 34
 inc iyl            ; FD 2C
 add a, ixl         ; DD 85
```

## Opcodes `spasm` Rejects (and How to Emit Them)

These five undocumented forms fail to assemble with `error SE110: invalid operands` in `spasm`:

1. **`in (c)`** (`ED 70`): The short spelling of `in f, (c)` fails to parse. Use `in f, (c)` natively, or define `in_c` for round-tripping disassembly output.
2. **`im 0/1`** (`ED 4E` and `ED 6E`): Undocumented duplicates in the `ED` table that behave like `IM 0` on Z80 silicon (some references label them `IM 0/1` because of NMOS bus behavior). **Flags:** unchanged. **Timing:** 8 T-states. **TI-84+ use:** none, always use standard `im 1` or `im 2` for interrupt handlers.
3. **3-operand `DD`/`FD CB` rotate and shift**: `rlc`, `rrc`, `rl`, `rr`, `sla`, `sra`, `sll`, and `srl (ix+d), r` (plus `iy` versions), where `r` is `B`, `C`, `D`, `E`, `H`, `L`, or `A` (never code `6`, which is the standard 2-operand instruction). **Bytes:** `DD CB d oo` or `FD CB d oo` · **Timing:** 23 T-states · **Flags:** same as the 2-operand rotate/shift.
4. **3-operand `DD`/`FD CB` `res`**: `res b, (ix+d), r` and `res b, (iy+d), r`, where `b` is `0–7` and `r ≠ 6`. **Bytes:** `DD/FD CB d ($80 | (b << 3) | r)` · **Timing:** 23 T-states · **Flags:** unchanged.
5. **3-operand `DD`/`FD CB` `set`**: `set b, (ix+d), r` and `set b, (iy+d), r`, where `b` is `0–7` and `r ≠ 6`. **Bytes:** `DD/FD CB d ($C0 | (b << 3) | r)` · **Timing:** 23 T-states · **Flags:** unchanged.

### Why 3-Operand `DD`/`FD CB` Instructions Work

On a normal indexed memory operation like `rlc (ix+1)`, the Z80 reads `(ix+1)` into an internal temporary register, rotates it, and writes the result back to `(ix+1)`. The 3-operand undocumented form simply **copies that same result into register `r` before finishing**, for **0 extra bytes** and **0 extra T-states** (still 4 bytes, 23 T-states).

- **On a TI-84+:** You won't need these in ordinary code. In a tight inner loop (like a bit-plane sprite shifter or software CRC) that already uses `(ix+d)`, fusing `rlc (ix+d)` + `ld b, (ix+d)` into one instruction saves 3 bytes and 19 T-states.

### Clean `#define` Macros for `spasm`

Drop these macros into a header or the top of your `.asm` file to emit any of the rejected opcodes cleanly without hand-calculating hex bytes:

```asm
; Standard Z80 3-bit register codes (code 6 is (HL) and omitted here)
#define Z80_B 0
#define Z80_C 1
#define Z80_D 2
#define Z80_E 3
#define Z80_H 4
#define Z80_L 5
#define Z80_A 7

; 1. IN (C) -> ED 70 (you can also write `in f, (c)` natively)
#define in_c .db $ED, $70

; 2. IM 0/1 -> ED 4E / ED 6E (disassembly round-trips only)
#define im_0_1_4e .db $ED, $4E
#define im_0_1_6e .db $ED, $6E

; 3. 3-operand DD CB rotate/shift with copy to register r
#define rlc_ix_r(d, r) .db $DD, $CB, (d), ($00 | (r))
#define rrc_ix_r(d, r) .db $DD, $CB, (d), ($08 | (r))
#define rl_ix_r(d, r)  .db $DD, $CB, (d), ($10 | (r))
#define rr_ix_r(d, r)  .db $DD, $CB, (d), ($18 | (r))
#define sla_ix_r(d, r) .db $DD, $CB, (d), ($20 | (r))
#define sra_ix_r(d, r) .db $DD, $CB, (d), ($28 | (r))
#define sll_ix_r(d, r) .db $DD, $CB, (d), ($30 | (r))
#define srl_ix_r(d, r) .db $DD, $CB, (d), ($38 | (r))

; 4 & 5. 3-operand DD CB RES / SET with copy to register r
#define res_ix_r(b, d, r) .db $DD, $CB, (d), ($80 | ((b) << 3) | (r))
#define set_ix_r(b, d, r) .db $DD, $CB, (d), ($C0 | ((b) << 3) | (r))

; IY versions use the $FD prefix in place of $DD
#define rlc_iy_r(d, r)    .db $FD, $CB, (d), ($00 | (r))
#define res_iy_r(b, d, r) .db $FD, $CB, (d), ($80 | ((b) << 3) | (r))
#define set_iy_r(b, d, r) .db $FD, $CB, (d), ($C0 | ((b) << 3) | (r))
```

*(Need one of the other `IY` rotate/shift macros? Copy the `IX` line and swap `$DD` for `$FD`.)*

### Verified Macro Byte Output

Every call below assembles cleanly in `spasm -N` and produces the exact bytes shown on the right:

```asm
 in_c                       ; ED 70
 im_0_1_4e                  ; ED 4E
 im_0_1_6e                  ; ED 6E
 rlc_ix_r(1, Z80_B)         ; DD CB 01 00
 rrc_ix_r(2, Z80_C)         ; DD CB 02 09
 rl_ix_r(3, Z80_D)          ; DD CB 03 12
 rr_ix_r(4, Z80_E)          ; DD CB 04 1B
 sla_ix_r(5, Z80_H)         ; DD CB 05 24
 sra_ix_r(6, Z80_L)         ; DD CB 06 2D
 sll_ix_r(7, Z80_A)         ; DD CB 07 37
 srl_ix_r(-1, Z80_B)        ; DD CB FF 38
 res_ix_r(0, 1, Z80_A)      ; DD CB 01 87
 set_ix_r(7, -2, Z80_C)     ; DD CB FE F9
 rlc_iy_r(0, Z80_A)         ; FD CB 00 07
 res_iy_r(3, 4, Z80_D)      ; FD CB 04 9A
 set_iy_r(5, -1, Z80_E)     ; FD CB FF EB
```

Keep one mental check when reaching for any undocumented opcode: if a standard instruction does the job clearly without sacrificing speed or bytes, stick to the standard instruction. Next: check [Status Flags](status-flags) to see how `S`, `Z`, `P/V`, `H`, `N`, and `C` react to `in f, (c)` and bit shifts.
