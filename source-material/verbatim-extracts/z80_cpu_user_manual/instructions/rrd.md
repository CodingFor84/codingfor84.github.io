---
source: z80_cpu_user_manual.pdf
pdfPages: "254-255"
printedPages: "240-241"
section: "RRD"
group: "Rotate and Shift Group"
pageCoverage: "254 full; 255 full"
---

# RRD

## Operation

![RRD bit-flow diagram: BCD nibble rotate right between A(3..0) and (HL)](../images/op-rrd.svg)

## Op Code

`RRD`

## Operands

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 1 | 0 | 0 | 1 | 1 | 1 | `67` |

## Description

The contents of the low-order four bits (bits 3, 2, 1, and 0) of memory location (HL) are copied to the low-order four bits of the Accumulator (Register A). The previous contents of the low-order four bits of the Accumulator are copied to the high-order four bits (7, 6, 5, and 4) of location (HL); and the previous contents of the high-order four bits of (HL) are copied to the low-order four bits of (HL). The contents of the high-order bits of the Accumulator are unaffected. M Cycles                T States             4 MHz E.T. 5                18 (4, 4, 3, 4, 3)          4.50

::: info Note:
(HL) refers to the memory location specified by the contents of the HL register pair.
:::

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 5 | 18 (4, 4, 3, 4, 3) | 4.50 |

## Condition Bits Affected

S is set if the Accumulator is negative after an operation; otherwise, it is reset.

Z is set if the Accumulator is 0 after an operation; otherwise, it is reset.

H is reset.

P/V is set if the parity of the Accumulator is even after an operation; otherwise, it is reset.

N is reset.

C is not affected.

## Example

The HL register pair contains `5000h` and the Accumulator and memory location `5000h` contain the following data.

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | Accumulator |


| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | (5000h) |

Upon the execution of an RRD instruction, the Accumulator and memory location `5000h` now contain:

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Accumulator |


| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | --- |
| 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | (5000h) |
