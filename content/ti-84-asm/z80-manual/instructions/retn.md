---
source: z80_cpu_user_manual.pdf
pdfPages: "304-305"
printedPages: "290-291"
section: "RETN"
group: "Call and Return Group"
pageCoverage: "304 full; 305 full"
possibleTypos:
  - "nonmaskable interrupts service routine (extra 's' on 'interrupts')"
  - "fetch to address 1A45h, order-byte first, and 0066h is loaded onto the Program Counter. (garbled duplicate fragment at bottom of PDF 304)"
  - "That address begins an interrupt service routine... to address 1A45h. (entire paragraph on PDF 305 duplicates earlier Example text from PDF 304)"
---

# RETN

## Operation

Return from nonmaskable interrupt

## Op Code

`RETN`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | `45` |

## Operands

None.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction is used at the end of a nonmaskable interrupts service routine to restore the contents of the Program Counter (analogous to the RET instruction). The state of IFF2 is copied back to IFF1 so that maskable interrupts are enabled immediately following the RETN if they were enabled before the nonmaskable interrupt.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 14 (4, 4, 3, 3) | 3.50 |

## Condition Bits Affected

None.

## Example

If the Stack Pointer contains `1000h` and the Program Counter contains `1A45h` when a Nonmaskable Interrupt (NMI) signal is received, the CPU ignores the next instruction and instead restarts, returning to memory address `0066h`. The current Program Counter contains `1A45h`, which is pushed onto the external stack address of `0FFFh` and `0FFEh`, high-order byte first, and `0066h` is loaded onto the Program Counter. That address begins an interrupt service routine that ends with a RETN instruction.

Upon the execution of a RETN instruction, the contents of the former Program Counter are popped off the external memory stack, low-order first, resulting in the Stack Pointer again containing `1000h`. The program flow continues where it left off with an op code fetch to address `1A45h`, order-byte first, and `0066h` is loaded onto the Program Counter.

That address begins an interrupt service routine that ends with a RETN instruction. Upon the execution of a RETN instruction, the contents of the former Program Counter are popped off the external memory stack, low-order first, resulting in stack pointer contents of `1000h`. The program flow continues where it left off with an op code fetch to address `1A45h`.
