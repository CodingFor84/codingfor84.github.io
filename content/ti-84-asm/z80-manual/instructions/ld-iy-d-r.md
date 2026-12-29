---
source: z80_cpu_user_manual.pdf
pdfPages: "97-98"
printedPages: "83-84"
section: "LD (IY+d), r"
group: "8-Bit Load Group"
pageCoverage: "97 full; 98 full"
possibleTypos:
  - "(lY+d) ← r (lowercase l instead of I in Operation and Operands)"
  - "resister r (typo for register r in Description)"
  - "memory location 2A15 (missing h suffix in Example)"
---

# LD (IY+d), r

## Operation

(lY+d) ← r

## Op Code

`LD`

## Operands

*(lY+d)*, *r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 1 | 1 | 1 | 0 | *r* ||| |
| *d* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of resister *r* are loaded to the memory address specified by the sum of the contents of Index Register IY and *d*, a two’s-complement displacement integer. The *r* symbol is specified according to the following table.

| Register | r |
| :-: | :-: |
| A | `111` |
| B | `000` |
| C | `001` |
| D | `010` |
| E | `011` |
| H | `100` |
| L | `101` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 19 (4, 4, 3, 5, 3) | 4.75 |

## Condition Bits Affected

None.

## Example

If the C register contains byte `48h`, and Index Register IY contains `2A11h`, then the instruction LD *(IY + 4h), C* performs the sum `2A11h` + `4h`, and loads `48h` to memory location `2A15`.
