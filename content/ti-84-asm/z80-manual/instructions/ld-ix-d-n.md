---
source: z80_cpu_user_manual.pdf
pdfPages: "100"
printedPages: "86"
section: "LD (IX+d), n"
group: "8-Bit Load Group"
pageCoverage: "100 full"
possibleTypos:
  - "19 (4, 4, 3,5,3) (missing spaces after commas in T States)"
---

# LD (IX+d), n

## Operation

(IX+d) ← n

## Op Code

`LD`

## Operands

*(IX+d)*, *n*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | `36` |
| *d* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The *n* operand is loaded to the memory address specified by the sum of Index Register IX and the two’s complement displacement operand *d*.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 19 (4, 4, 3,5,3) | 4.75 |

## Condition Bits Affected

None.

## Example

If Index Register IX contains the number `219Ah`, then upon execution of an LD *(IX+5h)*, `5Ah` instruction, byte `5Ah` is contained in memory address `219Fh`.
