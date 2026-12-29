---
source: z80_cpu_user_manual.pdf
pdfPages: "155"
printedPages: "141"
section: "CPD"
group: "Exchange, Block Transfer, and Search Group"
pageCoverage: "155 full"
possibleTypos:
  - "The contents of the memory location addressed by the HL register pair is compared (subject-verb mismatch: contents ... is)"
  - "the flag in the F Register is set (missing 'Z' before 'flag' in Example)"
---

# CPD

## Operation

A − (HL), HL ← HL − 1, BC ← BC − 1

## Op Code

`CPD`

## Operands

None.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | `A9` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the memory location addressed by the HL register pair is compared with the contents of the Accumulator. During a compare operation, a condition bit is set. The HL and Byte Counter (register pair BC) are decremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 16 (4, 4, 3, 5) | 4.00 |

## Condition Bits Affected

S is set if result is negative; otherwise, it is reset.

Z is set if A equals (HL); otherwise, it is reset.

H is set if borrow from bit 4; otherwise, it is reset.

P/V is set if BC − 1≠ 0; otherwise, it is reset.

N is set.

C is not affected.

## Example

If the HL register pair contains `1111h`, memory location `1111h` contains `3Bh`, the Accumulator contains `3Bh`, and the Byte Counter contains `0001h`. Upon the execution of a `CPD` instruction, the Byte Counter contains `0000h`, the HL register pair contains `1110h`, the flag in the F Register is set, and the P/V flag in the F Register is reset. There is no effect on the contents of the Accumulator or address `1111h`.
