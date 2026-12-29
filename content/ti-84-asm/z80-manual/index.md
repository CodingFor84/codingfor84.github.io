---
title: Z80 CPU User Manual
---

# Z80 CPU User Manual

Complete web reference for the Zilog Z80 processor — the CPU inside the monochrome TI-84+ and TI-83+ calculators. Browse the architecture chapters for how the chip works, or jump straight into the 150 instruction cards for exact opcodes, flags, and cycle timing.

> **Source credit:** Adapted from the official Zilog *Z80 CPU User Manual* (`UM008011-0816`, August 2016; also available as the [original PDF](/pdf/z80_cpu_user_manual.pdf)). Printed page cross-references have been replaced with live links, and raster rotate/shift diagrams have been rebuilt as crisp vector SVGs.

## Start Here

- **[How to Read Z80 Opcode & Register Tables](reading-opcode-tables)** — New to Z80 bit boxes? Start here for a quick guide to bits `7..0`, prefix bytes (`CB`, `DD`, `ED`, `FD`), register codes (`r`, `dd`, `qq`, `ss`, `cc`), signed offsets (`d`, `e`), and timing columns.
- **[Z80 Instruction Set — All 150 Cards](instructions/)** — Every Z80 instruction grouped across all 11 instruction groups, with opcodes, bit-flow diagrams, timing, flags, and worked examples.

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

Quick-scan matrices grouping every instruction's binary and hex encoding:

- [Opcode Notation & Load / Exchange Groups](opcodes-notation-and-load-exchange)
- [Block Transfer & Arithmetic Groups](opcodes-block-and-arithmetic)
- [Rotate, Shift & Bit Groups](opcodes-rotate-shift-and-bit)
- [Jump, Call, Return & I/O Groups](opcodes-jump-io-and-control)

## Instruction Groups (150 Cards)

- [8-Bit Load Group](instructions/#_8-bit-load-group) (21 cards)
- [16-Bit Load Group](instructions/#_16-bit-load-group) (19 cards)
- [Exchange, Block Transfer, and Search Group](instructions/#exchange-block-transfer-and-search-group) (14 cards)
- [8-Bit Arithmetic Group](instructions/#_8-bit-arithmetic-group) (17 cards)
- [General-Purpose Arithmetic and CPU Control Groups](instructions/#general-purpose-arithmetic-and-cpu-control-groups) (12 cards)
- [16-Bit Arithmetic Group](instructions/#_16-bit-arithmetic-group) (11 cards)
- [Rotate and Shift Group](instructions/#rotate-and-shift-group) (16 cards)
- [Bit Set, Reset, and Test Group](instructions/#bit-set-reset-and-test-group) (9 cards)
- [Jump Group](instructions/#jump-group) (11 cards)
- [Call and Return Group](instructions/#call-and-return-group) (7 cards)
- [Input and Output Group](instructions/#input-and-output-group) (12 cards)

*(Looking for TI-84+ OS routines or RAM addresses? See the [Agent Reference Index](/AGENT-INDEX), [RAM Map Quick Reference](/ti-84-asm/ram-map-quick-ref), or [TI-OS System Routines](/tios-system/).)*
