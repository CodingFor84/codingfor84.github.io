---
source: z80_cpu_user_manual.pdf
pdfPages: "121"
printedPages: "107"
section: "LD (nn), HL"
group: "16-Bit Load Group"
pageCoverage: "121 full"
possibleTypos:
  - "LD (B2291 – 1), HL (Example; should be LD (B229h), HL)"
---

# LD (nn), HL

## Operation

(nn+1) ← H, (nn) ← L

## Op Code

`LD`

## Operands

*(nn)*, *HL*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| *n* ||||||||
| *n* ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the low-order portion of register pair HL (Register L) are loaded to memory address *(nn)*, and the contents of the high-order portion of HL (Register H) are loaded to the next highest memory address *(nn+1)*. The first *n* operand after the op code is the low-order byte of *nn*.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 16 (4, 3, 3, 3, 3) | 4.00 |

## Condition Bits Affected

None.

## Example

If register pair HL contains `483Ah`, then upon the execution of an `LD (B2291 – 1), HL` instruction, address `B229h` contains `3Ah` and address `B22Ah` contains `48h`.
