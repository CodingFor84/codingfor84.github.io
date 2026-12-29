---
source: z80_cpu_user_manual.pdf
pdfPages: "197"
printedPages: "183"
section: "EI"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "197 full"
possibleTypos:
  - "(IFFI and IFF2) (capital I instead of numeral 1 in IFF1)"
  - "flip flops (missing hyphen; DI uses flip-flops)"
  - "enabled then upon the execution of an the RETI instruction. (garbled wording with stray then and duplicate an the)"
---

# EI

## Operation

IFF ← 1

## Op Code

`EI`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The enable interrupt instruction sets both interrupt enable flip flops (IFFI and IFF2) to a logic 1, allowing recognition of any maskable interrupt.

::: info Note:
During the execution of this instruction and the following instruction, maskable interrupts are disabled.
:::

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

None.

## Example

When the CPU executes an `EI` `RETI` instruction, the maskable interrupt is enabled then upon the execution of an the `RETI` instruction.
