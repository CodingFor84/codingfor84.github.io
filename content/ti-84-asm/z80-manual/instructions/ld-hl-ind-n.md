---
source: z80_cpu_user_manual.pdf
pdfPages: "99"
printedPages: "85"
section: "LD (HL), n"
group: "8-Bit Load Group"
pageCoverage: "99 full"
---

# LD (HL), n

## Operation

(HL) ← n

## Op Code

`LD`

## Operands

*(HL)*, *n*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| *n* ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The *n* integer is loaded to the memory address specified by the contents of the HL register pair.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 10 (4, 3, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

If the HL register pair contains `4444h`, the instruction LD *(HL)*, `28h` results in the memory location `4444h` containing byte `28h`.
