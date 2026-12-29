---
source: z80_cpu_user_manual.pdf
pdfPages: "300-301"
printedPages: "286-287"
section: "RET cc"
group: "Call and Return Group"
pageCoverage: "300 full; 301 full"
possibleTypos:
  - "PCL ← (sp), pCH ← (sp+1) (lowercase sp and pCH in Operation)"
  - "one of eight status / These eight status (missing 'es' in 'statuses')"
---

# RET cc

## Operation

If cc true: PCL ← (sp), pCH ← (sp+1)

## Op Code

`RET`

## Operand

*cc*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | *cc* ||| 0 | 0 | 0 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

If condition *cc* is true, the byte at the memory location specified by the contents of the Stack Pointer (SP) Register pair is moved to the low-order eight bits of the Program Counter (PC). The SP is incremented and the byte at the memory location specified by the new contents of the SP are moved to the high-order eight bits of the PC. The SP is incremented again. The next op code following this instruction is fetched from the memory location specified by the PC. This instruction is normally used to return to the main line program at the completion of a routine entered by a CALL instruction. If condition *cc* is false, the PC is simply incremented as usual, and the program continues with the next sequential instruction. Condition *cc* is programmed as one of eight status that correspond to condition bits in the Flag Register (Register F). These eight status are defined in the following table, which also specifies the corresponding *cc* bit fields in the assembled object code.

| cc | Condition | Relevant Flag |
| :-: | :-: | :-: |
| `000` | Non-Zero (NZ) | Z |
| `001` | Zero (Z) | Z |
| `010` | Non Carry (NC) | C |
| `011` | Carry (C) | C |
| `100` | Parity Odd (PO) | P/V |
| `101` | Parity Even (PE) | P/V |
| `110` | Sign Positive (P) | S |
| `111` | Sign Negative (M) | S |

If *cc* is true, then the following data is returned:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 11 (5, 3, 3) | 2.75 |

If *cc* is false, then the following data is returned:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 1 | 5 | 1.25 |

## Condition Bits Affected

None.

## Example

The S flag in the F Register is set, the Program Counter contains `3535h`, the Stack Pointer contains `2000h`, memory location `2000h` contains `B5h`, and memory location `2001h` contains `18h`. Upon the execution of a `RET M` instruction, the Stack Pointer contains `2002h` and the Program Counter contains `18B5h`, thereby pointing to the address of the next program op code to be fetched.
