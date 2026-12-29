---
source: z80_cpu_user_manual.pdf
pdfPages: "252-253"
printedPages: "238-239"
section: "RLD"
group: "Rotate and Shift Group"
pageCoverage: "252 full; 253 full"
---

# RLD

## Operation

![RLD bit-flow diagram: BCD nibble rotate left between A(3..0) and (HL)](../images/op-rld.svg)

## Op Code

`RLD`

## Operands

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | `6F` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the low-order four bits (bits 3, 2, 1, and 0) of the memory location (HL) are copied to the high-order four bits (7, 6, 5, and 4) of that same memory location; the previous contents of those high-order four bits are copied to the low-order four bits of the Accumulator (Register A); and the previous contents of the low-order four bits of the Accumulator are copied to the low-order four bits of memory location (HL). The contents of the high-order bits of the Accumulator are unaffected.

::: info Note:
(HL) refers to the memory location specified by the contents of the HL register pair.
:::

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 18 (4, 4, 3, 4, 3) | 4.50 |

## Condition Bits Affected

S is set if the Accumulator is negative after an operation; otherwise, it is reset.

Z is set if the Accumulator is 0 after an operation; otherwise, it is reset.

H is reset.

P/V is set if the parity of the Accumulator is even after an operation; otherwise, it is reset.

N is reset.

C is not affected.

## Example

The HL register pair contains `5000h` and the Accumulator and memory location `5000h` contain the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 0 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | Accumulator |


| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | (5000h) |

Upon the execution of an RLD instruction, the Accumulator and memory location `5000h` now contain:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 0 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | Accumulator |


| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | (5000h) |
