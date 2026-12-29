---
source: z80_cpu_user_manual.pdf
pdfPages: "314-315"
printedPages: "300-301"
section: "INIR"
group: "Input and Output Group"
pageCoverage: "314 full; 315 full"
possibleTypos:
  - "HL ← HL +1 (missing space after + in Operation)"
  - "If B = 0 timing table prints stray spacing between 4 and MHz E.T."
  - "I/O port of address 07h. (extra word of; period instead of colon in Example)"
---

# INIR

## Operation

(HL) ← (C), B ← B – 1, HL ← HL +1

## Op Code

`INIR`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | `B2` |

## Operands

None.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Register C are placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. Register B is used as a byte counter, and its contents are placed on the top half (A8 through A15) of the address bus at this time. Then one byte from the selected port is placed on the data bus and written to the CPU. The contents of the HL register pair are placed on the address bus and the input byte is written to the corresponding location of memory. Then register pair HL is incremented, the byte counter is decremented. If decrementing causes B to go to 0, the instruction is terminated. If B is not 0, the Program Counter is decremented by two and the instruction repeated. Interrupts are recognized and two refresh cycles execute after each data transfer.

::: info Note:
If B is set to 0 prior to instruction execution, 256 bytes of data are input.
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

Register C contains `07h`, Register B contains `03h`, the HL register pair contains `1000h`, and the following sequence of bytes is available at the peripheral device mapped to I/O port of address `07h`.

```text
51h
A9h
03h
```

Upon the execution of an `INIR` instruction, the HL register pair contains `1003h`, Register B contains a 0, and the memory locations contain the following data:

```text
1000h   51h
1001h   A9h
1002h   03h
```
