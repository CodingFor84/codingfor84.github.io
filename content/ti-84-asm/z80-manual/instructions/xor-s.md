---
source: z80_cpu_user_manual.pdf
pdfPages: "175-176"
printedPages: "161-162"
section: "XOR s"
group: "8-Bit Arithmetic Group"
pageCoverage: "175 full; 176 full"
possibleTypos:
  - "(lY+d) (lowercase l instead of I in Operands prose and timing table)"
  - "Op Code/operand (capitalized Op Code in prose)"
  - "1l1 (Register A binary code has lowercase l instead of 1 in middle digit)"
---

# XOR s

## Operation

A ← A ⊕ s

## Op Code

`XOR`

## Operands

*s*

The *s* operand is any of *r*, *n*, *(HL)*, *(IX+d)*, or *(lY+d)*, as defined for the analogous ADD instructions. These possible Op Code/operand combinations are assembled as follows in the object code:

**XOR r\***

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 0 | 1 | *r\** |||

**XOR n**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | `EE` |
| *n* |||||||| |

**XOR (HL)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | `AE` |

**XOR (IX+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | `AE` |
| *d* |||||||| |

**XOR (IY+d)**

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | `AE` |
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
| A | `1l1` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The logical exclusive-OR operation is performed between the byte specified by the *s* operand and the byte contained in the Accumulator; the result is stored in the Accumulator.

| Instruction | M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: | :-: |
| XOR r | 1 | 4 | 1.00 |
| XOR n | 2 | 7 (4, 3) | 1.75 |
| XOR (HL) | 2 | 7 (4, 3) | 1.75 |
| XOR (IX+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |
| XOR (lY+d) | 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is reset.

P/V is set if parity even; otherwise, it is reset.

N is reset.

C is reset.

## Example

If the Accumulator contains `96h` (`1001 0110`), then upon the execution of an `XOR 5Dh` (`5Dh` = `0101 1101`) instruction, the Accumulator contains `CBh` (`1100 1011`).
