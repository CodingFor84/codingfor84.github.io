---
source: z80_cpu_user_manual.pdf
pdfPages: "231-232"
printedPages: "217-218"
section: "RLC (IX+d)"
group: "Rotate and Shift Group"
pageCoverage: "231 full; 232 full"
possibleTypos:
  - "memory location 1022h (should be 1002h to match RLC (IX+2h) and result line)"
---

# RLC (IX+d)

## Operation

![RLC (IX+d) bit-flow diagram: bit 7 of (IX+d) rotates to CY and wraps to bit 0](../images/op-rlc-ix-d.svg)

## Op Code

`RLC`

## Operand

*(IX+d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | `06` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory address specified by the sum of the contents of Index Register IX and the two’s-complement displacement integer, *d*, are rotated left 1 bit position. The contents of bit 7 are copied to the Carry flag and also to bit 0. Bit 0 is the least-significant bit.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity even; otherwise, it is reset.

N is reset.

C is data from bit 7 of source register.

## Example

Index Register IX contains `1000h` and memory location `1022h` contains the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

Upon the execution of an RLC *(IX+2h)* instruction, memory location `1002h` and the Carry flag now contain:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
