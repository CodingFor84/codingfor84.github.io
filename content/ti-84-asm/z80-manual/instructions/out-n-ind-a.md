---
source: z80_cpu_user_manual.pdf
pdfPages: "320"
printedPages: "306"
section: "OUT (n), A"
group: "Input and Output Group"
pageCoverage: "320 full"
possibleTypos:
  - "OUT (01h) (missing , A operand in Example)"
---

# OUT (n), A

## Operation

(n) ← A

## Op Code

`OUT`

## Operands

*(n)*, *A*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | `D3` |
| *n* |||||||| |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The operand *n* is placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. The contents of the Accumulator (Register A) also appear on the top half (A8 through A15) of the address bus at this time. Then the byte contained in the Accumulator is placed on the data bus and written to the selected peripheral device.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 11 (4, 3, 4) | 2.75 |

## Condition Bits Affected

None.

## Example

If the Accumulator contains `23h`, then upon the execution of an `OUT (01h)` instruction, byte `23h` is written to the peripheral device mapped to I/O port address `01h`.
