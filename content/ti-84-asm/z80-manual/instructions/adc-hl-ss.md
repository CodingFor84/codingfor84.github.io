---
source: z80_cpu_user_manual.pdf
pdfPages: "204-205"
printedPages: "190-191"
section: "ADC HL, ss"
group: "16-Bit Arithmetic Group"
pageCoverage: "204 full; 205 full"
---

# ADC HL, ss

## Operation

HL ← HL + ss + CY

## Op Code

`ADC`

## Operands

*HL*, *ss*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | *s* | *s* | 1 | 0 | 1 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register pair ss (any of register pairs BC, DE, HL, or SP) are added with the Carry flag (C flag in the F Register) to the contents of register pair HL, and the result is stored in HL. In the assembled object code, operand *ss* is specified as follows:

| Register Pair | ss |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| SP | `11` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 15 (4, 4, 4, 3) | 3.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if carry from bit 11; otherwise, it is reset.

P/V is set if overflow; otherwise, it is reset.

N is reset.

C is set if carry from bit 15; otherwise, it is reset.

## Example

If register pair BC contains `2222h`, register pair HL contains `5437h`, and the Carry Flag is set, then upon the execution of an `ADC HL, BC` instruction, HL contains `765Ah`.
