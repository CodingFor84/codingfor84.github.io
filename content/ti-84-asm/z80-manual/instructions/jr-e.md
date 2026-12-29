---
source: z80_cpu_user_manual.pdf
pdfPages: "279-280"
printedPages: "265-266"
section: "JR e"
group: "Jump Group"
pageCoverage: "279 full; 280 full"
possibleTypos:
  - "The resulting object code and final Program Counter value is shown (subject-verb mismatch)"
---

# JR e

## Operation

PC ← PC + e

## Op Code

`JR`

## Operand

*e*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| *e*−2 ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction provides for unconditional branching to other segments of a program. The value of displacement *e* is added to the Program Counter (PC) and the next instruction is fetched from the location designated by the new contents of the PC. This jump is measured from the address of the instruction op code and contains a range of –126 to +129 bytes. The assembler automatically adjusts for the twice incremented PC.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 3, 5) | 3.00 |

## Condition Bits Affected

None.

## Example

To jump forward five locations from address 480, the following assembly language statement is used:

```asm
JR $+5
```

The resulting object code and final Program Counter value is shown in the following table:

| Location | Instruction |
| :-: | :-: |
| 480 | 18 |
| 481 | 03 |
| 482 | – |
| 483 | – |
| 484 | – |
| 485 | ← PC after jump |
