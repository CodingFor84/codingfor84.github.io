---
source: z80_cpu_user_manual.pdf
pdfPages: "165-166"
printedPages: "151-152"
section: "ADC A, s"
group: "8-Bit Arithmetic Group"
pageCoverage: "165 full; 166 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operands prose and timing table)"
  - "ADC A, (IX+d) prefix byte printed as 1 1 0 1 1 1 1 0 (DE) next to side label DD (should be 1 1 0 1 1 1 0 1)"
  - "M Cycle (timing table header singular instead of M Cycles)"
---

# ADC A, s

## Operation

A ← A + s + CY

## Op Code

`ADC`

## Operands

*A*, *s*

This *s* operand is any of *r*, *n*, *(HL)*, *(IX+d)*, or *(lY+d)* as defined for the analogous ADD instruction. These possible op code/operand combinations are assembled as follows in the object code:

**ADC A,r**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | *r\** |||

**ADC A,n**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | `CE` |
| *n* |||||||| |

**ADC A, (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | `8E` |

**ADC A, (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | `DD` |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | `8E` |
| *d* |||||||| |

**ADC A, (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | `8E` |
| *d* |||||||| |

*r* identifies registers B, C, D, E, H, L, or A, assembled as follows in the object code field:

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

The *s* operand, along with the Carry Flag (C in the F Register) is added to the contents of the Accumulator, and the result is stored in the Accumulator.

| Instruction | M Cycle | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| ADC A, r | 1 | 4 | 1.00 |
| ADC A, n | 2 | 7 (4, 3) | 1.75 |
| ADC A, (HL) | 2 | 7 (4, 3) | 1.75 |
| ADC A, (IX+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |
| ADC A, (lY+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if carry from bit 3; otherwise, it is reset.

P/V is set if overflow; otherwise, it is reset.

N is reset.

C is set if carry from bit 7; otherwise, it is reset.

## Example

If the Accumulator contents are `16h`, the Carry Flag is set, the HL register pair contains `6666h`, and address `6666h` contains `10h`, then upon the execution of an `ADC A, (HL)` instruction, the Accumulator contains `27h`.
