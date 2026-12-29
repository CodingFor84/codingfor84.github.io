---
source: z80_cpu_user_manual.pdf
pdfPages: "267-268"
printedPages: "253-254"
section: "SET b, (HL)"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "267 full; 268 full"
---

# SET b, (HL)

## Operation

(HL)b ← 1

## Op Code

`SET`

## Operands

*b*, *(HL)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 1 | 1 | *b* ||| 1 | 1 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Bit b in the memory location addressed by the contents of register pair HL is set. In the assembled object code, operand *b* is specified as follows:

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
| 4 | 15 (4, 4, 4, 3) | 3.75 |

## Condition Bits Affected

None.

## Example

If the HL register pair contains `3000h`, then upon the execution of a SET 4, *(HL)* instruction, bit 4 in memory location `3000h` is 1. Bit 0 in memory location `3000h` is the least-significant bit.
