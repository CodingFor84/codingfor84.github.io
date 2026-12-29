---
source: z80_cpu_user_manual.pdf
pdfPages: "122-123"
printedPages: "108-109"
section: "LD (nn), dd"
group: "16-Bit Load Group"
pageCoverage: "122 full; 123 full"
possibleTypos:
  - "two byte memory address (Description; missing hyphen)"
  - "LD (1000h) , BC (Example; stray space before comma)"
---

# LD (nn), dd

## Operation

(nn+1) ← ddh, (nn) ← ddl

## Op Code

`LD`

## Operands

*(nn)*, *dd*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | d | d | 0 | 0 | 1 | 1 | |
| *n* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The low-order byte of register pair *dd* is loaded to memory address *(nn)*; the upper byte is loaded to memory address *(nn+1)*. Register pair *dd* defines either BC, DE, HL, or SP, assembled as follows in the object code:

| Pair | dd |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| SP | `11` |

The first *n* operand after the op code is the low-order byte of a two byte memory address.


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 20 (4, 4, 3, 3, 3, 3) | 5.00 |

## Condition Bits Affected

None.

## Example

If register pair BC contains the number `4644h`, the instruction `LD (1000h) , BC` results in `44h` in memory location `1000h`, and `46h` in memory location `1001h`.
