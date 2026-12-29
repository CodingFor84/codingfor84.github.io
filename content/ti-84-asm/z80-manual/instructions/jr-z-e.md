---
source: z80_cpu_user_manual.pdf
pdfPages: "285-286"
printedPages: "271-272"
section: "JR Z, e"
group: "Jump Group"
pageCoverage: "285 full; 286 full"
possibleTypos:
  - "JR Z ,$ + 5 (space before comma and no space after comma in Example)"
---

# JR Z, e

## Operation

If Z = 0, continue<br>
If Z = 1, PC ← PC + e

## Op Code

`JR`

## Operands

*Z*, *e*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| *e*−2 ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction provides for conditional branching to other segments of a program depending on the results of a test on the Zero Flag. If the flag = 1, the value of displacement *e* is added to the Program Counter (PC) and the next instruction is fetched from the location designated by the new contents of the PC. The jump is measured from the address of the instruction op code and contains a range of –126 to +129 bytes. The assembler automatically adjusts for the twice-incremented PC.

If the Zero Flag = 0, the next instruction executed is taken from the location following this instruction.

If this condition is met, the following data results:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 3, 5) | 3.00 |

If this condition is not met, the following data results:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

The Zero Flag is set and it is required to jump forward five locations from address 300. The following assembly language statement is used:

```asm
JR Z ,$ + 5
```

The resulting object code and final Program Counter value are:

| Location | Instruction |
| :-: | :-: |
| 300 | 28 |
| 301 | 03 |
| 302 | – |
| 303 | – |
| 304 | – |
| 305 | ← PC after jump |
