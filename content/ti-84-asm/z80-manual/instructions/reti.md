---
source: z80_cpu_user_manual.pdf
pdfPages: "302-303"
printedPages: "288-289"
section: "RETI"
group: "Call and Return Group"
pageCoverage: "302 full; 303 full"
possibleTypos:
  - "the IE0 of B is reset (High) (digit 0 instead of letter O in IEO)"
---

# RETI

## Operation

Return from Interrupt

## Op Code

`RETI`

| 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 | Hex |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | `ED` |
| 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | `4D` |

## Operands

None.

::: details How to read this opcode table
<!--@include: ../_partials/opcode-table-help.md-->
:::

## Description

This instruction is used at the end of a maskable interrupt service routine to:

- Restore the contents of the Program Counter (analogous to the RET instruction)
- Signal an I/O device that the interrupt routine is completed. The RETI instruction also facilitates the nesting of interrupts, allowing higher priority devices to temporarily suspend service of lower priority service routines. However, this instruction does not enable interrupts that were disabled when the interrupt routine was entered. Before doing the RETI instruction, the enable interrupt instruction (EI) should be executed to allow recognition of interrupts after completion of the current service routine.

| M Cycles | T States | 4 MHz E.T. |
| :-: | :-: | :-: |
| 4 | 14 (4, 4, 3, 3) | 3.50 |

## Condition Bits Affected

None.

## Example

Assume that there are two interrupting devices, A and B, connected in a daisy-chain configuration, with A having a higher priority than B.

![RETI daisy-chain interrupt diagram showing devices A and B with IEI, IEO, and active-low INT](../images/reti-daisy-chain.svg)

B generates an interrupt and is acknowledged. The interrupt enable out, IEO, of B goes Low, blocking any lower priority devices from interrupting while B is being serviced. Then A generates an interrupt, suspending service of B. The IEO of A goes Low, indicating that a higher priority device is being serviced. The A routine is completed and a RETI is issued resetting the IEO of A, allowing the B routine to continue. A second RETI is issued on completion of the B routine and the IE0 of B is reset (High), allowing lower-priority devices interrupt access.
