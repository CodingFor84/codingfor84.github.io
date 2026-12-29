---
source: z80_cpu_user_manual.pdf
pdfPages: "316-317"
printedPages: "302-303"
section: "IND"
group: "Input and Output Group"
pageCoverage: "316 full; 317 full"
---

# IND

## Operation

(HL) ← (C), B ← B – 1, HL ← HL – 1

## Op Code

`IND`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | `AA` |

## Operands

None.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Register C are placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. Register B can be used as a byte counter, and its contents are placed on the top half (A8 through A15) of the address bus at this time. Then one byte from the selected port is placed on the data bus and written to the CPU. The contents of the HL register pair are placed on the address bus and the input byte is written to the corresponding location of memory. Finally, the byte counter and register pair HL are decremented.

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

Register C contains `07h`, Register B contains `10h`, the HL register pair contains `1000h`, and byte `7Bh` is available at the peripheral device mapped to I/O port address `07h`. Upon the execution of an `IND` instruction, memory location `1000h` contains `7Bh`, the HL register pair contains `0FFFh`, and Register B contains `0Fh`.
