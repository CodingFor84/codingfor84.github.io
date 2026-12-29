---
source: z80_cpu_user_manual.pdf
pdfPages: "140"
printedPages: "126"
section: "EXX"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "140 full"
possibleTypos:
  - "(BC) ↔ (BC′), (DE) ↔ (DE′), (HL) ↔ (HL′) (parentheses normally denote memory indirection, though registers themselves are exchanged)"
---

# EXX

## Operation

(BC) ↔ (BC′), (DE) ↔ (DE′), (HL) ↔ (HL′)

## Op Code

`EXX`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

Each 2-byte value in register pairs BC, DE, and HL is exchanged with the 2-byte value in BC', DE', and HL', respectively.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

None.

## Example

If register pairs BC, DE, and HL contain `445Ah`, `3DA2h`, and `8859h`, respectively, and register pairs BC’, DE’, and HL’ contain `0988h`, `9300h`, and `00E7h`, respectively, then upon the execution of an `EXX` instruction, BC contains `0988h`; DE contains `9300h`; HL contains `00E7h`; BC’ contains `445Ah`; DE’ contains `3DA2h`; and HL’ contains `8859h`.
