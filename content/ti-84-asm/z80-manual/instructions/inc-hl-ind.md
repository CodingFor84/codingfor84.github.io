---
source: z80_cpu_user_manual.pdf
pdfPages: "181"
printedPages: "167"
section: "INC (HL)"
group: "8-Bit Arithmetic Group"
pageCoverage: "181 full"
---

# INC (HL)

## Operation

(HL) ← (HL) + 1

## Op Code

`INC`

## Operands

*(HL)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | `34` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The byte contained in the address specified by the contents of the HL register pair is incremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 11 (4, 4, 3) | 2.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if carry from bit 3; otherwise, it is reset.

P/V is set if *(HL)* was `7Fh` before operation; otherwise, it is reset.

N is reset.

C is not affected.

## Example

If the HL register pair contains `3434h` and address `3434h` contains `82h`, then upon the execution of an `INC (HL)` instruction, memory location `3434h` contains `83h`.
