---
source: z80_cpu_user_manual.pdf
pdfPages: "244-246"
printedPages: "230-232"
section: "SLA m"
group: "Rotate and Shift Group"
pageCoverage: "244 full; 245 full; 246 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of uppercase I in Operand prose)"
---

# SLA m

## Operation

![SLA m bit-flow diagram: 0 shifts into bit 0 of operand m and bit 7 shifts to CY](../images/op-sla-m.svg)

## Op Code

`SLA`

## Operand

*m*

The *m* operand is any of *r*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous RLC instructions. In the assembled object code, the possible op code/operand combinations are specified as follows:

**SLA r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 1 | 0 | 0 | *r\** ||| |

**SLA (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | `26` |

**SLA (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | `26` |

**SLA (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | `26` |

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

An arithmetic shift left 1 bit position is performed on the contents of operand *m*. The contents of bit 7 are copied to the Carry flag. Bit 0 is the least-significant bit.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| SLA r | 2 | 8 (4, 4) | 2.00 |
| SLA (HL) | 4 | 15 (4, 4, 4, 3) | 3.75 |
| SLA (IX+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |
| SLA (IY+d) | 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity is even; otherwise, it is reset.

N is reset.

C is data from bit 7.

## Example

Register L contains the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |

Upon the execution of an SLA *L* instruction, Register L and the Carry flag now contain:

| C | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 |
