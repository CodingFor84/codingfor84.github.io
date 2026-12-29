---
source: z80_cpu_user_manual.pdf
pdfPages: "235-237"
printedPages: "221-223"
section: "RL m"
group: "Rotate and Shift Group"
pageCoverage: "235 full; 236 full; 237 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of uppercase I in Operand prose)"
---

# RL m

## Operation

![RL m bit-flow diagram: operand m rotates left through CY](../images/op-rl-m.svg)

## Op Code

`RL`

## Operand

*m*

The *m* operand is any of *r*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous RLC instructions. In the assembled object code, the possible op code/operand combinations are specified as follows:

**RL r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 0 | 1 | 0 | *r\** ||| |

**RL (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | `16` |

**RL (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | `16` |

**RL (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | `16` |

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

The contents of the *m* operand are rotated left 1 bit position. The contents of bit 7 are copied to the Carry flag, and the previous contents of the Carry flag are copied to bit 0.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| RL r | 2 | 8 (4, 4) | 2.00 |
| RL (HL) | 4 | 15(4, 4, 4, 3) | 3.75 |
| RL (IX+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |
| RL (IY+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity even; otherwise, it is reset.

N is reset.

C is data from bit 7 of source register.

## Example

The D Register and the Carry flag contain the following data.

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |

Upon the execution of an RL *D* instruction, the D Register and the Carry flag now contain:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 |
