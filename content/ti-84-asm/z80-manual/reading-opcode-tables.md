---
title: How to Read Z80 Opcode & Register Tables
---

# How to Read Z80 Opcode & Register Tables

When you open a Z80 instruction card like [`LD r, r'`](instructions/ld-r-r-prime), the first thing you see is a row of tiny boxes numbered `7` down to `0` filled with `0`s, `1`s, and letters like `r`, `dd`, or `cc`. Think of that row as a **byte template** — a recipe your assembler uses to turn readable text (`LD A, B`) into the exact raw byte (`78h`) the calculator CPU runs.

This guide shows you how to read every piece of those tables with worked examples.

## 1. Bit Positions (`7` down to `0`)

Every Z80 instruction is made of 1 to 4 **bytes**. Each byte has 8 **bits** numbered from **7 (leftmost, biggest value)** down to **0 (rightmost, smallest value)**:

| Bit | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Value | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |

To convert a byte row into **hexadecimal (hex)**, split it into two 4-bit halves (called *nibbles*):

- **Left half (bits 7–4):** first hex digit
- **Right half (bits 3–0):** second hex digit

For example, `0 1 1 1 1 0 0 0` splits into `0111` (`7`) and `1000` (`8`) → **`78h`**.

## 2. Prefix Bytes (`CB`, `DD`, `ED`, `FD`)

The Z80 has more than 256 instructions, so a single byte isn't enough to name all of them. Whenever an instruction table has **2 or more rows**, the first byte(s) are **prefix bytes** that switch the CPU into an extra instruction table:

| Prefix | Hex | What It Unlocks |
| :-: | :-: | --- |
| `11001011` | `CB` | Bit tests/sets/resets (`BIT`, `SET`, `RES`) and extra rotates/shifts (`RLC`, `RR`, `SLA`, etc.) |
| `11011101` | `DD` | Index register `IX` versions of `HL` instructions (like `LD A, (IX+d)`) |
| `11101101` | `ED` | Extended instructions: block moves (`LDIR`), 16-bit `ADC`/`SBC HL`, `NEG`, `IM 2`, I/O block ops |
| `11111101` | `FD` | Index register `IY` versions of `HL` instructions (like `LD A, (IY+d)`) |

Some instructions stack **two** prefixes. For example, `RLC (IX+d)` starts with `DD` (`IX`), then `CB` (rotate/shift), then the signed offset byte `d`, and finally the opcode byte `06h`.

::: details Why does the offset byte `d` come before the final opcode in `DD CB` / `FD CB`?
The Z80 hardware fetches the displacement byte `d` right after `DD CB` (or `FD CB`) so it can start calculating the memory address `IX+d` *while* fetching the final opcode byte. Your assembler handles the ordering automatically, though knowing it helps when reading raw hex dumps or disassembly.
:::

## 3. Register & Condition Codes (`r`, `r'`, `dd`, `qq`, `ss`, `pp`, `rr`, `cc`, `b`)

Instead of printing a separate page for `LD A, B`, `LD A, C`, `LD B, C`, and all 49 combinations, Zilog puts a **placeholder code** across 2 or 3 bits. Look up the register or condition you want in the table below and drop its bits into the box.

### 8-Bit Registers: `r` and `r'` (3 bits)

`r` is usually the destination register and `r'` is the source register. Notice that code `110` is skipped here because `110` stands for memory location `(HL)`.

| Register | Bits (`r` / `r'`) |
| :-: | :-: |
| `B` | `000` |
| `C` | `001` |
| `D` | `010` |
| `E` | `011` |
| `H` | `100` |
| `L` | `101` |
| `(HL)` *(in `BIT`/`SET`/`RES`/rotates where noted)* | `110` |
| `A` | `111` |

### 16-Bit Register Pairs (2 bits)

Different instructions swap `SP` or `AF` into slot `11`, or swap `IX`/`IY` into slot `10`. That's why Zilog uses five different two-letter names:

| Bits | `dd` / `ss` (general) | `qq` (`PUSH` / `POP`) | `pp` (`ADD IX, pp`) | `rr` (`ADD IY, rr`) |
| :-: | :-: | :-: | :-: | :-: |
| `00` | `BC` | `BC` | `BC` | `BC` |
| `01` | `DE` | `DE` | `DE` | `DE` |
| `10` | `HL` | `HL` | `IX` | `IY` |
| `11` | `SP` | `AF` | `SP` | `SP` |

*(You can't `PUSH SP` — use `PUSH AF`! And `ADD IX, HL` doesn't exist — slot `10` is `IX` itself.)*

### Condition Codes: `cc` (3 bits)

Used by conditional `JP cc, nn`, `CALL cc, nn`, and `RET cc` (while `JR` supports only the first four: `NZ`, `Z`, `NC`, `C`):

| Condition | Bits (`cc`) | Flag Tested |
| :-: | :-: | --- |
| `NZ` | `000` | Non-zero (`Z = 0`) |
| `Z` | `001` | Zero (`Z = 1`) |
| `NC` | `010` | No carry (`C = 0`) |
| `C` | `011` | Carry (`C = 1`) |
| `PO` | `100` | Parity odd (`P/V = 0`) |
| `PE` | `101` | Parity even (`P/V = 1`) |
| `P` | `110` | Sign positive (`S = 0`) |
| `M` | `111` | Sign negative / minus (`S = 1`) |

### Bit Number: `b` (3 bits)

Used in `BIT b, r`, `SET b, r`, and `RES b, r`. It's just the bit number written in 3-bit binary: `0` → `000`, `1` → `001`, …, `7` → `111`.

## 4. Immediate Data & Signed Offsets (`n`, `nn`, `d`, `e`)

| Symbol | Size | Meaning |
| :-: | :-: | --- |
| `n` | 1 byte | An 8-bit number (`00h`–`FFh`) placed directly after the opcode. |
| `nn` | 2 bytes | A 16-bit number or address stored **little-endian** — **low byte first**, **high byte second** (so `9D95h` is stored in memory as `95h`, `9Dh`). |
| `d` | 1 byte | A **signed two's-complement offset** from `-128` to `+127` added to `IX` or `IY` (e.g. `(IX-1)` uses `d = FFh`, `(IX+5)` uses `d = 05h`). |
| `e` | 1 byte | A **signed relative jump offset** from `-128` to `+127` bytes (counted from the byte *after* the 2-byte `JR`/`DJNZ` instruction, so effective jump range is `-126` to `+129` from the instruction's start). |

## 5. Timing Columns (`M Cycles`, `T States`, `4 MHz E.T.`)

Every instruction card ends its description with a timing table:

- **`M Cycles` (Machine Cycles):** How many high-level memory or I/O steps the CPU performs (for example, fetching the opcode, reading an operand, or writing to RAM).
- **`T States` (Clock Cycles):** The exact number of CPU clock ticks the instruction takes. When you see numbers in parentheses like `7 (4, 3)`, that breaks the total `7` ticks down by machine cycle: `4` ticks for the first M-cycle, then `3` for the second.
- **`4 MHz E.T.` (Execution Time at 4 MHz):** How many microseconds (µs) the instruction takes on a classic 4 MHz Z80 (`T States ÷ 4`).

> **TI-84+ note:** The monochrome TI-84+ runs its Z80 at **6 MHz** in normal mode (and **15 MHz** in fast mode on the TI-84+ / Silver Edition). Divide `T States` by `6` (or `15`) to get the real execution time in microseconds on your calculator.

## 6. Worked Examples

### Example 1: Encode `LD A, B`

The [`LD r, r'`](instructions/ld-r-r-prime) bit box is:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | *r* ||| *r'* |||

1. Destination `r = A` → `111` (bits 5–3).
2. Source `r' = B` → `000` (bits 2–0).
3. Put it together: `01 111 000` → `0111 1000` → **`78h`**.
4. Timing: `1` M-cycle, `4` T-states (`0.67 µs` at 6 MHz).

### Example 2: Encode `LD HL, 9D95h`

The [`LD dd, nn`](instructions/ld-dd-nn) bit box has `0 0 dd 0 0 0 1`, followed by `n` (low byte), then `n` (high byte):

1. `dd = HL` → `10`.
2. First byte: `00 10 0001` → `0010 0001` → **`21h`**.
3. Little-endian `9D95h`: low byte **`95h`**, high byte **`9Dh`**.
4. Full machine code: **`21 95 9D`** (`3` bytes, `3` M-cycles, `10 (4, 3, 3)` T-states).

### Example 3: Encode `JR NZ, -5` (loop backwards)

The [`JR NZ, e`](instructions/jr-nz-e) instruction is `20h` followed by signed offset `e`:

- Jump offset `e` is measured from the address **after** the 2-byte `JR NZ, e` instruction.
- If the target label is `5` bytes back from that next instruction, `e = -5`, which in two's-complement is `256 - 5 = 251 = FBh`.
- Full machine code: **`20 FB`**. If `NZ` is true (branch taken), it takes `12` T-states; if false (falls through), it takes `7` T-states.
