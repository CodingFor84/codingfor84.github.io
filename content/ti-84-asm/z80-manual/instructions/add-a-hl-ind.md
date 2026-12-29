---
source: z80_cpu_user_manual.pdf
pdfPages: "162"
printedPages: "148"
section: "ADD A, (HL)"
group: "8-Bit Arithmetic Group"
pageCoverage: "162 full"
---

# ADD A, (HL)

## Operation

A ← A + (HL)

## Op Code

`ADD`

## Operands

*A*, *(HL)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | `86` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The byte at the memory address specified by the contents of the HL register pair is added to the contents of the Accumulator, and the result is stored in the Accumulator.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if carry from bit 3; otherwise, it is reset.

P/V is set if overflow; otherwise, it is reset.

N is reset.

C is set if carry from bit 7; otherwise, it is reset.

## Example

If the Accumulator contains `A0h`, register pair HL contains `2323h`, and memory location `2323h` contains byte `08h`, then upon the execution of an `ADD A, (HL)` instruction, the Accumulator contains `A8h`.
