---
source: z80_cpu_user_manual.pdf
pdfPages: "212"
printedPages: "198"
section: "INC ss"
group: "16-Bit Arithmetic Group"
pageCoverage: "212 full"
possibleTypos:
  - "If the register pair contains 1000h (omits HL after register pair in Example)"
---

# INC ss

## Operation

ss ← ss + 1

## Op Code

`INC`

## Operand

*ss*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | *s* | *s* | 0 | 0 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register pair ss (any of register pairs BC, DE, HL, or SP) are incremented. In the assembled object code, operand ss is specified as follows:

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

If the register pair contains `1000h`, then upon the execution of an `INC HL` instruction, HL contains `1001h`.
