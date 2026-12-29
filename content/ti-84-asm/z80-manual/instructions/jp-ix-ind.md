---
source: z80_cpu_user_manual.pdf
pdfPages: "290"
printedPages: "276"
section: "JP (IX)"
group: "Jump Group"
pageCoverage: "290 full"
possibleTypos:
  - "pc ← IX (lowercase pc in Operation)"
---

# JP (IX)

## Operation

pc ← IX

## Op Code

`JP`

## Operand

*(IX)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | `DD` |
| 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | `E9` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The Program Counter (PC) is loaded with the contents of the IX register pair. The next instruction is fetched from the location designated by the new contents of the PC.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 2.00 |

## Condition Bits Affected

None.

## Example

If the Program Counter contains `1000h` and the IX register pair contains `4800h`, then upon the execution of a JP *(IX)* instruction, the Program Counter contains `4800h`.
