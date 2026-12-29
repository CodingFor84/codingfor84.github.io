---
source: z80_cpu_user_manual.pdf
pdfPages: "182"
printedPages: "168"
section: "INC (IX+d)"
group: "8-Bit Arithmetic Group"
pageCoverage: "182 full"
---

# INC (IX+d)

## Operation

(IX+d) ← (IX+d) + 1

## Op Code

`INC`

## Operands

*(IX+d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | `34` |
| *d* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Index Register IX (register pair IX) are added to the two’s-complement displacement integer, *d*, to point to an address in memory. The contents of this address are then incremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 6 | 23 (4, 4, 3, 5, 4, 3) | 5.75 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if result is 0; otherwise, it is reset.

H is set if carry from bit 3; otherwise, it is reset.

P/V is set if *(IX+d)* was `7Fh` before operation; otherwise, it is reset.

N is reset.

C is not affected.

## Example

If Index Register pair IX contains `2020h` and memory location `2030h` contains byte `34h`, then upon the execution of an `INC (IX+10h)` instruction, memory location `2030h` contains `35h`.
