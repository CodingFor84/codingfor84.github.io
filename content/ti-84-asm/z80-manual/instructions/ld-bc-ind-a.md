---
source: z80_cpu_user_manual.pdf
pdfPages: "105"
printedPages: "91"
section: "LD (BC), A"
group: "8-Bit Load Group"
pageCoverage: "105 full"
possibleTypos:
  - "contains 1212h the instruction (missing comma after 1212h in Example)"
---

# LD (BC), A

## Operation

(BC) ← A

## Op Code

`LD`

## Operands

*(BC)*, *A*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator are loaded to the memory location specified by the contents of the register pair BC.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

If the Accumulator contains `7Ah` and the BC register pair contains `1212h` the instruction LD *(BC)*, *A* results in `7Ah` in memory location `1212h`.
