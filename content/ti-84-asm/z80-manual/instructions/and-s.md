---
source: z80_cpu_user_manual.pdf
pdfPages: "171-172"
printedPages: "157-158"
section: "AND s"
group: "8-Bit Arithmetic Group"
pageCoverage: "171 full; 172 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operands prose)"
  - "AND (IX+d) (duplicated in timing table row 5; should be AND (IY+d))"
  - "19 (4, 4, 3. 5, 3) (period instead of comma after 3 in timing table row 5)"
  - "P/V is reset if overflow; otherwise, it is reset. (should be set if parity even; otherwise, it is reset)"
---

# AND s

## Operation

A ← A ∧ s

## Op Code

`AND`

## Operands

*s*

The *s* operand is any of *r*, *n*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous ADD instructions. These possible op code/operand combinations are assembled as follows in the object code:

**AND r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 0 | 0 | *r\** |||

**AND n**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | `E6` |
| *n* |||||||| |

**AND (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | `A6` |

**AND (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | `A6` |
| *d* |||||||| |

**AND (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | `A6` |
| *d* |||||||| |

*r* identifies registers B, C, D, E, H, L, or A specified in the assembled object code field, as follows:

| Register | r |
| :-: | :-: |
| B | `000` |
| C | `001` |
| D | `010` |
| E | `011` |
| H | `100` |
| L | `101` |
| A | `111` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

A logical AND operation is performed between the byte specified by the *s* operand and the byte contained in the Accumulator; the result is stored in the Accumulator.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| AND r | 1 | 4 | 1.00 |
| AND n | 2 | 7 (4, 3) | 1.75 |
| AND (HL) | 2 | 7 (4, 3) | 1.75 |
| AND (IX+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |
| AND (IX+d) | 5 | 19 (4, 4, 3. 5, 3) | 4.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set.

P/V is reset if overflow; otherwise, it is reset.

N is reset.

C is reset.

## Example

If Register B contains `7Bh` (`0111 1011`) and the Accumulator contains `C3h` (`1100 0011`), then upon the execution of an `AND B` instruction, the Accumulator contains `43h` (`0100 0011`).
