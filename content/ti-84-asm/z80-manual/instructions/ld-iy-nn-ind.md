---
source: z80_cpu_user_manual.pdf
pdfPages: "120"
printedPages: "106"
section: "LD IY, (nn)"
group: "16-Bit Load Group"
pageCoverage: "120 full"
possibleTypos:
  - "IYl ← nn) (Operation; missing opening parenthesis before nn)"
---

# LD IY, (nn)

## Operation

IYh ← (nn+1), IYl ← nn)

## Op Code

`LD`

## Operands

*IY*, *(nn)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | `2A` |
| *n* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of address *(nn)* are loaded to the low-order portion of Index Register IY, and the contents of the next highest memory address *(nn+1)* are loaded to the high-order portion of IY. The first *n* operand after the op code is the low-order byte of *nn*.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 20 (4, 4, 3, 3, 3, 3) | 5.00 |

## Condition Bits Affected

None.

## Example

If address `6666h` contains `92h`, and address `6667h` contains `DAh`, then upon the execution of an `LD IY, (6666h)` instruction, Index Register IY contains `DA92h`.
