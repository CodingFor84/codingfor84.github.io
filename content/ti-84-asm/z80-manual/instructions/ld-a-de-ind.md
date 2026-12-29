---
source: z80_cpu_user_manual.pdf
pdfPages: "103"
printedPages: "89"
section: "LD A, (DE)"
group: "8-Bit Load Group"
pageCoverage: "103 full"
---

# LD A, (DE)

## Operation

A ← (DE)

## Op Code

`LD`

## Operands

*A*, *(DE)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory location specified by the register pair DE are loaded to the Accumulator.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

If the DE register pair contains the number `30A2h` and memory address `30A2h` contains byte `22h`, then the instruction LD *A*, *(DE)* results in byte `22h` in Register A.
