---
source: z80_cpu_user_manual.pdf
pdfPages: "276"
printedPages: "262"
section: "JP nn"
group: "Jump Group"
pageCoverage: "276 full"
---

# JP nn

## Operation

PC ← nn

## Op Code

`JP`

## Operand

*nn*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| *n* ||||||||
| *n* ||||||||

::: info Note:
The first operand in this assembled object code is the low-order byte of a two-byte address.
:::

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Operand *nn* is loaded to register pair Program Counter (PC). The next instruction is fetched from the location designated by the new contents of the PC.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 10 (4, 3, 3) | 2.50 |

## Condition Bits Affected

None.
