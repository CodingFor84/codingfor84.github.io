---
source: z80_cpu_user_manual.pdf
pdfPages: "148-149"
printedPages: "134-135"
section: "LDD"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "148 full; 149 full"
possibleTypos:
  - "HL ← HL− 1, BC ← BC− 1 (missing space before minus sign in Operation)"
  - "both of these register pairs including the Byte Counter (BC) Register pair (awkward phrasing; refers to HL, DE, and BC)"
  - "then instruction LDD results (missing 'the' before 'instruction' in Example)"
---

# LDD

## Operation

(DE) ← (HL), DE ← DE − 1, HL ← HL− 1, BC ← BC− 1

## Op Code

`LDD`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | `A8` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This 2-byte instruction transfers a byte of data from the memory location addressed by the contents of the HL register pair to the memory location addressed by the contents of the DE register pair. Then both of these register pairs including the Byte Counter (BC) Register pair are decremented.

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

If the HL register pair contains `1111h`, memory location `1111h` contains byte `88h`, the DE register pair contains `2222h`, memory location `2222h` contains byte `66h`, and the BC register pair contains `7h`, then instruction `LDD` results in the following contents in register pairs and memory addresses:

| - | - | - |
| HL | contains | `1110h` |
| (1111h) | contains | `88h` |
| DE | contains | `2221h` |
| (2222h) | contains | `88h` |
| BC | contains | `6h` |
