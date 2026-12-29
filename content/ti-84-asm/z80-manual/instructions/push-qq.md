---
source: z80_cpu_user_manual.pdf
pdfPages: "129-130"
printedPages: "115-116"
section: "PUSH qq"
group: "16-Bit Load Group"
pageCoverage: "129 full; 130 full"
---

# PUSH qq

## Operation

(SP – 2) ← qqL, (SP – 1) ← qqH

## Op Code

`PUSH`

## Operand

*qq*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | q | q | 0 | 1 | 0 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the register pair *qq* are pushed to the external memory last-in, first-out (LIFO) stack. The Stack Pointer (SP) Register pair holds the 16-bit address of the current top of the Stack. This instruction first decrements SP and loads the high-order byte of register pair *qq* to the memory address specified by the SP. The SP is decremented again and loads the low-order byte of *qq* to the memory location corresponding to this new address in the SP. The operand *qq* identifies register pair BC, DE, HL, or AF, assembled as follows in the object code:

| Pair | qq |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| AF | `11` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 11 (5, 3, 3) | 2.75 |

## Condition Bits Affected

None.

## Example

If the AF Register pair contains `2233h` and the Stack Pointer contains `1007h`, then upon the execution of a `PUSH AF` instruction, memory address `1006h` contains `22h`, memory address `1005h` contains `33h`, and the Stack Pointer contains `1005h`.
