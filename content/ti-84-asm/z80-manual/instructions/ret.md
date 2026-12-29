---
source: z80_cpu_user_manual.pdf
pdfPages: "299"
printedPages: "285"
section: "RET"
group: "Call and Return Group"
pageCoverage: "299 full"
possibleTypos:
  - "pCL ← (sp), pCH ← (sp+1) (lowercase p in pCL/pCH and lowercase sp)"
  - "new contents of this instruction is fetched (omitted phrase between 'new contents' and 'this instruction' in Description)"
---

# RET

## Operation

pCL ← (sp), pCH ← (sp+1)

## Op Code

`RET`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 |

## Operands

None.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The byte at the memory location specified by the contents of the Stack Pointer (SP) Register pair is moved to the low-order eight bits of the Program Counter (PC). The SP is now incremented and the byte at the memory location specified by the new contents of this instruction is fetched from the memory location specified by the PC. This instruction is normally used to return to the main line program at the completion of a routine entered by a CALL instruction.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 10 (4, 3, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

The Program Counter contains `3535h`, the Stack Pointer contains `2000h`, memory location `2000h` contains `B5h`, and memory location `2001h` contains `18h`. Upon the execution of a `RET` instruction, the Stack Pointer contains `2002h` and the Program Counter contains `18B5h`, thereby pointing to the address of the next program op code to be fetched.
