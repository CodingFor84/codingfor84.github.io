---
source: z80_cpu_user_manual.pdf
pdfPages: "321-322"
printedPages: "307-308"
section: "OUT (C), r"
group: "Input and Output Group"
pageCoverage: "321 full; 322 full"
---

# OUT (C), r

## Operation

(C) ← r

## Op Code

`OUT`

## Operands

*(C)*, *r*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | *r* ||| 0 | 0 | 1 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Register C are placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. The contents of Register B are placed on the top half (A8 through A15) of the address bus at this time. Then the byte contained in register *r* is placed on the data bus and written to the selected peripheral device. Register *r* identifies any of the CPU registers shown in the following table, which also shows the corresponding three-bit *r* field for each that appears in the assembled object code.

| Register | r |
| :-: | :-: |
| B | `000` |
| C | `001` |
| D | `010` |
| E | `011` |
| H | `100` |
| L | `101` |
| A | `111` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 4, 4) | 3.00 |

## Condition Bits Affected

None.

## Example

If Register C contains `01h` and the D Register contains `5Ah`, then upon the execution of an `OUT (C), D` instruction, byte `5Ah` is written to the peripheral device mapped to I/O port address `01h`.
