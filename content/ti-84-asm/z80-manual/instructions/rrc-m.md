---
source: z80_cpu_user_manual.pdf
pdfPages: "238-240"
printedPages: "224-226"
section: "RRC m"
group: "Rotate and Shift Group"
pageCoverage: "238 full; 239 full; 240 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of uppercase I in Operand prose)"
  - "OE printed as side hex label for 00001110 in RRC (HL), RRC (IX+d), and RRC (IY+d) (letter O instead of zero 0; should be 0E)"
---

# RRC m

## Operation

![RRC m bit-flow diagram: bit 0 of operand m rotates to CY and wraps to bit 7](../images/op-rrc-m.svg)

## Op Code

`RRC`

## Operand

*m*

The *m* operand is any of *r*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous RLC instructions. In the assembled object code, the possible op code/operand combinations are specified as follows:

**RRC r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 0 | 0 | 1 | *r\** ||| |

**RRC (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | `OE` |

**RRC (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | `OE` |

**RRC (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | `OE` |

*r* identifies registers B, C, D, E, H, L, or A assembled as follows in the object code field:

| Register | r |
| :-: | :-: |
| B | `000` |
| C | `001` |
| D | `010` |
| E | `011` |
| H | `100` |
| L | `101` |
| A | `111` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the *m* operand are rotated right 1 bit position. The contents of bit 0 are copied to the Carry flag and also to bit 7. Bit 0 is the least-significant bit.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| RRC r | 2 | 8 (4, 4) | 2.00 |
| RRC (HL) | 4 | 15 (4, 4, 4, 3) | 3.75 |
| RRC (IX+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |
| RRC (IY+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity even; otherwise, it is reset.

N is reset.

C is data from bit 0 of source register.

## Example

Register A contains the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |

Upon the execution of an RRC *A* instruction, Register A and the Carry flag now contain:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | C |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |
