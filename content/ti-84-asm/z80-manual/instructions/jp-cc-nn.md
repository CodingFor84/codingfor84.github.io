---
source: z80_cpu_user_manual.pdf
pdfPages: "277-278"
printedPages: "263-264"
section: "JP cc, nn"
group: "Jump Group"
pageCoverage: "277 full; 278 full"
possibleTypos:
  - "the CPD fetches byte 03h (in Example; should be CPU)"
---

# JP cc, nn

## Operation

IF cc true, PC ← nn

## Op Code

`JP`

## Operands

*cc*, *nn*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | *cc* ||| 0 | 1 | 0 |
| *n* ||||||||
| *n* ||||||||

The first *n* operand in this assembled object code is the low-order byte of a 2-byte memory address.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

If condition *cc* is true, the instruction loads operand *nn* to register pair Program Counter (PC), and the program continues with the instruction beginning at address *nn*. If condition *cc* is false, the Program Counter is incremented as usual, and the program continues with the next sequential instruction. Condition *cc* is programmed as one of eight statuses that correspond to condition bits in the Flag Register (Register F). These eight statuses are defined in the following table, which specifies the corresponding *cc* bit fields in the assembled object code.

| cc | Condition | Relevant Flag |
| :-: | :-: | :-: |
| `000` | Non-Zero (NZ) | Z |
| `001` | Zero (Z) | Z |
| `010` | No Carry (NC) | C |
| `011` | Carry (C) | C |
| `100` | Parity Odd (PO) | P/V |
| `101` | Parity Even (PE) | P/V |
| `110` | Sign Positive (P) | S |
| `111` | Sign Negative (M) | S |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 10 (4, 3, 3) | 2.50 |

## Condition Bits Affected

None.

## Example

If the Carry flag (i.e., the C flag in F Register) is set and address `1520h` contains `03h`, then upon the execution of a JP *C*, `1520h` instruction, the Program Counter contains `1520h` and, on the next machine cycle, the CPD fetches byte `03h` from address `1520h`.
