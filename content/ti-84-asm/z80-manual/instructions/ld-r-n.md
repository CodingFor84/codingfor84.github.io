---
source: z80_cpu_user_manual.pdf
pdfPages: "86-87"
printedPages: "72-73"
section: "LD r,n"
group: "8-Bit Load Group"
pageCoverage: "86 full; 87 full"
possibleTypos:
  - "LD r,n (heading missing space after comma)"
  - "LD E, A5h (italic E in Example)"
---

# LD r,n

## Operation

r ← n

## Op Code

`LD`

## Operands

*r*, *n*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | *r* ||| 1 | 1 | 0 |
| *n* ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The 8-bit integer *n* is loaded to any register *r*, in which *r* identifies registers A, B, C, D, E, H, or L, assembled as follows in the object code:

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
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

Upon the execution of an LD *E*, `A5h` instruction, Register E contains `A5h`.
