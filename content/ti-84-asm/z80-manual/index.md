---
title: Z80 CPU User Manual
---

# Z80 CPU User Manual

Complete web reference for the Zilog Z80 processor — the CPU inside the monochrome TI-84+ and TI-83+ calculators. Browse the architecture chapters for how the chip works, or jump straight into the 150 instruction cards for exact opcodes, flags, and cycle timing. *(Using a colour TI-84 Plus CE? Its eZ80 CPU builds on these Z80 instructions — see the [Models & TI-84+ CE Guide](/models-and-ce) for what carries over and where to get CE tools.)*

> **Source:** Adapted from the Zilog *Z80 CPU User Manual* (`UM008011-0816`, August 2016) — [original PDF](/pdf/z80_cpu_user_manual.pdf).

## Start Here

- **[How to Read Z80 Opcode & Register Tables](reading-opcode-tables)** — New to Z80 bit boxes? Start here for a quick guide to bits `7..0`, prefix bytes (`CB`, `DD`, `ED`, `FD`), register codes (`r`, `dd`, `qq`, `ss`, `cc`), signed offsets (`d`, `e`), and timing columns.
- **[Undocumented Z80 Opcodes & `spasm`](undocumented-opcodes)** — Hardware behavior, TI-84+ usefulness, and tested `#define` macros for undocumented opcodes (`in f, (c)`, `sll`, `ixh`/`ixl`, `out (c), 0`, `im 0/1`, and 3-operand `DD`/`FD CB` instructions).
- **[Z80 Instruction Set — All 150 Instructions](instructions/)** — Every Z80 instruction with opcodes, bit-flow diagrams, timing, flags, and worked examples.

## Architecture & Reference Chapters

| Chapter | What It Covers |
| --- | --- |
| [Architectural Overview](architectural-overview) | Internal registers (`A`, `F`, `B`–`L`, alternate set, `IX`, `IY`, `SP`, `PC`, `I`, `R`) and CPU block diagram. |
| [Pin Functions](pin-functions) | Address bus, data bus, control signals, clock, reset, and interrupt pins. |
| [Timing](timing) | Instruction fetch (`M1`), memory read/write, I/O cycles, wait states, interrupts, and `HALT`. |
| [Interrupt Response](interrupt-response) | `EI`/`DI`, maskable interrupts (Modes 0, 1, and 2), and nonmaskable interrupts (`NMI`). |
| [Hardware and Software Implementation](hardware-and-software-implementation) | Minimum system wiring, RAM interfacing, wait-state control, and short Z80 coding examples. |
| [Instruction Types and Addressing Modes](instruction-types-and-addressing-modes) | Overview of load, arithmetic, jump, call, bit, and I/O instructions plus addressing modes. |
| [Status Flags](status-flags) | How `S`, `Z`, `H`, `P/V`, `N`, and `C` work and how instructions update them. |

## Opcode Summary Tables

Quick-scan matrices showing every instruction's binary and hex encoding:

- [Opcode Notation, Load & Exchange](opcodes-notation-and-load-exchange)
- [Block Transfer & Arithmetic](opcodes-block-and-arithmetic)
- [Rotate, Shift & Bit](opcodes-rotate-shift-and-bit)
- [Jump, Call, Return & I/O](opcodes-jump-io-and-control)

## Instruction Set by Category (150 Instructions)

- **[8-Bit Load](instructions/#_8-bit-load)** — `LD` (8-bit registers, `(HL)`, `(IX+d)`, `(IY+d)`, `(BC)`, `(DE)`, `(nn)`, `I`, `R`)
- **[16-Bit Load](instructions/#_16-bit-load)** — `LD` (16-bit `dd`, `IX`, `IY`, `SP`), `PUSH`, `POP`
- **[Exchange, Block Transfer, and Search](instructions/#exchange-block-transfer-and-search)** — `EX`, `EXX`, `LDI`, `LDIR`, `LDD`, `LDDR`, `CPI`, `CPIR`, `CPD`, `CPDR`
- **[8-Bit Arithmetic](instructions/#_8-bit-arithmetic)** — `ADD`, `ADC`, `SUB`, `SBC`, `AND`, `OR`, `XOR`, `CP`, `INC`, `DEC`
- **[General-Purpose Arithmetic and CPU Control](instructions/#general-purpose-arithmetic-and-cpu-control)** — `DAA`, `CPL`, `NEG`, `CCF`, `SCF`, `NOP`, `HALT`, `DI`, `EI`, `IM`
- **[16-Bit Arithmetic](instructions/#_16-bit-arithmetic)** — `ADD`, `ADC`, `SBC`, `INC`, `DEC` (16-bit `HL`, `IX`, `IY`, `ss`)
- **[Rotate and Shift](instructions/#rotate-and-shift)** — `RLCA`, `RLA`, `RRCA`, `RRA`, `RLC`, `RL`, `RRC`, `RR`, `SLA`, `SRA`, `SRL`, `RLD`, `RRD`
- **[Bit Set, Reset, and Test](instructions/#bit-set-reset-and-test)** — `BIT`, `SET`, `RES`
- **[Jump](instructions/#jump)** — `JP`, `JR`, `DJNZ`
- **[Call and Return](instructions/#call-and-return)** — `CALL`, `RET`, `RETI`, `RETN`, `RST`
- **[Input and Output](instructions/#input-and-output)** — `IN`, `INI`, `INIR`, `IND`, `INDR`, `OUT`, `OUTI`, `OTIR`, `OUTD`, `OTDR`

*(Looking for TI-84+ OS routines or RAM addresses? See the [Agent Reference Index](/AGENT-INDEX), [RAM Map Quick Reference](/ti-84-asm/ram-map-quick-ref), or [TI-OS System Routines](/tios-system/).)*
