---
source: z80_cpu_user_manual.pdf
pdfPages: "89-90"
printedPages: "75-76"
section: "LD r, (IX+d)"
group: "8-Bit Load Group"
pageCoverage: "89 full; 90 full"
possibleTypos:
  - "4 MHz E.T. printed as 2.50 (19 T states at 4 MHz is 4.75)"
---

# LD r, (IX+d)

## Operation

r ← (IX+d)

## Op Code

`LD`

## Operands

*r*, *(IX+d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 1 | *r* ||| 1 | 1 | 0 | |
| *d* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The *(IX+d)* operand (i.e., the contents of Index Register IX summed with two’s-complement displacement integer *d*) is loaded to register *r*, in which *r* identifies registers A, B, C, D, E, H, or L, assembled as follows in the object code:

| Register | r |
| :-: | :-: |
| A | `111` |
| B | `000` |
| C | `001` |
| D | `010` |
| E | `011` |
| H | `100` |
| L | `101` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 19 (4, 4, 3, 5, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

If Index Register IX contains the number `25AFh`, the instruction `LD B, (IX+19h)` allows the calculation of the sum `25AFh` + `19h`, which points to memory location `25C8h`. If this address contains byte `39h`, the instruction results in Register B also containing `39h`.
