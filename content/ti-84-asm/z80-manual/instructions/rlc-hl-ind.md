---
source: z80_cpu_user_manual.pdf
pdfPages: "229-230"
printedPages: "215-216"
section: "RLC (HL)"
group: "Rotate and Shift Group"
pageCoverage: "229 full; 230 full"
---

# RLC (HL)

## Operation

![RLC (HL) bit-flow diagram: bit 7 of (HL) rotates to CY and wraps to bit 0](../images/op-rlc-hl-ind.svg)

## Op Code

`RLC`

## Operand

*(HL)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | `06` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory address specified by the contents of register pair HL are rotated left 1 bit position. The contents of bit 7 are copied to the Carry flag and also to bit 0. Bit 0 is the least-significant bit.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 15 (4, 4, 4, 3) | 3.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity even; otherwise, it is reset.

N is reset.

C is data from bit 7 of source register.

## Example

The HL register pair contains `2828h` and the contents of memory location `2828h` are:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

Upon the execution of an RLC *(HL)* instruction, memory location `2828h` and the Carry flag now contain:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
