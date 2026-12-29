---
source: z80_cpu_user_manual.pdf
pdfPages: "225-226"
printedPages: "211-212"
section: "RRA"
group: "Rotate and Shift Group"
pageCoverage: "225 full; 226 full"
possibleTypos:
  - "Carry Flag vs Carry flag (inconsistent capitalization in Example)"
---

# RRA

## Operation

![RRA bit-flow diagram: Accumulator A rotates right through CY](../images/op-rra.svg)

## Op Code

`RRA`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator (Register A) are rotated right 1 bit position through the Carry flag. The previous contents of the Carry flag are copied to bit 7. Bit 0 is the least-significant bit.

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

The Accumulator and the Carry Flag contain the following data:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | C |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |

Upon the execution of an RRA instruction, the Accumulator and the Carry flag now contain:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | C |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
