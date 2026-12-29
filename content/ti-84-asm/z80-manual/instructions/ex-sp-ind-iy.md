---
source: z80_cpu_user_manual.pdf
pdfPages: "143"
printedPages: "129"
section: "EX (SP), IY"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "143 full"
---

# EX (SP), IY

## Operation

IYH ↔ (SP+1), IYL ↔ (SP)

## Op Code

`EX`

## Operands

*(SP)*, *IY*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | `E3` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The low-order byte in Index Register IY is exchanged with the contents of the memory address specified by the contents of register pair SP (Stack Pointer), and the high-order byte of IY is exchanged with the next highest memory address (SP+1).

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 23 (4, 4, 3, 4, 3, 5) | 5.75 |

## Condition Bits Affected

None.

## Example

If Index Register IY contains `3988h`, the SP register pair contains `0100h`, memory location `0100h` contains byte `90h`, and memory location `0101h` contains byte `48h`, then the instruction `EX (SP), IY` results in the IY register pair containing number `4890h`, memory location `0100h` containing `88h`, memory location `0101h` containing `39h`, and the Stack Pointer containing `0100h`.
