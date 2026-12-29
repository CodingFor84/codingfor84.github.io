---
source: z80_cpu_user_manual.pdf
pdfPages: "91-92"
printedPages: "77-78"
section: "LD r, (IY+d)"
group: "8-Bit Load Group"
pageCoverage: "91 full; 92 full"
possibleTypos:
  - "r ← (IY+D) (uppercase D in Operation)"
  - "r, (lY+d) (lowercase l instead of I in Operands)"
  - "The operand (lY+d) (lowercase l instead of I in Description)"
---

# LD r, (IY+d)

## Operation

r ← (IY+D)

## Op Code

`LD`

## Operands

*r*, *(lY+d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 1 | *r* ||| 1 | 1 | 0 | |
| *d* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The operand *(lY+d)* loads the contents of Index Register IY summed with two’s-complement displacement integer, *d*, to register *r*, in which *r* identifies registers A, B, C, D, E, H, or L, assembled as follows in the object code:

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
| 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

None.

## Example

If Index Register IY contains the number `25AFh`, the instruction `LD B, (IY+19h)` allows the calculation of the sum `25AFh` + `19h`, which points to memory location `25C8h`. If this address contains byte `39h`, the instruction results in Register B also containing `39h`.
