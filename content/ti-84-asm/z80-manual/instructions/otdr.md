---
source: z80_cpu_user_manual.pdf
pdfPages: "329-330"
printedPages: "315-316"
section: "OTDR"
group: "Input and Output Group"
pageCoverage: "329 full; 330 full"
possibleTypos:
  - "and memory locations contain the following data. (period instead of colon in Example)"
  - "the HL register pair contain 0FFDh (subject-verb mismatch; should be contains)"
---

# OTDR

## Operation

(C) ← (HL), B ← B – 1, HL ← HL – 1

## Op Code

`OTDR`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | `BB` |

## Operands

None.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of the HL register pair are placed on the address bus to select a location in memory. The byte contained in this memory location is temporarily stored in the CPU. Then, after the byte counter (B) is decremented, the contents of Register C are placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. Register B can be used as a byte counter, and its decremented value is placed on the top half (A8 through A15) of the address bus at this time. Next, the byte to be output is placed on the data bus and written to the selected peripheral device. Then, register pair HL is decremented and if the decremented B Register is not 0, the Program Counter (PC) is decremented by two and the instruction is repeated. If B has gone to 0, the instruction is terminated. Interrupts are recognized and two refresh cycles are executed after each data transfer.

::: info Note:
When B is set to 0 prior to instruction execution, the instruction outputs 256 bytes of data.
:::

If B ≠ 0:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 21 (4, 5, 3, 4, 5) | 5.25 |

If B = 0:

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 16 (4, 5, 3, 4) | 4.00 |

## Condition Bits Affected

S is unknown.

Z is set.

H is unknown.

P/V is unknown.

N is set.

C is not affected.

## Example

Register C contains `07h`, Register B contains `03h`, the HL register pair contains `1000h`, and memory locations contain the following data.

```text
0FFEh   51h
0FFFh   A9h
1000h   03h
```

Upon the execution of an `OTDR` instruction, the HL register pair contain `0FFDh`, Register B contains a 0, and a group of bytes is written to the peripheral device mapped to I/O port address `07h` in the following sequence:

```text
03h
A9h
51h
```
