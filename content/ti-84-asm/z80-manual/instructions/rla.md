---
source: z80_cpu_user_manual.pdf
pdfPages: "221-222"
printedPages: "207-208"
section: "RLA"
group: "Rotate and Shift Group"
pageCoverage: "221 full; 222 full"
possibleTypos:
  - "Condition Bits Affected. (repeated heading text printed as first line inside section)"
  - "The Accumulator and the Carry flag contains the following data: (subject-verb mismatch; should be contain)"
  - "the Accumulator and Carry flag contains: (subject-verb mismatch; should be contain)"
---

# RLA

## Operation

![RLA bit-flow diagram: Accumulator A rotates left through CY](../images/op-rla.svg)

## Op Code

`RLA`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator (Register A) are rotated left 1 bit position through the Carry flag. The previous contents of the Carry flag are copied to bit 0. Bit 0 is the least-significant bit.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

Condition Bits Affected.

S is not affected.

Z is not affected.

H is reset.

P/V is not affected.

N is reset.

C is data from bit 7 of Accumulator.

## Example

The Accumulator and the Carry flag contains the following data:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |

Upon the execution of an RLA instruction, the Accumulator and Carry flag contains:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
