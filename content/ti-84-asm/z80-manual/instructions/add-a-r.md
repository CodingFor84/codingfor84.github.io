---
source: z80_cpu_user_manual.pdf
pdfPages: "159-160"
printedPages: "145-146"
section: "ADD A, r"
group: "8-Bit Arithmetic Group"
pageCoverage: "159 full; 160 full"
---

# ADD A, r

## Operation

A ← A + r

## Op Code

`ADD`

## Operands

*A*, *r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 0 | *r* |||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register *r* are added to the contents of the Accumulator, and the result is stored in the Accumulator. The *r* symbol identifies the registers A, B, C, D, E, H, or L, assembled as follows in the object code:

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

P/V is set if overflow; otherwise, it is reset.

N is reset.

C is set if carry from bit 7; otherwise, it is reset.

## Example

If the Accumulator contains `44h` and Register C contains `11h`, then upon the execution of an `ADD A, C` instruction, the Accumulator contains `55h`.
