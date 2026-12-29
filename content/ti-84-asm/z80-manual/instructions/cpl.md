---
source: z80_cpu_user_manual.pdf
pdfPages: "189"
printedPages: "175"
section: "CPL"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "189 full"
---

# CPL

## Operation

A ← [A]{.overline}

## Op Code

`CPL`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator (Register A) are inverted (one’s complement).

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H is set.

P/V is not affected.

N is set.

C is not affected.

## Example

If the Accumulator contains `1011 0100`, then upon the execution of a `CPL` instruction, the Accumulator contains `0100 1011`.
