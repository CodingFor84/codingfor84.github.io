---
source: z80_cpu_user_manual.pdf
pdfPages: "150-151"
printedPages: "136-137"
section: "LDDR"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "150 full; 151 full"
possibleTypos:
  - "Operation omits repeat { ... } while (BC ≠ 0) wrapper (unlike LDIR)"
  - "When the BC is set to 0, prior to instruction execution (stray comma after 0 in Description)"
  - "Condition Bits Affected omits 'C is not affected.'"
  - "DC contains 0000h (typo for BC in Example)"
---

# LDDR

## Operation

(DE) ← (HL), DE ← DE − 1, HL ← HL − 1, BC ← BC − 1

## Op Code

`LDDR`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | `B8` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This 2-byte instruction transfers a byte of data from the memory location addressed by the contents of the HL register pair to the memory location addressed by the contents of the DE register pair. Then both of these registers, and the BC (Byte Counter), are decremented. If decrementing causes BC to go to 0, the instruction is terminated. If BC is not 0, the program counter is decremented by two and the instruction is repeated. Interrupts are recognized and two refresh cycles execute after each data transfer.

When the BC is set to 0, prior to instruction execution, the instruction loops through 64KB.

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

P/V is reset.

N is reset.

## Example

The HL register pair contains `1114h`, the DE register pair contains `2225h`, the BC register pair contains `0003h`, and memory locations contain the following data.

| - | - | - | - | - | - |
| (1114h) | contains | `A5h` | (2225h) | contains | `C5h` |
| (1113h) | contains | `36h` | (2224h) | contains | `59h` |
| (1112h) | contains | `88h` | (2223h) | contains | `66h` |

Upon the execution of an `LDDR` instruction, the contents of the register pairs and memory locations now contain:

| - | - | - | - | - | - |
| HL | contains | `1111h` | | | |
| DE | contains | `2222h` | | | |
| DC | contains | `0000h` | | | |
| (1114h) | contains | `A5h` | (2225h) | contains | `A5h` |
| (1113h) | contains | `36h` | (2224h) | contains | `36h` |
| (1112h) | contains | `88h` | (2223h) | contains | `88h` |
