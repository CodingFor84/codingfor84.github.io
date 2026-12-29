---
source: z80_cpu_user_manual.pdf
pdfPages: "216"
printedPages: "202"
section: "DEC IX"
group: "16-Bit Arithmetic Group"
pageCoverage: "216 full"
---

# DEC IX

## Operation

IX ← IX – 1

## Op Code

`DEC`

## Operand

*IX*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | `2B` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Index Register IX are decremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 10 (4, 6) | 2.50 |

## Condition Bits Affected

None.

## Example

If Index Register IX contains `2006h`, then upon the execution of a `DEC IX` instruction, Index Register IX contains `2005h`.
