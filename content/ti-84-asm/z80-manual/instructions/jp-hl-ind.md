---
source: z80_cpu_user_manual.pdf
pdfPages: "289"
printedPages: "275"
section: "JP (HL)"
group: "Jump Group"
pageCoverage: "289 full"
---

# JP (HL)

## Operation

PC ← HL

## Op Code

`JP`

## Operand

*(HL)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The Program Counter (PC) is loaded with the contents of the HL register pair. The next instruction is fetched from the location designated by the new contents of the PC.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 4 | 1.00 |

## Condition Bits Affected

None.

## Example

If the Program Counter contains `1000h` and the HL register pair contains `4800h`, then upon the execution of a JP *(HL)* instruction, the Program Counter contains `4800h`.
