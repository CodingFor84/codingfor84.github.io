---
source: z80_cpu_user_manual.pdf
pdfPages: "114"
printedPages: "100"
section: "LD IX, nn"
group: "16-Bit Load Group"
pageCoverage: "114 full"
possibleTypos:
  - "The n integer is loaded (Description; missing second n for nn)"
  - "index register (Example; lowercase vs Index Register in other cards)"
---

# LD IX, nn

## Operation

IX ← nn

## Op Code

`LD`

## Operands

*IX*, *nn*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | `21` |
| *n* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The *n* integer is loaded to Index Register IX. The first *n* operand after the op code is the low-order byte.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 14 (4, 4, 3, 3) | 3.50 |

## Condition Bits Affected

None.

## Example

Upon the execution of an `LD IX, 45A2h` instruction, the index register contains integer `45A2h`.
