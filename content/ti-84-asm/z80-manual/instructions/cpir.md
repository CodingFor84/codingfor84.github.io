---
source: z80_cpu_user_manual.pdf
pdfPages: "153-154"
printedPages: "139-140"
section: "CPIR"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "153 full; 154 full"
possibleTypos:
  - "Operation omits repeat { ... } while (BC ≠ 0 and A ≠ (HL)) wrapper (unlike LDIR)"
  - "For BC = 0 and A = (HL): (should be 'or', not 'and' — terminates on either condition)"
---

# CPIR

## Operation

A − (HL), HL ← HL+1, BC ← BC − 1

## Op Code

`CPIR`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | `B1` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory location addressed by the HL register pair is compared with the contents of the Accumulator. During a compare operation, a condition bit is set. HL is incremented and the Byte Counter (register pair BC) is decremented. If decrementing causes BC to go to 0 or if A = (HL), the instruction is terminated. If BC is not 0 and A ≠ (HL), the program counter is decremented by two and the instruction is repeated. Interrupts are recognized and two refresh cycles are executed after each data transfer.

If BC is set to 0 before instruction execution, the instruction loops through 64KB if no match is found.

For BC ≠ 0 and A ≠ (HL):

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 21 (4, 4, 3, 5, 5) | 5.25 |


For BC = 0 and A = (HL):

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 16 (4, 4, 3, 5) | 4.00 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if A equals (HL); otherwise, it is reset.

H is set if borrow from bit 4; otherwise, it is reset.

P/V is set if BC − 1 does not equal 0; otherwise, it is reset.

N is set.

C is not affected.

## Example

If the HL register pair contains `1111h`, the Accumulator contains `F3h`, the Byte Counter contains `0007h`, and memory locations contain the following data.

| - | - | - |
| (1111h) | contains | `52h` |
| (1112h) | contains | `00h` |
| (1113h) | contains | `F3h` |

Upon the execution of a `CPIR` instruction, register pair HL contains `1114h`, the Byte Counter contains `0004h`, the P/V flag in the F Register is set, and the Z flag in the F Register is set.
