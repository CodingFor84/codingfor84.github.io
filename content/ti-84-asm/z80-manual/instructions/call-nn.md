---
source: z80_cpu_user_manual.pdf
pdfPages: "295-296"
printedPages: "281-282"
section: "CALL nn"
group: "Call and Return Group"
pageCoverage: "295 full; 296 full"
possibleTypos:
  - "IA48h (Example table uses letter I instead of digit 1 for 1A48h)"
---

# CALL nn

## Operation

(SP – 1) ← PCH, (SP – 2) ← PCL, PC ← nn

## Op Code

`CALL`

## Operand

*nn*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| *n* ||||||||
| *n* ||||||||

The first of the two *n* operands in the assembled object code above is the least-significant byte of a 2-byte memory address.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The current contents of the Program Counter (PC) are pushed onto the top of the external memory stack. The operands *nn* are then loaded to the PC to point to the address in memory at which the first op code of a subroutine is to be fetched. At the end of the subroutine, a RETurn instruction can be used to return to the original program flow by popping the top of the stack back to the PC. The push is accomplished by first decrementing the current contents of the Stack Pointer (register pair SP), loading the high-order byte of the PC contents to the memory address now pointed to by the SP; then decrementing SP again, and loading the low-order byte of the PC contents to the top of stack.

Because this process is a 3-byte instruction, the Program Counter was incremented by three before the push is executed.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 17 (4, 3, 4, 3, 3) | 4.25 |

## Condition Bits Affected

None.

## Example

The Program Counter contains `1A47h`, the Stack Pointer contains `3002h`, and memory locations contain the following data.

| Location | Contents |
| :-: | :-: |
| `1A47h` | `CDh` |
| `IA48h` | `35h` |
| `1A49h` | `21h` |

If an instruction fetch sequence begins, the 3-byte instruction `CD 3521h` is fetched to the CPU for execution. The mnemonic equivalent of this instruction is `CALL 2135h`. Upon the execution of this instruction, memory address `3001h` contains `1Ah`, address `3000h` contains `4Ah`, the Stack Pointer contains `3000h`, and the Program Counter contains `2135h`, thereby pointing to the address of the first op code of the next subroutine to be executed.
