---
source: z80_cpu_user_manual.pdf
pdfPages: "310-311"
printedPages: "296-297"
section: "IN r (C)"
group: "Input and Output Group"
pageCoverage: "310 full; 311 full"
possibleTypos:
  - "IN r (C) (heading omits comma between r and (C); Operands uses r, (C))"
---

# IN r (C)

## Operation

r ← (C)

## Op Code

`IN`

## Operands

*r*, *(C)*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | *r* ||| 0 | 0 | 0 | |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The contents of Register C are placed on the bottom half (A0 through A7) of the address bus to select the I/O device at one of 256 possible ports. The contents of Register B are placed on the top half (A8 through A15) of the address bus at this time. Then one byte from the selected port is placed on the data bus and written to register *r* in the CPU. Register *r* identifies any of the CPU registers shown in the following table, which also indicates the corresponding 3-bit *r* field for each. The flags are affected, checking the input data.

| Register | r | |
| :-: | :-: | --- |
| Flag | `110` | Undefined op code; set the flag |
| B | `000` | |
| C | `001` | |
| D | `010` | |
| E | `011` | |
| H | `100` | |
| L | `101` | |
| A | `111` | |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 12 (4, 4, 4) | 3.00 |

## Condition Bits Affected

S is set if input data is negative; otherwise, it is reset.

Z is set if input data is 0; otherwise, it is reset.

H is reset.

P/V is set if parity is even; otherwise, it is reset.

N is reset.

C is not affected.

## Example

Register C contains `07h`, Register B contains `10h`, and byte `7Bh` is available at the peripheral device mapped to I/O port address `07h`. Upon the execution of an `IN D, (C)` command, the D Register contains `7Bh`.
