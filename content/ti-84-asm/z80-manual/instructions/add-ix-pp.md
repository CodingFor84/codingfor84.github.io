---
source: z80_cpu_user_manual.pdf
pdfPages: "208-209"
printedPages: "194-195"
section: "ADD IX, pp"
group: "16-Bit Arithmetic Group"
pageCoverage: "208 full; 209 full"
possibleTypos:
  - "Register Pair table header printed as ss instead of pp"
  - "IX contains 333h (missing digit; 3333h + 5555h = 8888h, whereas 0333h + 5555h = 5888h)"
---

# ADD IX, pp

## Operation

IX ← IX + pp

## Op Code

`ADD`

## Operands

*IX*, *pp*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | *p* | *p* | 1 | 0 | 0 | 1 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register pair pp (any of register pairs BC, DE, IX, or SP) are added to the contents of Index Register IX, and the results are stored in IX. In the assembled object code, operand *pp* is specified as follows:

| Register Pair | ss |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| IX | `10` |
| SP | `11` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 15 (4, 4, 4, 3) | 3.75 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H is set if carry from bit 11; otherwise, it is reset.

P/V is not affected.

N is reset.

C is set if carry from bit 15; otherwise, it is reset.

## Example

If Index Register IX contains `333h` and register pair BC contains `5555h`, then upon the execution of an `ADD IX, BC` instruction, IX contains `8888h`.
