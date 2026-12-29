---
source: z80_cpu_user_manual.pdf
pdfPages: "309"
printedPages: "295"
section: "IN A, (n)"
group: "Input and Output Group"
pageCoverage: "309 full"
possibleTypos:
  - "4 MHz LT. (timing table header; should be 4 MHz E.T.)"
---

# IN A, (n)

## Operation

A ← (n)

## Op Code

`IN`

## Operands

*A*, *(n)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | `DB` |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The operand *n* is placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. The contents of the Accumulator also appear on the top half (A8 through A15) of the address bus at this time. Then one byte from the selected port is placed on the data bus and written to the Accumulator (Register A) in the CPU.

| M Cycles | T States | 4 MHz LT. |
| :-: | :-: | :-: |
| 3 | 11 (4, 3, 4) | 2.75 |

## Condition Bits Affected

None.

## Example

The Accumulator contains `23h`, and byte `7Bh` is available at the peripheral device mapped to I/O port address `01h`. Upon the execution of an `IN A, (01h)` instruction, the Accumulator contains `7Bh`.
