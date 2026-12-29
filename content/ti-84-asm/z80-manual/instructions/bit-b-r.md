---
source: z80_cpu_user_manual.pdf
pdfPages: "257-258"
printedPages: "243-244"
section: "BIT b, r"
group: "Bit Set, Reset, and Test Group"
pageCoverage: "257 full; 258 full"
possibleTypos:
  - "4 MHz E.T. printed as 4.50 (8 T states at 4 MHz is 2.00)"
---

# BIT b, r

## Operation

Z ← [rb]{.overline}

## Op Code

`BIT`

## Operands

*b*, *r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | `CB` |
| 0 | 1 | *b* ||| *r* ||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction tests bit b in register *r* and sets the Z flag accordingly. In the assembled object code, operands *b* and *r* are specified as follows:

| Bit Tested | b | Register | r |
| :-: | :-: | :-: | :-: |
| 0 | `000` | B | `000` |
| 1 | `001` | C | `001` |
| 2 | `010` | D | `010` |
| 3 | `011` | E | `011` |
| 4 | `100` | H | `100` |
| 5 | `101` | L | `101` |
| 6 | `110` | A | `111` |
| 7 | `111` | | |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 4.50 |

## Condition Bits Affected

S is unknown.

Z is set if specified bit is 0; otherwise, it is reset.

H is set.

P/V is unknown.

N is reset.

C is not affected.

## Example

If bit 2 in Register B contains 0, then upon the execution of a BIT 2, *B* instruction, the Z flag in the F Register contains 1, and bit 2 in Register B remains at 0. Bit 0 in Register B is the least-significant bit.
