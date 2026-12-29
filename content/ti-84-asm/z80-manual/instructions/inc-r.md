---
source: z80_cpu_user_manual.pdf
pdfPages: "179-180"
printedPages: "165-166"
section: "INC r"
group: "8-Bit Arithmetic Group"
pageCoverage: "179 full; 180 full"
---

# INC r

## Operation

r ← r + 1

## Op Code

`INC`

## Operands

*r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | *r* ||| 1 | 0 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Register *r* is incremented and register *r* identifies any of the registers A, B, C, D, E, H, or L, assembled as follows in the object code.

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
| 1 | 4 | 1.00 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if carry from bit 3; otherwise, it is reset.

P/V is set if *r* was `7Fh` before operation; otherwise, it is reset.

N is reset.

C is not affected.

## Example

If the D Register contains `28h`, then upon the execution of an `INC D` instruction, the D Register contains `29h`.
