---
source: z80_cpu_user_manual.pdf
pdfPages: "292-293"
printedPages: "278-279"
section: "DJNZ, e"
group: "Jump Group"
pageCoverage: "292 full; 293 full"
possibleTypos:
  - "if B ≠ 0: (lowercase if before first timing table)"
  - "13 (5,3, 5) (missing space after first comma in T States)"
  - "LD 8, 80 (OCR artifact for LD B, 80 in Example)"
  - "LID A, (HL) (OCR artifact for LD A, (HL) in Example)"
  - "CP ODH (OCR artifact letter O for digit 0 in 0DH in Example)"
---

# DJNZ, e

## Operation

B ← B – 1<br>
If B = 0, continue<br>
If B ≠ 0, PC ← PC + e

## Op Code

`DJNZ`

## Operand

*e*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| *e*−2 ||||||||

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction is similar to the conditional jump instructions except that a register value is used to determine branching. Register B is decremented, and if a nonzero value remains, the value of displacement *e* is added to the Program Counter (PC). The next instruction is fetched from the location designated by the new contents of the PC. The jump is measured from the address of the instruction op code and contains a range of –126 to +129 bytes. The assembler automatically adjusts for the twice incremented PC.

If the result of decrementing leaves B with a zero value, the next instruction executed is taken from the location following this instruction.

if B ≠ 0:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 13 (5,3, 5) | 3.25 |

If B = 0:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 2 | 8 (5, 3) | 2.00 |

## Condition Bits Affected

None.

## Example

A typical software routine is used to demonstrate the use of the DJNZ instruction. This routine moves a line from an input buffer (INBUF) to an output buffer (OUTBUF). It moves the bytes until it finds a CR, or until it has moved 80 bytes, whichever occurs first.

```asm
    LD    8, 80      ;Set up counter
    LD    HL, Inbuf  ;Set up pointers
    LD    DE, Outbuf

LOOP: LID A, (HL)    ;Get next byte from
                     ;input buffer
    LD    (DE), A    ;Store in output buffer
    CP    ODH        ;Is it a CR?
    JR    Z, DONE    ;Yes finished
    INC   HL         ;Increment pointers
    INC   DE
    DJNZ  LOOP       ;Loop back if 80
                     ;bytes have not
                     ;been moved
DONE:
```
