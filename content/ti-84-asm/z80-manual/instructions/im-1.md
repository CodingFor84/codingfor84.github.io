---
source: z80_cpu_user_manual.pdf
pdfPages: "199"
printedPages: "185"
section: "IM 1"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "199 full"
---

# IM 1

## Operation

Set Interrupt Mode 1

## Op Code

`IM`

## Operand

*1*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | `56` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The `IM 1` instruction sets Interrupt Mode 1. In this mode, the processor responds to an interrupt by executing a restart at address `0038h`.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 2.00 |

## Condition Bits Affected

None.
