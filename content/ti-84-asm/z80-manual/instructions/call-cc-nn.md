---
source: z80_cpu_user_manual.pdf
pdfPages: "297-298"
printedPages: "283-284"
section: "CALL cc, nn"
group: "Call and Return Group"
pageCoverage: "297 full; 298 full"
possibleTypos:
  - "IF cc true: (sp – 1) ← PCH / (sp – 2) ← PCL, pc ← nn (inconsistent casing: IF, sp, pc)"
  - "011 Carry (C) Relevant Flag printed as Z (should be C)"
  - "1448h (Example table prints 1448h instead of 1A48h)"
---

# CALL cc, nn

## Operation

IF cc true: (sp – 1) ← PCH<br>
(sp – 2) ← PCL, pc ← nn

## Op Code

`CALL`

## Operands

*cc*, *nn*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | *cc* ||| 1 | 0 | 0 |
| *n* ||||||||
| *n* ||||||||

The first of the two *n* operands in the assembled object code above is the least-significant byte of the 2-byte memory address.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

If condition *cc* is true, this instruction pushes the current contents of the Program Counter (PC) onto the top of the external memory stack, then loads the operands *nn* to PC to point to the address in memory at which the first op code of a subroutine is to be fetched. At the end of the subroutine, a RETurn instruction can be used to return to the original program flow by popping the top of the stack back to PC. If condition *cc* is false, the Program Counter is incremented as usual, and the program continues with the next sequential instruction. The stack push is accomplished by first decrementing the current contents of the Stack Pointer (SP), loading the high-order byte of the PC contents to the memory address now pointed to by SP; then decrementing SP again, and loading the low-order byte of the PC contents to the top of the stack.

Because this process is a 3-byte instruction, the Program Counter was incremented by three before the push is executed.

Condition *cc* is programmed as one of eight statuses that corresponds to condition bits in the Flag Register (Register F). These eight statuses are defined in the following table, which also specifies the corresponding *cc* bit fields in the assembled object code.

| cc | Condition | Relevant Flag |
| :-: | :-: | :-: |
| `000` | Non-Zero (NZ) | Z |
| `001` | Zero (Z) | Z |
| `010` | Non Carry (NC) | C |
| `011` | Carry (C) | Z |
| `100` | Parity Odd (PO) | P/V |
| `101` | Parity Even (PE) | P/V |
| `110` | Sign Positive (P) | S |
| `111` | Sign Negative (M) | S |

If *cc* is true:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 17 (4, 3, 4, 3, 3) | 4.25 |

If *cc* is false:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 10 (4, 3, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

The C Flag in the F Register is reset, the Program Counter contains `1A47h`, the Stack Pointer contains `3002h`, and memory locations contain the following data.

| Location | Contents |
| :-: | :-: |
| `1A47h` | `D4h` |
| `1448h` | `35h` |
| `1A49h` | `21h` |

If an instruction fetch sequence begins, the 3-byte instruction `D43521h` is fetched to the CPU for execution. The mnemonic equivalent of this instruction is `CALL NC, 2135h`. Upon the execution of this instruction, memory address `3001h` contains `1Ah`, address `3000h` contains `4Ah`, the Stack Pointer contains `3000h`, and the Program Counter contains `2135h`, thereby pointing to the address of the first op code of the next subroutine to be executed.
