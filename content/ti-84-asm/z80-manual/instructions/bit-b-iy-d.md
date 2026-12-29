---
source: z80_cpu_user_manual.pdf
pdfPages: "263-264"
printedPages: "249-250"
section: "BIT b, (IY+d)"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "263 full; 264 full"
possibleTypos:
  - "Operands prints b, (lY+d) with lowercase l instead of I"
  - "Description ends with period (specified as follows.) instead of colon"
  - "Condition Bits Affected prints H is reset. instead of N is reset."
  - "Example omits IY after Index Register"
  - "Example prints the Z flag and the F Register still contains a 0 (should be in the F Register contains a 0)"
---

# BIT b, (IY+d)

## Operation

Z ← ([IY+d]{.overline})b

## Op Code

`BIT`

## Operands

*b*, *(lY+d)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| *d* |||||||| |
| 0 | 1 | *b* ||| 1 | 1 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction tests bit b in the memory location specified by the contents of register pair IY combined with the two’s complement displacement *d* and sets the Z flag accordingly. In the assembled object code, operand *b* is specified as follows.

| Bit Tested | b |
| :-: | :-: |
| 0 | `000` |
| 1 | `001` |
| 2 | `010` |
| 3 | `011` |
| 4 | `100` |
| 5 | `101` |
| 6 | `110` |
| 7 | `111` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 20 (4, 4, 3, 5, 4) | 5.00 |

## Condition Bits Affected

S is unknown.

Z is set if specified bit is 0; otherwise, it is reset.

H is set.

P/V is unknown.

H is reset.

C is not affected.

## Example

If Index Register contains `2000h` and bit 6 in memory location `2004h` contains a 1, then upon the execution of a BIT 6, *(IY+4h)* instruction, the Z flag and the F Register still contains a 0, and bit 6 in memory location `2004h` still contains a 1. Bit 0 in memory location `2004h` is the least-significant bit.
