---
source: z80_cpu_user_manual.pdf
pdfPages: "88"
printedPages: "74"
section: "LD r, (HL)"
group: "8-Bit Load Group"
pageCoverage: "88 full"
---

# LD r, (HL)

## Operation

r ← (HL)

## Op Code

`LD`

## Operands

*r*, *(HL)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | *r* ||| 1 | 1 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The 8-bit contents of memory location (HL) are loaded to register *r*, in which *r* identifies registers A, B, C, D, E, H, or L, assembled as follows in the object code:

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
| 2 | 7 (4, 3) | 1.75 |

## Condition Bits Affected

None.

## Example

If register pair HL contains the number `75A1h`, and memory address `75A1h` contains byte `58h`, the execution of LD C, *(HL)* results in `58h` in Register C.
