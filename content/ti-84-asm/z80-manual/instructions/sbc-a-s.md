---
source: z80_cpu_user_manual.pdf
pdfPages: "169-170"
printedPages: "155-156"
section: "SBC A, s"
group: "8-Bit Arithmetic Group"
pageCoverage: "169 full; 170 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operands prose and timing table)"
  - "7(4, 3) (missing space before opening parenthesis on SBC A, n)"
  - "P/V is reset if overflow; otherwise, it is reset. (should be set if overflow)"
---

# SBC A, s

## Operation

A ← A – s – CY

## Op Code

`SBC`

## Operands

*A*, *s*

The *s* operand is any of *r*, *n*, *(HL)*, *(IX+d)*, or *(lY+d)* as defined for the analogous ADD instructions. These possible op code/operand combinations are assembled as follows in the object code.

**SBC A, r**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 1 | 1 | *r\** |||

**SBC A, n**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | `DE` |
| *n* |||||||| |

**SBC A, (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | `9E` |

**SBC A, (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | `9E` |
| *d* |||||||| |

**SBC A, (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | `9E` |
| *d* |||||||| |

*r* identifies registers B, C, D, E, H, L, or A assembled as follows in the object code field:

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

The *s* operand, along with the Carry flag (C in the F Register) is subtracted from the contents of the Accumulator, and the result is stored in the Accumulator.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| SBC A, r | 1 | 4 | 1.00 |
| SBC A, n | 2 | 7(4, 3) | 1.75 |
| SBC A, (HL) | 2 | 7 (4, 3) | 1.75 |
| SBC A, (IX+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |
| SBC A, (lY+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if borrow from bit 4; otherwise, it is reset.

P/V is reset if overflow; otherwise, it is reset.

N is set.

C is set if borrow; otherwise, it is reset.

## Example

If the Accumulator contains `16h`, the carry flag is set, the HL register pair contains `3433h`, and address `3433h` contains `05h`, then upon the execution of an `SBC A, (HL)` instruction, the Accumulator contains `10h`.
