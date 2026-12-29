---
source: z80_cpu_user_manual.pdf
pdfPages: "291"
printedPages: "277"
section: "JP (IY)"
group: "Jump Group"
pageCoverage: "291 full"
---

# JP (IY)

## Operation

PC ← IY

## Op Code

`JP`

## Operand

*(IY)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | `FD` |
| 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | `E9` |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The Program Counter (PC) is loaded with the contents of the IY register pair. The next instruction is fetched from the location designated by the new contents of the PC.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (4, 4) | 2.00 |

## Condition Bits Affected

None.

## Example

If the Program Counter contains `1000h` and the IY register pair contains `4800h`, then upon the execution of a JP *(IY)* instruction, the Program Counter contains `4800h`.
