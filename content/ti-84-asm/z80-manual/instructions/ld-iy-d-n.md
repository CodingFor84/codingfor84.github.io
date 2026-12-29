---
source: z80_cpu_user_manual.pdf
pdfPages: "101"
printedPages: "87"
section: "LD (IY+d), n"
group: "8-Bit Load Group"
pageCoverage: "101 full"
possibleTypos:
  - "(lY+d) ← n (lowercase l instead of I in Operation and Operands)"
  - "contents of Index Register summed with (missing IY after Index Register in Description)"
  - "4 MHz E.T. printed as 2.50 (19 T states at 4 MHz is 4.75)"
---

# LD (IY+d), n

## Operation

(lY+d) ← n

## Op Code

`LD`

## Operands

*(lY+d)*, *n*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 0 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | `36` |
| *d* |||||||| |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The *n* integer is loaded to the memory location specified by the contents of Index Register summed with the two’s-complement displacement integer, *d*.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 19 (4, 4, 3, 5, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

If Index Register IY contains the number `A940h`, the instruction LD (IY+10h), `97h` results in byte `97h` in memory location `A950h`.
