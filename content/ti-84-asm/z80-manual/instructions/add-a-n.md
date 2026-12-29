---
source: z80_cpu_user_manual.pdf
pdfPages: "161"
printedPages: "147"
section: "ADD A, n"
group: "8-Bit Arithmetic Group"
pageCoverage: "161 full"
---

# ADD A, n

## Operation

A ← A + n

## Op Code

`ADD`

## Operands

*A*, *n*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | `C6` |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The *n* integer is added to the contents of the Accumulator, and the results are stored in the Accumulator.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if carry from bit 3; otherwise, it is reset.

P/V is set if overflow; otherwise, it is reset.

N is reset.

C is set if carry from bit 7; otherwise, it is reset.

## Example

If the Accumulator contains `23h`, then upon the execution of an `ADD A, 33h` instruction, the Accumulator contains `56h`.
