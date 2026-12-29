---
source: z80_cpu_user_manual.pdf
pdfPages: "241-243"
printedPages: "227-229"
section: "RR m"
group: "Rotate and Shift Group"
pageCoverage: "241 full; 242 full; 243 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of uppercase I in Operand prose)"
---

# RR m

## Operation

![RR m bit-flow diagram: operand m rotates right through CY](../images/op-rr-m.svg)

## Op Code

`RR`

## Operand

*m*

The *m* operand is any of *r*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous RLC instructions. In the assembled object code, the possible op code/operand combinations are specified as follows:

**RR r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 0 | 0 | 1 | *r\** ||| |

**RR (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | `1E` |

**RR (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | `1E` |

**RR (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | `1E` |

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

The contents of operand *m* are rotated right 1 bit position through the Carry flag. The contents of bit 0 are copied to the Carry flag and the previous contents of the Carry flag are copied to bit 7. Bit 0 is the least-significant bit.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| RR r | 2 | 8 (4, 4) | 2.00 |
| RR (HL) | 4 | 15 (4, 4, 4, 3) | 3.75 |
| RR (IX+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |
| RR (IY+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity even; otherwise, it is reset.

N is reset.

C is data from bit 0 of source register.

## Example

The HL register pair contains `4343h` and memory location `4343h` and the Carry flag contain the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | C |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 0 |

Upon the execution of an RR *(HL)* instruction, location `4343h` and the Carry flag now contain:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | C |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 |
