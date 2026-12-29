---
source: z80_cpu_user_manual.pdf
pdfPages: "202-203"
printedPages: "188-189"
section: "ADD HL, ss"
group: "16-Bit Arithmetic Group"
pageCoverage: "202 full; 203 full"
---

# ADD HL, ss

## Operation

HL ← HL + ss

## Op Code

`ADD`

## Operands

*HL*, *ss*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | *s* | *s* | 1 | 0 | 0 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register pair ss (any of register pairs BC, DE, HL, or SP) are added to the contents of register pair HL and the result is stored in HL. In the assembled object code, operand ss is specified as follows:

| Register Pair | ss |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| SP | `11` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 11 (4, 4, 3) | 2.75 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H is set if carry from bit 11; otherwise, it is reset.

P/V is not affected.

N is reset.

C is set if carry from bit 15; otherwise, it is reset.

## Example

If register pair HL contains the integer `4242h` and register pair DE contains `1111h`, then upon the execution of an `ADD HL, DE` instruction, the HL register pair contains `5353h`.
