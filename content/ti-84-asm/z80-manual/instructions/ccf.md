---
source: z80_cpu_user_manual.pdf
pdfPages: "192"
printedPages: "178"
section: "CCF"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "192 full"
possibleTypos:
  - "H, previous carry is copied. (comma phrasing instead of verb phrase)"
---

# CCF

## Operation

CY ← [CY]{.overline}

## Op Code

`CCF`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The Carry flag in the F Register is inverted.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H, previous carry is copied.

P/V is not affected.

N is reset.

C is set if CY was 0 before operation; otherwise, it is reset.
