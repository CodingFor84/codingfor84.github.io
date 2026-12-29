---
source: z80_cpu_user_manual.pdf
pdfPages: "198"
printedPages: "184"
section: "IM 0"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "198 full"
---

# IM 0

## Operation

Set Interrupt Mode 0

## Op Code

`IM`

## Operand

*0*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | `46` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The `IM 0` instruction sets Interrupt Mode 0. In this mode, the interrupting device can insert any instruction on the data bus for execution by the CPU. The first byte of a multi-byte instruction is read during the interrupt acknowledge cycle. Subsequent bytes are read in by a normal memory read sequence.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 2.00 |

## Condition Bits Affected

None.
