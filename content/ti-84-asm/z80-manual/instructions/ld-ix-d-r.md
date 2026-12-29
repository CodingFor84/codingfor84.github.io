---
source: z80_cpu_user_manual.pdf
pdfPages: "95-96"
printedPages: "81-82"
section: "LD (IX+d), r"
group: "8-Bit Load Group"
pageCoverage: "95 full; 96 full"
possibleTypos:
  - "instruction LID (IX + 6h), C (LID instead of LD in Example)"
---

# LD (IX+d), r

## Operation

(IX+d) ← r

## Op Code

`LD`

## Operands

*(IX+d)*, *r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 0 | 1 | 1 | 1 | 0 | *r* ||| |
| *d* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of register *r* are loaded to the memory address specified by the contents of Index Register IX summed with *d*, a two’s-complement displacement integer. The *r* symbol identifies registers A, B, C, D, E, H, or L, assembled as follows in the object code:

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

If the C register contains byte `1Ch`, and Index Register IX contains `3100h`, then the instruction LID *(IX + 6h), C* performs the sum `3100h` + `6h` and loads `1Ch` to memory location `3106h`.
