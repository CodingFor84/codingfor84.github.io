---
source: z80_cpu_user_manual.pdf
pdfPages: "107"
printedPages: "93"
section: "LD (nn), A"
group: "8-Bit Load Group"
pageCoverage: "107 full"
possibleTypos:
  - "LD (3141h), AD7h instruction results in memory location 3141h. (stray D7h after A and missing value loaded into 3141h in Example)"
---

# LD (nn), A

## Operation

(nn) ← A

## Op Code

`LD`

## Operands

*(nn)*, *A*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| *n* ||||||||
| *n* ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the Accumulator are loaded to the memory address specified by the operand *nn*. The first *n* operand after the op code is the low-order byte of *nn*.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 13 (4, 3, 3, 3) | 3.25 |

## Condition Bits Affected

None.

## Example

If the Accumulator contains byte `D7h`, then executing an LD (`3141h`), A`D7h` instruction results in memory location `3141h`.
