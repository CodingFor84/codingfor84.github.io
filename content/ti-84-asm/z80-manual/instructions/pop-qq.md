---
source: z80_cpu_user_manual.pdf
pdfPages: "133-134"
printedPages: "119-120"
section: "POP qq"
group: "16-Bit Load Group"
pageCoverage: "133 full; 134 full"
possibleTypos:
  - "r (register table header; should be qq)"
---

# POP qq

## Operation

qqH ← (SP+1), qqL ← (SP)

## Op Code

`POP`

## Operand

*qq*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | q | q | 0 | 0 | 0 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The top two bytes of the external memory last-in, first-out (LIFO) stack are popped to register pair *qq*. The Stack Pointer (SP) Register pair holds the 16-bit address of the current top of the Stack. This instruction first loads to the low-order portion of *qq*, the byte at the memory location corresponding to the contents of SP; then SP is incremented and the contents of the corresponding adjacent memory location are loaded to the high-order portion of *qq* and the SP is now incremented again. The operand *qq* identifies register pair BC, DE, HL, or AF, assembled as follows in the object code:

| Pair | r |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| AF | `11` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 10 (4, 3, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

If the Stack Pointer contains `1000h`, memory location `1000h` contains `55h`, and location `1001h` contains `33h`, the instruction `POP HL` results in register pair HL containing `3355h`, and the Stack Pointer containing `1002h`.
