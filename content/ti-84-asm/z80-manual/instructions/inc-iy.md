---
source: z80_cpu_user_manual.pdf
pdfPages: "214"
printedPages: "200"
section: "INC IY"
group: "16-Bit Arithmetic Group"
pageCoverage: "214 full"
possibleTypos:
  - "If the index register contains 2977h (omits IY after index register in Example)"
---

# INC IY

## Operation

IY ← IY + 1

## Op Code

`INC`

## Operand

*IY*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | `23` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Index Register IY are incremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 10 (4, 6) | 2.50 |

## Condition Bits Affected

None.

## Example

If the index register contains `2977h`, then upon the execution of an `INC IY` instruction, Index Register IY contains `2978h`.
