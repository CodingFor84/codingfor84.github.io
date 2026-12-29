---
source: z80_cpu_user_manual.pdf
pdfPages: "200"
printedPages: "186"
section: "IM 2"
group: "General-Purpose Arithmetic and CPU Control Groups"
pageCoverage: "200 full"
---

# IM 2

## Operation

Set Interrupt Mode 2

## Op Code

`IM`

## Operand

*2*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | `5E` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The `IM 2` instruction sets the vectored Interrupt Mode 2. This mode allows an indirect call to any memory location by an 8-bit vector supplied from the peripheral device. This vector then becomes the least-significant eight bits of the indirect pointer, while the I Register in the CPU provides the most-significant eight bits. This address points to an address in a vector table that is the starting address for the interrupt service routine.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 2.00 |

## Condition Bits Affected

None.
