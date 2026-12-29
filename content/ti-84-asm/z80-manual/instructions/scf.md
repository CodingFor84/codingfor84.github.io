---
source: z80_cpu_user_manual.pdf
pdfPages: "193"
printedPages: "179"
section: "SCF"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "193 full"
---

# SCF

## Operation

CY ← 1

## Op Code

`SCF`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The Carry flag in the F Register is set.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H is reset.

P/V is not affected.

N is reset.

C is set.
