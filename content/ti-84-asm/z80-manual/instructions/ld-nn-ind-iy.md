---
source: z80_cpu_user_manual.pdf
pdfPages: "125"
printedPages: "111"
section: "LD (nn), IY"
group: "16-Bit Load Group"
pageCoverage: "125 full"
---

# LD (nn), IY

## Operation

(nn+1) ← IYh, (nn) ← IYl

## Op Code

`LD`

## Operands

*(nn)*, *IY*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | `22` |
| *n* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The low-order byte in Index Register IY is loaded to memory address *(nn)*; the upper order byte is loaded to memory location *(nn+1)*. The first *n* operand after the op code is the low-order byte of *nn*.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 20 (4, 4, 3, 3, 3, 3) | 5.00 |

## Condition Bits Affected

None.

## Example

If Index Register IY contains `4174h`, then upon the execution of an `LD (8838h), IY` instruction, memory location `8838h` contains `74h` and memory location `8839h` contains `41h`.
