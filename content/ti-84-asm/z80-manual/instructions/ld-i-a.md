---
source: z80_cpu_user_manual.pdf
pdfPages: "110"
printedPages: "96"
section: "LD I,A"
group: "8-Bit Load Group"
pageCoverage: "110 full"
possibleTypos:
  - "LD I,A (heading missing space after comma)"
  - "MHz E.T. (timing table header missing 4 before MHz)"
---

# LD I,A

## Operation

I ← A

## Op Code

`LD`

## Operands

*I*, *A*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | `47` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator are loaded to the Interrupt Control Vector Register, I.

| M Cycles | T States | MHz E.T. |
| :-: | :-: | :-: |
| 2 | 9 (4, 5) | 2.25 |

## Condition Bits Affected

None.
