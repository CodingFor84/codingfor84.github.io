---
source: z80_cpu_user_manual.pdf
pdfPages: "167-168"
printedPages: "153-154"
section: "SUB s"
group: "8-Bit Arithmetic Group"
pageCoverage: "167 full; 168 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operands prose and timing table)"
  - "M Cycle (timing table header singular instead of M Cycles)"
---

# SUB s

## Operation

A ← A – s

## Op Code

`SUB`

## Operands

*s*

This *s* operand is any of *r*, *n*, *(HL)*, *(IX+d)*, or *(lY+d)* as defined for the analogous ADD instruction. These possible op code/operand combinations are assembled as follows in the object code:

**SUB r**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 1 | 0 | *r\** |||

**SUB n**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | `D6` |
| *n* |||||||| |

**SUB (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | `96` |

**SUB (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | `96` |
| *d* |||||||| |

**SUB (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | `96` |
| *d* |||||||| |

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

The *s* operand is subtracted from the contents of the Accumulator, and the result is stored in the Accumulator.

| Instruction | M Cycle | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| SUB r | 1 | 4 | 1.00 |
| SUB n | 2 | 7 (4, 3) | 1.75 |
| SUB (HL) | 2 | 7 (4, 3) | 1.75 |
| SUB (IX+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |
| SUB (lY+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if borrow from bit 4; otherwise, it is reset.

P/V is set if overflow; otherwise, it is reset.

N is set.

C is set if borrow; otherwise, it is reset.

## Example

If the Accumulator contents are `29h`, and the D Register contains `11h`, then upon the execution of a `SUB D` instruction, the Accumulator contains `18h`.
