---
source: z80_cpu_user_manual.pdf
pdfPages: "139"
printedPages: "125"
section: "EX AF, AF'"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "139 full"
possibleTypos:
  - "Register pair AF consists of registers A′ and F′. (missing prime on AF; should be AF′)"
---

# EX AF, AF'

## Operation

AF ↔ AF'

## Op Code

`EX`

## Operands

*AF*, *AF′*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The 2-byte contents of the register pairs AF and AF' are exchanged. Register pair AF consists of registers A′ and F′.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

None.

## Example

If register pair AF contains `9900h` and register pair AF′ contains `5944h`, the contents of AF are `5944h` and the contents of AF′ are `9900h` upon execution of the `EX AF, AF′` instruction.
