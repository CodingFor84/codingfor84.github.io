---
source: z80_cpu_user_manual.pdf
pdfPages: "126"
printedPages: "112"
section: "LD SP, HL"
group: "16-Bit Load Group"
pageCoverage: "126 full"
---

# LD SP, HL

## Operation

SP ← HL

## Op Code

`LD`

## Operands

*SP*, *HL*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the register pair HL are loaded to the Stack Pointer (SP).

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 6 | 1.5 |

## Condition Bits Affected

None.

## Example

If the register pair HL contains `442Eh`, then upon the execution of an `LD SP, HL` instruction, the Stack Pointer also contains `442Eh`.
