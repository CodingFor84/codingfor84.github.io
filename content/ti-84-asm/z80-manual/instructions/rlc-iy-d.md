---
source: z80_cpu_user_manual.pdf
pdfPages: "233-234"
printedPages: "219-220"
section: "RLC (IY+d)"
group: "Rotate and Shift Group"
pageCoverage: "233 full; 234 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of uppercase I in Operand)"
  - "memory location 1002h contain the following data: (subject-verb mismatch; should be contains)"
---

# RLC (IY+d)

## Operation

![RLC (IY+d) bit-flow diagram: bit 7 of (IY+d) rotates to CY and wraps to bit 0](../images/op-rlc-iy-d.svg)

## Op Code

`RLC`

## Operand

*(lY+d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | `06` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory address specified by the sum of the contents of Index Register IY and the two’s-complement displacement integer, *d*, are rotated left 1 bit position. The contents of bit 7 are copied to the Carry flag and also to bit 0. Bit 0 is the least-significant bit.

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

Index Register IY contains `1000h` and memory location `1002h` contain the following data:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

Upon the execution of an RLC *(IY+2h)* instruction, memory location `1002h` and the Carry flag now contain:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
