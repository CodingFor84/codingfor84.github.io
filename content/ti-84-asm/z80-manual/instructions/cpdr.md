---
source: z80_cpu_user_manual.pdf
pdfPages: "156-157"
printedPages: "142-143"
section: "CPDR"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "156 full; 157 full"
possibleTypos:
  - "Operation omits repeat { ... } while (BC ≠ 0 and A ≠ (HL)) wrapper (unlike LDIR)"
  - "If BC is not 0 and A = (HL), the program counter is decremented by two (should be A ≠ (HL))"
  - "two refresh cycles execute after each data transfer (wording copied from LDDR; CPDR compares rather than transfers)"
  - "For BC = 0 and A = (HL): (should be 'or', not 'and' — terminates on either condition)"
  - "H is set if borrow form bit 4 (typo: 'form' instead of 'from')"
---

# CPDR

## Operation

A − (HL), HL ← HL − 1, BC ← BC − 1

## Op Code

`CPDR`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | `B9` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory location addressed by the HL register pair is compared with the contents of the Accumulator. During a compare operation, a condition bit is set. The HL and Byte Counter (BC) Register pairs are decremented. If decrementing allows the BC to go to 0 or if A = (HL), the instruction is terminated. If BC is not 0 and A = (HL), the program counter is decremented by two and the instruction is repeated. Interrupts are recognized and two refresh cycles execute after each data transfer. When the BC is set to 0, prior to instruction execution, the instruction loops through 64KB if no match is found.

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

Z is set if A = (HL); otherwise, it is reset.

H is set if borrow form bit 4; otherwise, it is reset.

P/V is set if BC − 1 ≠ 0; otherwise, it is reset.

N is set.

C is not affected.

## Example

The HL register pair contains `1118h`, the Accumulator contains `F3h`, the Byte Counter contains `0007h`, and memory locations contain the following data.

| - | - | - |
| (1118h) | contains | `52h` |
| (1117h) | contains | `00h` |
| (1116h) | contains | `F3h` |

Upon the execution of a `CPDR` instruction, register pair HL contains `1115h`, the Byte Counter contains `0004h`, the P/V flag in the F Register is set, and the Z flag in the F Register is set.
