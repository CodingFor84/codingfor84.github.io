---
source: z80_cpu_user_manual.pdf
pdfPages: "127"
printedPages: "113"
section: "LD SP, IX"
group: "16-Bit Load Group"
pageCoverage: "127 full"
---

# LD SP, IX

## Operation

SP ← IX

## Op Code

`LD`

## Operands

*SP*, *IX*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | `F9` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The 2-byte contents of Index Register IX are loaded to the Stack Pointer (SP).

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 10 (4, 6) | 2.50 |

## Condition Bits Affected

None.

## Example

If Index Register IX contains `98DAh`, then upon the execution of an `LD SP, IX` instruction, the Stack Pointer also contains `98DAh`.
