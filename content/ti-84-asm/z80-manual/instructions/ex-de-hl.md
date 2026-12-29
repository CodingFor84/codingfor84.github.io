---
source: z80_cpu_user_manual.pdf
pdfPages: "138"
printedPages: "124"
section: "EX DE, HL"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "138 full"
---

# EX DE, HL

## Operation

DE ↔ HL

## Op Code

`EX`

## Operands

*DE*, *HL*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The 2-byte contents of register pairs DE and HL are exchanged.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

None.

## Example

If register pair DE contains `2822h` and register pair HL contains `499Ah`, then upon the execution of an `EX DE, HL` instruction, register pair DE contains `499Ah` and register pair HL contains `2822h`.
