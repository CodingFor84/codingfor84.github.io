---
source: z80_cpu_user_manual.pdf
pdfPages: "184-185"
printedPages: "170-171"
section: "DEC m"
group: "8-Bit Arithmetic Group"
pageCoverage: "184 full; 185 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operand prose and timing table row 4)"
  - "H is set if borrow from bit 4, otherwise, it is reset. (comma instead of semicolon after 4)"
---

# DEC m

## Operation

m ← m – 1

## Op Code

`DEC`

## Operands

*m*

The *m* operand is any of *r*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous INC instructions. These possible op code/operand combinations are assembled as follows in the object code:

**DEC r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | *r* ||| 1 | 0 | 1 |

**DEC (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | `35` |

**DEC (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | `35` |
| *d* |||||||| |

**DEC (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | `35` |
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

The byte specified by the *m* operand is decremented.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| DEC r | 1 | 4 | 1.00 |
| DEC (HL) | 3 | 11 (4, 4, 3) | 2.75 |
| DEC (IX+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |
| DEC (lY+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if borrow from bit 4, otherwise, it is reset.

P/V is set if *m* was `80h` before operation; otherwise, it is reset.

N is set.

C is not affected.

## Example

If the D Register contains byte `2Ah`, then upon the execution of a `DEC D` instruction, the D Register contains `29h`.
