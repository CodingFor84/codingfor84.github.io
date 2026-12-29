---
source: z80_cpu_user_manual.pdf
pdfPages: "173-174"
printedPages: "159-160"
section: "OR s"
group: "8-Bit Arithmetic Group"
pageCoverage: "173 full; 174 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operands prose and timing table)"
  - "B, C–, D, E, H, L, or A (stray en-dash after C)"
  - "P/V is set if overflow; otherwise, it is reset. (should be set if parity even; otherwise, it is reset)"
  - "48h (0100 0100) (0100 0100 is 44h; 48h is 0100 1000)"
---

# OR s

## Operation

A ← A ∨ s

## Op Code

`OR`

## Operands

*s*

The *s* operand is any of *r*, *n*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous ADD instructions. These possible op code/operand combinations are assembled as follows in the object code:

**OR r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 1 | 0 | *r\** |||

**OR n**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | `F6` |
| *n* |||||||| |

**OR (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | `B6` |

**OR (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | `B6` |
| *d* |||||||| |

**OR (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | `B6` |
| *d* |||||||| |

*r* identifies registers B, C–, D, E, H, L, or A specified in the assembled object code field, as follows:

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

A logical OR operation is performed between the byte specified by the *s* operand and the byte contained in the Accumulator; the result is stored in the Accumulator.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| OR r | 1 | 4 | 1.00 |
| OR n | 2 | 7 (4, 3) | 1.75 |
| OR (HL) | 2 | 7 (4, 3) | 1.75 |
| OR (IX+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |
| OR (lY+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if overflow; otherwise, it is reset.

N is reset.

C is reset.

## Example

If the H Register contains `48h` (`0100 0100`), and the Accumulator contains `12h` (`0001 0010`), then upon the execution of an `OR H` instruction, the Accumulator contains `5Ah` (`0101 1010`).
