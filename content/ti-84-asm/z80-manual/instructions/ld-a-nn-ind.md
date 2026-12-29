---
source: z80_cpu_user_manual.pdf
pdfPages: "104"
printedPages: "90"
section: "LD A, (nn)"
group: "8-Bit Load Group"
pageCoverage: "104 full"
---

# LD A, (nn)

## Operation

A ← (nn)

## Op Code

`LD`

## Operands

*A*, *(nn)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 |
| *n* ||||||||
| *n* ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory location specified by the operands *nn* are loaded to the Accumulator. The first *n* operand after the op code is the low-order byte of a 2-byte memory address.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 13 (4, 3, 3, 3) | 3.25 |

## Condition Bits Affected

None.

## Example

If *nn* contains `8832h` and memory address `8832h` contains byte `04h`, then upon the execution of an LD *A*, *(nn)* instruction, the `04h` byte is in the Accumulator.
