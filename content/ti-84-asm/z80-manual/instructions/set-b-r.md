---
source: z80_cpu_user_manual.pdf
pdfPages: "265-266"
printedPages: "251-252"
section: "SET b, r"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "265 full; 266 full"
---

# SET b, r

## Operation

rb ← 1

## Op Code

`SET`

## Operands

*b*, *r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 1 | 1 | *b* ||| *r* ||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Bit b in register *r* (any of registers B, C, D, E, H, L, or A) is set. In the assembled object code, operands *b* and *r* are specified as follows:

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


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 2.00 |

## Condition Bits Affected

None.

## Example

Upon the execution of a SET 4, *A* instruction, bit 4 in Register A is set. Bit 0 is the least-significant bit.
