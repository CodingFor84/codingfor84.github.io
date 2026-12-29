---
source: z80_cpu_user_manual.pdf
pdfPages: "146-147"
printedPages: "132-133"
section: "LDIR"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "146 full; 147 full"
possibleTypos:
  - "Operand (singular heading instead of Operands)"
  - "P/V is set if BC − 1 ≠ 0; otherwise, it is reset. (copied from LDI; LDIR repeats until BC = 0, so P/V is always reset on completion)"
  - "The HL register pair contains 11111h (five 1s instead of 1111h in Example)"
---

# LDIR

## Operation

repeat {(DE) ← (HL), DE ← DE + 1, HL ← HL + 1, BC ← BC − 1} while (BC ≠ 0)

## Op Code

`LDIR`

## Operand

None

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | `B0` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This 2-byte instruction transfers a byte of data from the memory location addressed by the contents of the HL register pair to the memory location addressed by the contents of the DE register pair. Both these register pairs are incremented and the Byte Counter (BC) Register pair is decremented. If decrementing allows the BC to go to 0, the instruction is terminated. If BC is not 0, the program counter is decremented by two and the instruction is repeated. Interrupts are recognized and two refresh cycles are executed after each data transfer. When the BC is set to 0 prior to instruction execution, the instruction loops through 64KB.

For BC ≠ 0:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 21 (4, 4, 3, 5, 5) | 5.25 |


For BC = 0:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 16 (4, 4, 3, 5) | 4.00 |

## Condition Bits Affected

S is not affected.

Z is not affected.

H is reset.

P/V is set if BC − 1 ≠ 0; otherwise, it is reset.

N is reset.

C is not affected.

## Example

The HL register pair contains `11111h`, the DE register pair contains `2222h`, the BC register pair contains `0003h`, and memory locations contain the following data.

| - | - | - | - | - | - |
| (1111h) | contains | `88h` | (2222h) | contains | `66h` |
| (1112h) | contains | `36h` | (2223h) | contains | `59h` |
| (1113h) | contains | `A5h` | (2224h) | contains | `C5h` |

Upon the execution of an `LDIR` instruction, the contents of register pairs and memory locations now contain:

| - | - | - | - | - | - |
| HL | contains | `1114h` | | | |
| DE | contains | `2225h` | | | |
| BC | contains | `0000h` | | | |
| (1111h) | contains | `88h` | (2222h) | contains | `88h` |
| (1112h) | contains | `36h` | (2223h) | contains | `36h` |
| (1113h) | contains | `A5h` | (2224h) | contains | `A5h` |
