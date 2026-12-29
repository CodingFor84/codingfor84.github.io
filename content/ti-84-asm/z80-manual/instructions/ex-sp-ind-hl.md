---
source: z80_cpu_user_manual.pdf
pdfPages: "141"
printedPages: "127"
section: "EX (SP), HL"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "141 full"
---

# EX (SP), HL

## Operation

H ↔ (SP+1), L ↔ (SP)

## Op Code

`EX`

## Operands

*(SP)*, *HL*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The low-order byte contained in register pair HL is exchanged with the contents of the memory address specified by the contents of register pair SP (Stack Pointer), and the high-order byte of HL is exchanged with the next highest memory address (SP+1).

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 19 (4, 3, 4, 3, 5) | 4.75 |

## Condition Bits Affected

None.

## Example

If the HL register pair contains `7012h`, the SP register pair contains `8856h`, the memory location `8856h` contains byte `11h`, and memory location `8857h` contains byte `22h`, then the instruction `EX (SP), HL` results in the HL register pair containing number `2211h`, memory location `8856h` containing byte `12h`, memory location `8857h` containing byte `70h` and Stack Pointer containing `8856h`.
