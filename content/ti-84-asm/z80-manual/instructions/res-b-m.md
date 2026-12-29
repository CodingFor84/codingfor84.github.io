---
source: z80_cpu_user_manual.pdf
pdfPages: "273-274"
printedPages: "259-260"
section: "RES b, m"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "273 full; 274 full"
possibleTypos:
  - "Operation prints sb ← 0 instead of mb ← 0"
  - "Operands prose prints (lY+d) with lowercase l instead of I"
  - "Opcode label prints RES b, rn instead of RES b, r"
  - "Timing table prints M Cycles as 4 for RES r (should be 2)"
  - "Timing table prints RES (lY+d) with lowercase l instead of I"
  - "Example prints bit 6 in register 0 is reset. instead of Register D"
---

# RES b, m

## Operation

sb ← 0

## Op Code

`RES`

## Operands

*b*, *m*

The *b* operand represents any bit (7 through 0) of the contents of the *m* operand, (any of *r*, *(HL)*, *(IX+d)*, or *(lY+d)*) as defined for the analogous SET instructions. These possible op code/operand combinations are assembled as follows in the object code:

`RES b, rn`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 1 | 0 | *b* ||| *r* ||| |

`RES b, (HL)`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 1 | 0 | *b* ||| 1 | 1 | 0 | |

`RES b, (IX+d)`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 1 | 0 | *b* ||| 1 | 1 | 0 | |

`RES b, (IY+d)`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 1 | 0 | *b* ||| 1 | 1 | 0 | |


| Bit | b | Register | r |
| :-: | :-: | :-: | :-: |
| 0 | `000` | B | `000` |
| 1 | `001` | C | `001` |
| 2 | `010` | D | `010` |
| 3 | `011` | E | `011` |
| 4 | `100` | H | `100` |
| 5 | `101` | L | `101` |
| 6 | `110` | A | `111` |
| 7 | `111` | | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Bit b in operand *m* is reset.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| `RES r` | 4 | 8 (4, 4) | 2.00 |
| `RES (HL)` | 4 | 15 (4, 4, 4, 3) | 3.75 |
| `RES (IX+d)` | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |
| `RES (lY+d)` | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

None.

## Example

Upon the execution of a RES 6, *D* instruction, bit 6 in register 0 is reset. Bit 0 in the D Register is the least-significant bit.
