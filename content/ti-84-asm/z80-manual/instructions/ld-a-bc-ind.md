---
source: z80_cpu_user_manual.pdf
pdfPages: "102"
printedPages: "88"
section: "LD A, (BC)"
group: "8-Bit Load Group"
pageCoverage: "102 full"
---

# LD A, (BC)

## Operation

A ← (BC)

## Op Code

`LD`

## Operands

*A*, *(BC)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory location specified by the contents of the BC register pair are loaded to the Accumulator.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

If the BC register pair contains the number `4747h`, and memory address `4747h` contains byte `12h`, then the instruction LD *A*, *(BC)* results in byte `12h` in Register A.
