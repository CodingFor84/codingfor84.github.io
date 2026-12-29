---
source: z80_cpu_user_manual.pdf
pdfPages: "217"
printedPages: "203"
section: "DEC IY"
group: "16-Bit Arithmetic Group"
pageCoverage: "217 full"
possibleTypos:
  - "IY ← IY– 1 (missing space before en-dash in Operation)"
---

# DEC IY

## Operation

IY ← IY– 1

## Op Code

`DEC`

## Operand

*IY*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | `2B` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Index Register IY are decremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 10 (4, 6) | 2.50 |

## Condition Bits Affected

None.

## Example

If Index Register IY contains `7649h`, then upon the execution of a `DEC IY` instruction, Index Register IY contains `7648h`.
