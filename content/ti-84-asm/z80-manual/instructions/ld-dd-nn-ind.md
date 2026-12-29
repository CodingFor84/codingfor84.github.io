---
source: z80_cpu_user_manual.pdf
pdfPages: "117-118"
printedPages: "103-104"
section: "LD dd, (nn)"
group: "16-Bit Load Group"
pageCoverage: "117 full; 118 full"
possibleTypos:
  - "If Address 2130h (Example; capital A in Address vs lowercase address 2131h)"
---

# LD dd, (nn)

## Operation

ddh ← (nn+1) ddl ← (nn)

## Op Code

`LD`

## Operands

*dd*, *(nn)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | d | d | 1 | 0 | 1 | 1 | |
| *n* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of address *(nn)* are loaded to the low-order portion of register pair *dd*, and the contents of the next highest memory address *(nn+1)* are loaded to the high-order portion of *dd*. Register pair *dd* defines BC, DE, HL, or SP register pairs, assembled as follows in the object code:

| Pair | dd |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| SP | `11` |

The first *n* operand after the op code is the low-order byte of *(nn)*.


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 20 (4, 4, 3, 3, 3, 3) | 5.00 |

## Condition Bits Affected

None.

## Example

If Address `2130h` contains `65h` and address `2131h` contains `78h`, then upon the execution of an `LD BC, (2130h)` instruction, the BC register pair contains `7865h`.
