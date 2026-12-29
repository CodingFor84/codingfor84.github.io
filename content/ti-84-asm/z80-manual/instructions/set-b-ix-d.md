---
source: z80_cpu_user_manual.pdf
pdfPages: "269-270"
printedPages: "255-256"
section: "SET b, (IX+d)"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "269 full; 270 full"
possibleTypos:
  - "Example prints If the index register (lowercase and omits IX)"
---

# SET b, (IX+d)

## Operation

(IX+d)b ← 1

## Op Code

`SET`

## Operands

*b*, *(IX+d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 1 | 1 | *b* ||| 1 | 1 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Bit b in the memory location addressed by the sum of the contents of the IX register pair and the two’s complement integer *d* is set. In the assembled object code, operand *b* is specified as follows:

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

If the index register contains `2000h`, then upon the execution of a SET 0, *(IX + 3h)* instruction, bit 0 in memory location `2003h` is 1. Bit 0 in memory location `2003h` is the least-significant bit.
