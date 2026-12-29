---
source: z80_cpu_user_manual.pdf
pdfPages: "219-220"
printedPages: "205-206"
section: "RLCA"
group: "Rotate and Shift Group"
pageCoverage: "219 full; 220 full"
possibleTypos:
  - "the Accumulator and Carry flag contains: (subject-verb mismatch; should be contain)"
---

# RLCA

## Operation

![RLCA bit-flow diagram: bit 7 of Accumulator A rotates to CY and wraps to bit 0](../images/op-rlca.svg)

## Op Code

`RLCA`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator (Register A) are rotated left 1 bit position. The sign bit (bit 7) is copied to the Carry flag and also to bit 0. Bit 0 is the least-significant bit.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H is reset.

P/V is not affected.

N is reset.

C is data from bit 7 of Accumulator.

## Example

The Accumulator contains the following data:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

Upon the execution of an RLCA instruction, the Accumulator and Carry flag contains:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
