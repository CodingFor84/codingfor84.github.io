---
source: z80_cpu_user_manual.pdf
pdfPages: "283-284"
printedPages: "269-270"
section: "JR NC, e"
group: "Jump Group"
pageCoverage: "283 full; 284 full"
possibleTypos:
  - "If the condition is not met: M Cycles printed as 7 (should be 2; T States is 7 (4, 3))"
---

# JR NC, e

## Operation

If C = 1, continue<br>
If C = 0, PC ← PC + e

## Op Code

`JR`

## Operands

*NC*, *e*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| *e*−2 ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction provides for conditional branching to other segments of a program depending on the results of a test on the Carry Flag. If the flag is equal to 0, the value of displacement *e* is added to the Program Counter (PC) and the next instruction is fetched from the location designated by the new contents of the PC. The jump is measured from the address of the instruction op code and contains a range of –126 to +129 bytes. The assembler automatically adjusts for the twice incremented PC.

If the flag = 1, the next instruction executed is taken from the location following this instruction.

If the condition is met:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 3, 5) | 3.00 |

If the condition is not met:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 7 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

The Carry Flag is reset and it is required to repeat the jump instruction. The assembly language statement is `JR NC, $`

The resulting object code and Program Counter after the jump are:

| Location | Instruction |
| :-: | :-: |
| 480 | 30 ← PC after jump |
| 481 | 00 |
