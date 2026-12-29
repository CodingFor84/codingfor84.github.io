---
source: z80_cpu_user_manual.pdf
pdfPages: "85"
printedPages: "71"
section: "LD r, r'"
group: "8-Bit Load Group"
pageCoverage: "85 full"
possibleTypos:
  - "r, ← r′ (stray comma after r in Operation)"
  - "r, C (register table header; should be r, r′)"
  - "MHz E.T. (timing table header missing 4 before MHz)"
  - "H Register vs E register (inconsistent capitalization in Example)"
---

# LD r, r'

## Operation

r, ← r′

## Op Code

`LD`

## Operands

*r*, *r′*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 1 | *r* ||| *r′* |||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of any register *r'* are loaded to any other register *r*. *r*, *r'* identifies any of the registers A, B, C, D, E, H, or L, assembled as follows in the object code:

| Register | r, C |
| :-: | :-: |
| A | `111` |
| B | `000` |
| C | `001` |
| D | `010` |
| E | `011` |
| H | `100` |
| L | `101` |


| M Cycles | T States | MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.0 |

## Condition Bits Affected

None.

## Example

If the H Register contains the number `8Ah`, and the E register contains `10h`, the instruction `LD H, E` results in both registers containing `10h`.
