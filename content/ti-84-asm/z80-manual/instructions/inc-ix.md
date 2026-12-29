---
source: z80_cpu_user_manual.pdf
pdfPages: "213"
printedPages: "199"
section: "INC IX"
group: "16-Bit Arithmetic Group"
pageCoverage: "213 full"
---

# INC IX

## Operation

IX ← IX + 1

## Op Code

`INC`

## Operand

*IX*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | `23` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Index Register IX are incremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 10 (4, 6) | 2.50 |

## Condition Bits Affected

None.

## Example

If Index Register IX contains the integer `3300h`, then upon the execution of an `INC IX` instruction, Index Register IX contains `3301h`.
