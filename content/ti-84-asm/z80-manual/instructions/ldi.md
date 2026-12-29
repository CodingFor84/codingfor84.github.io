---
source: z80_cpu_user_manual.pdf
pdfPages: "144-145"
printedPages: "130-131"
section: "LDI"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "144 full; 145 full"
possibleTypos:
  - "addressed, by the contents (stray comma after addressed in Description)"
  - "BC contains 6H (uppercase H instead of lowercase h in Example)"
---

# LDI

## Operation

(DE) ← (HL), DE ← DE + 1, HL ← HL + 1, BC ← BC − 1

## Op Code

`LDI`

## Operands

None

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | `A0` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

A byte of data is transferred from the memory location addressed, by the contents of the HL register pair to the memory location addressed by the contents of the DE register pair. Then both these register pairs are incremented and the Byte Counter (BC) Register pair is decremented.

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

If the HL register pair contains `1111h`, memory location `1111h` contains byte `88h`, the DE register pair contains `2222h`, the memory location `2222h` contains byte `66h`, and the BC register pair contains `7h`, then the instruction `LDI` results in the following contents in register pairs and memory addresses:

| - | - | - |
| HL | contains | `1112h` |
| (1111h) | contains | `88h` |
| DE | contains | `2223h` |
| (2222h) | contains | `88h` |
| BC | contains | `6H` |
