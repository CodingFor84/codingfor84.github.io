---
source: z80_cpu_user_manual.pdf
pdfPages: "111"
printedPages: "97"
section: "LD R, A"
group: "8-Bit Load Group"
pageCoverage: "111 full"
possibleTypos:
  - "MHz E.T. (timing table header missing 4 before MHz)"
  - "Memory Refresh register R (lowercase register vs Register in LD A, R)"
---

# LD R, A

## Operation

R ← A

## Op Code

`LD`

## Operands

*R*, *A*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | `4F` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator are loaded to the Memory Refresh register R.

| M Cycles | T States | MHz E.T. |
| :-: | :-: | :-: |
| 2 | 9 (4, 5) | 2.25 |

## Condition Bits Affected

None.
