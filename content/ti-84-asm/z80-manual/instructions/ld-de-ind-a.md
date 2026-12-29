---
source: z80_cpu_user_manual.pdf
pdfPages: "106"
printedPages: "92"
section: "LD (DE), A"
group: "8-Bit Load Group"
pageCoverage: "106 full"
possibleTypos:
  - "execution of a LD (DE), A instruction (article 'a' instead of 'an' before LD)"
---

# LD (DE), A

## Operation

(DE) ← A

## Op Code

`LD`

## Operands

*(DE)*, *A*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator are loaded to the memory location specified by the contents of the DE register pair.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

If register pair DE contains `1128h` and the Accumulator contains byte `A0h`, then the execution of a LD *(DE)*, *A* instruction results in `A0h` being stored in memory location `1128h`.
