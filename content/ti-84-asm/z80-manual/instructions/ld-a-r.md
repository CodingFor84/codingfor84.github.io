---
source: z80_cpu_user_manual.pdf
pdfPages: "109"
printedPages: "95"
section: "LD A, R"
group: "8-Bit Load Group"
pageCoverage: "109 full"
possibleTypos:
  - "MHz E.T. (timing table header missing 4 before MHz)"
  - "S is set if, R-Register is negative (stray comma after if; R-Register hyphenated vs R Register on next line)"
---

# LD A, R

## Operation

A ← R

## Op Code

`LD`

## Operands

*A*, *R*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | `5F` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Memory Refresh Register R are loaded to the Accumulator.

| M Cycles | T States | MHz E.T. |
| :-: | :-: | :-: |
| 2 | 9 (4, 5) | 2.25 |

## Condition Bits Affected

S is set if, R-Register is negative; otherwise, it is reset.

Z is set if the R Register is 0; otherwise, it is reset.

H is reset.

P/V contains contents of IFF2.

N is reset.

C is not affected.

If an interrupt occurs during execution of this instruction, the parity flag contains a 0.
