---
source: z80_cpu_user_manual.pdf
pdfPages: "223-224"
printedPages: "209-210"
section: "RRCA"
group: "Rotate and Shift Group"
pageCoverage: "223 full; 224 full"
---

# RRCA

## Operation

![RRCA bit-flow diagram: bit 0 of Accumulator A rotates to CY and wraps to bit 7](../images/op-rrca.svg)

## Op Code

`RRCA`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator (Register A) are rotated right 1 bit position. Bit 0 is copied to the Carry flag and also to bit 7. Bit 0 is the least-significant bit.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H is reset.

P/V is not affected.

N is reset.

C is data from bit 0 of Accumulator.

## Example

The Accumulator contains the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |

Upon the execution of an RRCA instruction, the Accumulator and the Carry flag now contain:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | C |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
