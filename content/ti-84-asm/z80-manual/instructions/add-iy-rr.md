---
source: z80_cpu_user_manual.pdf
pdfPages: "210-211"
printedPages: "196-197"
section: "ADD IY, rr"
group: "16-Bit Arithmetic Group"
pageCoverage: "210 full; 211 full"
possibleTypos:
  - "Register Pair table header printed as ss instead of rr"
  - "IY contains 333h and register pair BC contains 555h (missing digits; 3333h + 5555h = 8888h, whereas 0333h + 0555h = 0888h)"
---

# ADD IY, rr

## Operation

IY ← IY + rr

## Op Code

`ADD`

## Operands

*IY*, *rr*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | *r* | *r* | 1 | 0 | 0 | 1 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register pair *rr* (any of register pairs BC, DE, IY, or SP) are added to the contents of Index Register IY, and the result is stored in IY. In the assembled object code, the *rr* operand is specified as follows:

| Register Pair | ss |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| IY | `10` |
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

If Index Register IY contains `333h` and register pair BC contains `555h`, then upon the execution of an `ADD IY, BC` instruction, IY contains `8888h`.
