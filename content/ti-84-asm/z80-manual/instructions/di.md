---
source: z80_cpu_user_manual.pdf
pdfPages: "196"
printedPages: "182"
section: "DI"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "196 full"
---

# DI

## Operation

IFF ← 0

## Op Code

`DI`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

`DI` disables the maskable interrupt by resetting the interrupt enable flip-flops (IFF1 and IFF2).

::: info Note:
This instruction disables the maskable interrupt during its execution.
:::

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

None.

## Example

When the CPU executes the instruction `DI` the maskable interrupt is disabled until it is subsequently re-enabled by an `EI` instruction. The CPU does not respond to an Interrupt Request (INT) signal.
