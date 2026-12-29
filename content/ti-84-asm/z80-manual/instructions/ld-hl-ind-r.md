---
source: z80_cpu_user_manual.pdf
pdfPages: "93-94"
printedPages: "79-80"
section: "LD (HL), r"
group: "8-Bit Load Group"
pageCoverage: "93 full; 94 full"
---

# LD (HL), r

## Operation

(HL) ← r

## Op Code

`LD`

## Operands

*(HL)*, *r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | 1 | 1 | 0 | *r* |||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register *r* are loaded to the memory location specified by the contents of the HL register pair. The *r* symbol identifies registers A, B, C, D, E, H, or L, assembled as follows in the object code:

| Register | r |
| :-: | :-: |
| A | `111` |
| B | `000` |
| C | `001` |
| D | `010` |
| E | `011` |
| H | `100` |
| L | `101` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

If the contents of register pair HL specify memory location `2146h` and Register B contains byte `29h`, then upon the execution of an LD *(HL)*, *B* instruction, memory address `2146h` also contains `29h`.
