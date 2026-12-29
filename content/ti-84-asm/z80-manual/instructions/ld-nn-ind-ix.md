---
source: z80_cpu_user_manual.pdf
pdfPages: "124"
printedPages: "110"
section: "LD (nn), IX"
group: "16-Bit Load Group"
pageCoverage: "124 full"
---

# LD (nn), IX

## Operation

(nn+1) ← IXh, (nn) ← IXl

## Op Code

`LD`

## Operands

*(nn)*, *IX*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | `22` |
| *n* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The low-order byte in Index Register IX is loaded to memory address *(nn)*; the upper order byte is loaded to the next highest address *(nn+1)*. The first *n* operand after the op code is the low-order byte of *nn*.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 20 (4, 4, 3, 3, 3, 3) | 5.00 |

## Condition Bits Affected

None.

## Example

If Index Register IX contains `5A30h`, then upon the execution of an `LD (4392h), IX` instruction, memory location `4392h` contains number `30h` and location `4393h` contains `5Ah`.
