---
source: z80_cpu_user_manual.pdf
pdfPages: "195"
printedPages: "181"
section: "HALT"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "195 full"
---

# HALT

## Operation

—

## Op Code

`HALT`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The `HALT` instruction suspends CPU operation until a subsequent interrupt or reset is received. While in the `HALT` state, the processor executes `NOP`s to maintain memory refresh logic.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

None.
