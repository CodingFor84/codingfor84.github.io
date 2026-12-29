---
source: z80_cpu_user_manual.pdf
pdfPages: "259-260"
printedPages: "245-246"
section: "BIT b, (HL)"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "259 full; 260 full"
possibleTypos:
  - "Operation prints Z ← (HL)b without an overbar on (HL)b"
  - "Bit Tested row for 111 prints 1 instead of 7"
  - "T States prints 12 (4, 4, 4) 4 (stray 4 after closing parenthesis)"
  - "Condition Bits Affected prints H is reset. instead of N is reset."
  - "Example prints memory location 444h instead of 4444h"
---

# BIT b, (HL)

## Operation

Z ← (HL)b

## Op Code

`BIT`

## Operands

*b*, *(HL)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 1 | *b* ||| 1 | 1 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction tests bit b in the memory location specified by the contents of the HL register pair and sets the Z flag accordingly. In the assembled object code, operand *b* is specified as follows:

| Bit Tested | b |
| :-: | :-: |
| 0 | `000` |
| 1 | `001` |
| 2 | `010` |
| 3 | `011` |
| 4 | `100` |
| 5 | `101` |
| 6 | `110` |
| 1 | `111` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 4, 4) 4 | 3.00 |

## Condition Bits Affected

S is unknown.

Z is set if specified bit is 0; otherwise, it is reset.

H is set.

P/V is unknown.

H is reset.

C is not affected.

## Example

If the HL register pair contains `4444h`, and bit 4 in the memory location `444h` contains 1, then upon the execution of a BIT 4, *(HL)* instruction, the Z flag in the F Register contains 0, and bit 4 in memory location `4444h` remains at 1. Bit 0 in memory location `4444h` is the least-significant bit.
