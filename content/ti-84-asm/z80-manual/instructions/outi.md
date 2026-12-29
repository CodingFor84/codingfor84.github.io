---
source: z80_cpu_user_manual.pdf
pdfPages: "323-324"
printedPages: "309-310"
section: "OUTI"
group: "Input and Output Group"
pageCoverage: "323 full; 324 full"
possibleTypos:
  - "the HL register pair contains 100014 (should be 1000h, missing comma)"
  - "memory address 1000h contains 5914 (should be 59h)"
---

# OUTI

## Operation

(C) ← (HL), B ← B – 1, HL ← HL + 1

## Op Code

`OUTI`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | `A3` |

## Operands

None.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the HL register pair are placed on the address bus to select a location in memory. The byte contained in this memory location is temporarily stored in the CPU. Then, after the byte counter (B) is decremented, the contents of Register C are placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. Register B can be used as a byte counter, and its decremented value is placed on the top half (A8 through A15) of the address bus. The byte to be output is placed on the data bus and written to a selected peripheral device. Finally, the register pair HL is incremented.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 16 (4, 5, 3, 4) | 4.00 |

## Condition Bits Affected

S is unknown.

Z is set if B – 1 = 0; otherwise, it is reset.

H is unknown.

P/V is unknown.

N is set.

C is not affected.

## Example

If Register C contains `07h`, Register B contains `10h`, the HL register pair contains `100014` and memory address `1000h` contains `5914`, then upon the execution of an `OUTI` instruction, Register B contains `0Fh`, the HL register pair contains `1001h`, and byte `59h` is written to the peripheral device mapped to I/O port address `07h`.
