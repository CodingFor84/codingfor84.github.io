---
source: z80_cpu_user_manual.pdf
pdfPages: "206-207"
printedPages: "192-193"
section: "SBC HL, ss"
group: "16-Bit Arithmetic Group"
pageCoverage: "206 full; 207 full"
---

# SBC HL, ss

## Operation

HL ← HL – ss – CY

## Op Code

`SBC`

## Operands

*HL*, *ss*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | *s* | *s* | 0 | 0 | 1 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the register pair ss (any of register pairs BC, DE, HL, or SP) and the Carry Flag (C flag in the F Register) are subtracted from the contents of register pair HL, and the result is stored in HL. In the assembled object code, operand ss is specified as follows:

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

H is set if borrow from bit 12; otherwise, it is reset.

P/V is set if overflow; otherwise, it is reset.

N is set.

C is set if borrow; otherwise, it is reset.

## Example

If the HL register pair contains `9999h`, register pair DE contains `1111h`, and the Carry flag is set, then upon the execution of an `SBC HL, DE` instruction, HL contains `8887h`.
