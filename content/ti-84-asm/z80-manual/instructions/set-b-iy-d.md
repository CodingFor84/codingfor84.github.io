---
source: z80_cpu_user_manual.pdf
pdfPages: "271-272"
printedPages: "257-258"
section: "SET b, (IY+d)"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "271 full; 272 full"
possibleTypos:
  - "Example prints Set 0 instead of SET 0"
---

# SET b, (IY+d)

## Operation

(IY + d) b ← 1

## Op Code

`SET`

## Operands

*b*, *(IY + d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 1 | 1 | *b* ||| 1 | 1 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Bit b in the memory location addressed by the sum of the contents of the IY register pair and the two’s complement displacement *d* is set. In the assembled object code, operand *b* is specified as follows:

| Bit Tested | b |
| :-: | :-: |
| 0 | `000` |
| 1 | `001` |
| 2 | `010` |
| 3 | `011` |
| 4 | `100` |
| 5 | `101` |
| 6 | `110` |
| 7 | `111` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

None.

## Example

If Index Register IY contains `2000h`, then upon the execution of a Set 0, *(IY+3h)* instruction, bit 0 in memory location `2003h` is 1. Bit 0 in memory location `2003h` is the least-significant bit.
