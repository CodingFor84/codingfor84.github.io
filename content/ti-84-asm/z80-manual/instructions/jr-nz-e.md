---
source: z80_cpu_user_manual.pdf
pdfPages: "287-288"
printedPages: "273-274"
section: "JR NZ, e"
group: "Jump Group"
pageCoverage: "287 full; 288 full"
possibleTypos:
  - "PC ← pc + e (lowercase pc in Operation)"
  - "The resulting object code and final Program Counter value is: (subject-verb mismatch)"
---

# JR NZ, e

## Operation

If Z = 1, continue<br>
If Z = 0, PC ← pc + e

## Op Code

`JR`

## Operands

*NZ*, *e*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| *e*−2 ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction provides for conditional branching to other segments of a program depending on the results of a test on the Zero Flag. If the flag = 0, the value of displacement *e* is added to the Program Counter (PC) and the next instruction is fetched from the location designated by the new contents of the PC. The jump is measured from the address of the instruction op code and contains a range of –126 to +129 bytes. The assembler automatically adjusts for the twice incremented PC.

If the Zero Flag = 1, the next instruction executed is taken from the location following this instruction.

If the condition is met:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 3, 5) | 3.00 |

If the condition is not met:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

The Zero Flag is reset and it is required to jump back four locations from 480. The assembly language statement is `JR NZ, $–4`

The resulting object code and final Program Counter value is:

| Location | Instruction |
| :-: | :-: |
| 47C | ← PC after jump |
| 47D | – |
| 47E | – |
| 47F | – |
| 480 | 20 |
| 481 | FA (two’s complement – 6) |
