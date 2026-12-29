---
source: z80_cpu_user_manual.pdf
pdfPages: "250-251"
printedPages: "236-237"
section: "SRL m"
group: "Rotate and Shift Group"
pageCoverage: "250 full; 251 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of uppercase I in Operand prose)"
---

# SRL m

## Operation

![SRL m bit-flow diagram: 0 shifts into bit 7 of operand m and bit 0 shifts to CY](../images/op-srl-m.svg)

## Op Code

`SRL`

## Operand

*m*

The operand *m* is any of *r*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous RLC instructions. In the assembled object code, the possible op code/operand combinations are specified as follows:

**SRL r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 1 | 1 | 1 | *r\** ||| |

**SRL (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | `3E` |

**SRL (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | `3E` |

**SRL (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | `3E` |

*r* identifies registers B, C, D, E, H, L, or A.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of operand m are shifted right 1 bit position. The contents of bit 0 are copied to the Carry flag, and bit 7 is reset. Bit 0 is the least-significant bit.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| SRL r | 2 | 8 (4, 4) | 2.00 |
| SRL (HL) | 4 | 15 (4, 4, 4, 3) | 3.75 |
| SRL (IX+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |
| SRL (IY+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity is even; otherwise, it is reset.

N is reset.

C is data from bit 0 of source register.

## Example

Register B contains the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

Upon the execution of an SRL *B* instruction, Register B and the Carry flag now contain:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | C |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
