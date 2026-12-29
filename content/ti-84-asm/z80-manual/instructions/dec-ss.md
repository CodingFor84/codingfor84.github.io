---
source: z80_cpu_user_manual.pdf
pdfPages: "215"
printedPages: "201"
section: "DEC ss"
group: "16-Bit Arithmetic Group"
pageCoverage: "215 full"
possibleTypos:
  - "an DEC HL instruction (an instead of a in Example)"
---

# DEC ss

## Operation

ss ← ss – 1

## Op Code

`DEC`

## Operand

*ss*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | *s* | *s* | 1 | 0 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register pair ss (any of the register pairs BC, DE, HL, or SP) are decremented. In the assembled object code, operand ss is specified as follows:

| Register Pair | ss |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| SP | `11` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 6 | 1.50 |

## Condition Bits Affected

None.

## Example

If register pair HL contains `1001h`, then upon the execution of an `DEC HL` instruction, HL contains `1000h`.
