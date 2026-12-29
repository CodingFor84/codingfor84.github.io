---
source: z80_cpu_user_manual.pdf
pdfPages: "115"
printedPages: "101"
section: "LD IY, nn"
group: "16-Bit Load Group"
pageCoverage: "115 full"
---

# LD IY, nn

## Operation

IY ← nn

## Op Code

`LD`

## Operands

*IY*, *nn*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | `21` |
| *n* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The *nn* integer is loaded to Index Register IY. The first *n* operand after the op code is the low-order byte.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 14 (4, 4, 3, 3) | 3.50 |

## Condition Bits Affected

None.

## Example

Upon the execution of a `LD IY, 7733h` instruction, Index Register IY contains the integer `7733h`.
