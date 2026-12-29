---
source: z80_cpu_user_manual.pdf
pdfPages: "177-178"
printedPages: "163-164"
section: "CP s"
group: "8-Bit Arithmetic Group"
pageCoverage: "177 full; 178 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operands prose and timing table)"
  - "7(4, 3) (missing space before opening parenthesis on CP n)"
  - "PN flag (in Example; should be P/V flag)"
---

# CP s

## Operation

A – s

## Op Code

`CP`

## Operands

*s*

The *s* operand is any of *r*, *n*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous ADD instructions. These possible op code/operand combinations are assembled as follows in the object code:

**CP r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 1 | 1 | *r\** |||

**CP n**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | `FE` |
| *n* |||||||| |

**CP (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | `BE` |

**CP (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | `BE` |
| *d* |||||||| |

**CP (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | `BE` |
| *d* |||||||| |

*r* identifies registers B, C, D, E, H, L, or A specified in the assembled object code field, as follows:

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

The contents of the *s* operand are compared with the contents of the Accumulator. If there is a true compare, the Z flag is set. The execution of this instruction does not affect the contents of the Accumulator.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| CP r | 1 | 4 | 1.00 |
| CP n | 2 | 7(4, 3) | 1.75 |
| CP (HL) | 2 | 7 (4, 3) | 1.75 |
| CP (IX+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |
| CP (lY+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if borrow from bit 4; otherwise, it is reset.

P/V is set if overflow; otherwise, it is reset.

N is set.

C is set if borrow; otherwise, it is reset.

## Example

If the Accumulator contains `63h`, the HL register pair contains `6000h`, and memory location `6000h` contains `60h`, the instruction `CP (HL)` results in the PN flag in the F Register resetting.
