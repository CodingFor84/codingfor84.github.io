---
source: z80_cpu_user_manual.pdf
pdfPages: "128"
printedPages: "114"
section: "LD SP, IY"
group: "16-Bit Load Group"
pageCoverage: "128 full"
---

# LD SP, IY

## Operation

SP ← IY

## Op Code

`LD`

## Operands

*SP*, *IY*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | `F9` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The 2-byte contents of Index Register IY are loaded to the Stack Pointer (SP).

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 10 (4, 6) | 2.50 |

## Condition Bits Affected

None.

## Example

If Index Register IY contains the integer `A227h`, then upon the execution of an `LD SP, IY` instruction, the Stack Pointer also contains `A227h`.
