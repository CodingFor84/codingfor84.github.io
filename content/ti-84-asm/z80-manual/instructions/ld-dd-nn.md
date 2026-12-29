---
source: z80_cpu_user_manual.pdf
pdfPages: "113"
printedPages: "99"
section: "LD dd, nn"
group: "16-Bit Load Group"
pageCoverage: "113 full"
---

# LD dd, nn

## Operation

dd ← nn

## Op Code

`LD`

## Operands

*dd*, *nn*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | d | d | 0 | 0 | 0 | 1 |
| *n* ||||||||
| *n* ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The 2-byte integer *nn* is loaded to the *dd* register pair, in which *dd* defines the BC, DE, HL, or SP register pairs, assembled as follows in the object code:

| Pair | dd |
| :-: | :-: |
| BC | `00` |
| DE | `01` |
| HL | `10` |
| SP | `11` |

The first *n* operand after the op code is the low-order byte.


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 10 (4, 3, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

Upon the execution of an `LD HL, 5000h` instruction, the HL register pair contains `5000h`.
