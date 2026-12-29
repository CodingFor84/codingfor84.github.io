---
source: z80_cpu_user_manual.pdf
pdfPages: "306-307"
printedPages: "292-293"
section: "RST p"
group: "Call and Return Group"
pageCoverage: "306 full; 307 full"
possibleTypos:
  - "PCL ← P (uppercase P instead of lowercase p in Operation)"
  - "using the corresponding T state. (should be 't' field, not T state)"
  - "Condition Bits Affected section omitted in source PDF"
  - "object code 1101111 (7 bits printed; missing one 1 for 8-bit 11011111 / DFh)"
---

# RST p

## Operation

(SP – 1) ← PCH, (SP – 2) ← PCL, PCH ← 0, PCL ← P

## Op Code

`RST`

## Operand

*p*

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | *t* ||| 1 | 1 | 1 |

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

The current Program Counter (PC) contents are pushed onto the external memory stack, and the Page 0 memory location assigned by operand *p* is loaded to the PC. Program execution then begins with the op code in the address now pointed to by PC. The push is performed by first decrementing the contents of the Stack Pointer (SP), loading the high-order byte of PC to the memory address now pointed to by SP, decrementing SP again, and loading the low-order byte of PC to the address now pointed to by SP. The Restart instruction allows for a jump to one of eight addresses indicated in the following table. The operand *p* is assembled to the object code using the corresponding T state.

Because all addresses are stored in Page 0 of memory, the high-order byte of PC is loaded with `00h`. The number selected from the *p* column of the table is loaded to the low-order byte of PC.

| p | t |
| :-: | :-: |
| `00h` | `000` |
| `08h` | `001` |
| `10h` | `010` |
| `18h` | `011` |
| `20h` | `100` |
| `28h` | `101` |
| `30h` | `110` |
| `38h` | `111` |


| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 3 | 11 (5, 3, 3) | 2.75 |

## Condition Bits Affected

*(Not printed in source PDF.)*

## Example

If the Program Counter contains `15B3h`, then upon the execution of an `RST 18h` (object code `1101111`) instruction, the PC contains `0018h` as the address of the next fetched op code.
