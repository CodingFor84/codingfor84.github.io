---
source: z80_cpu_user_manual.pdf
pdfPages: "281-282"
printedPages: "267-268"
section: "JR C, e"
group: "Jump Group"
pageCoverage: "281 full; 282 full"
possibleTypos:
  - "PC+ e (missing space before + in Operation)"
  - "If condition is met (missing colon after met)"
  - "The resulting object code and final Program Counter value is shown (subject-verb mismatch)"
---

# JR C, e

## Operation

If C = 0, continue<br>
If C = 1, PC ← PC+ e

## Op Code

`JR`

## Operands

*C*, *e*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |
| *e*−2 ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction provides for conditional branching to other segments of a program depending on the results of a test on the Carry Flag. If the flag = 1, the value of displacement *e* is added to the Program Counter (PC) and the next instruction is fetched from the location designated by the new contents of the PC. The jump is measured from the address of the instruction op code and contains a range of –126 to +129 bytes. The assembler automatically adjusts for the twice incremented PC.

If the flag = 0, the next instruction executed is taken from the location following this instruction. If condition is met

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 3, 5) | 3.00 |

If condition is not met:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

The Carry flag is set and it is required to jump back four locations from 480. The assembly language statement is `JR C, $–4`

The resulting object code and final Program Counter value is shown in the following table:

| Location | Instruction |
| :-: | :-: |
| 47C | ← PC after jump |
| 47D | – |
| 47E | – |
| 47F | – |
| 480 | 38 |
| 481 | FA (two’s complement – 6) |
