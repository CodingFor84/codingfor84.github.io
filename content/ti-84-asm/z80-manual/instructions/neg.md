---
source: z80_cpu_user_manual.pdf
pdfPages: "190-191"
printedPages: "176-177"
section: "NEG"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "190 full; 191 full"
possibleTypos:
  - "The 80h address remains unchanged. (Note says address instead of value/contents)"
---

# NEG

## Operation

A ← 0 – A

## Op Code

`NEG`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | `44` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator are negated (two’s complement). This method is the same as subtracting the contents of the Accumulator from zero.

::: info Note:
The `80h` address remains unchanged.
:::

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 2.00 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if borrow from bit 4; otherwise, it is reset.

P/V is set if Accumulator was `80h` before operation; otherwise, it is reset.

N is set.

C is set if Accumulator was not `00h` before operation; otherwise, it is reset.

## Example

The Accumulator contains the following data:

| 1 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |

Upon the execution of a `NEG` instruction, the Accumulator contains:

| 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
