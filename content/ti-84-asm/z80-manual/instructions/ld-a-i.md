---
source: z80_cpu_user_manual.pdf
pdfPages: "108"
printedPages: "94"
section: "LD A, I"
group: "8-Bit Load Group"
pageCoverage: "108 full"
possibleTypos:
  - "A ← 1 (numeral 1 instead of letter I in Operation)"
  - "MHz E.T. (timing table header missing 4 before MHz)"
---

# LD A, I

## Operation

A ← 1

## Op Code

`LD`

## Operands

*A*, *I*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | `57` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Interrupt Vector Register I are loaded to the Accumulator.

| M Cycles | T States | MHz E.T. |
| :-: | :-: | :-: |
| 2 | 9 (4, 5) | 2.25 |

## Condition Bits Affected

S is set if the I Register is negative; otherwise, it is reset.

Z is set if the I Register is 0; otherwise, it is reset.

H is reset.

P/V contains contents of IFF2.

N is reset.

C is not affected.

If an interrupt occurs during execution of this instruction, the Parity flag contains a 0.
