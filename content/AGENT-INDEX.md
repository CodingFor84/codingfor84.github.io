---
title: Agent Reference Index (Monochrome TI-84+)
---

# Agent Reference Index

Fast, grep-friendly map from the 10 monochrome TI-84+ (Z80) reference pillars to exact repo files. Use this page first to jump straight to verified docs before writing Z80 assembly, running `spasm`, or testing in `ti84emu`.

> **Primary target:** Monochrome TI-84+ / TI-83+ (Z80 CPU, TI-OS v2.55MP). For colour TI-84+ CE (eZ80) orientation and tools, see the [Models & TI-84+ CE Guide](/models-and-ce).

## Quickstart: Build, Run & Test a TI-84+ Assembly Program

The cross-platform emulator (`ti84emu`) and Z80 toolchain helpers (`z80-toolchain/`) live in the companion repository **[CodingFor84/ti84-tools](https://github.com/CodingFor84/ti84-tools)** (prebuilt binaries for Linux, macOS, and Windows are published on its Releases page).

From a clone of `CodingFor84/ti84-tools`:

```bash
# 1. Assemble a .8xp RAM program with the bundled ti83plus.inc equates
spasm -N -T -I z80-toolchain/inc myprog.asm myprog.8xp

# 2. (Optional) Sign a Flash app (.8xk) using the 0104 freeware key
rabbitsign -g myapp.hex   # verify with: rabbitsign -c myapp.8xk

# 3. Load and run headlessly in ti84emu (requires a TI-84+ .rom image)
ti84emu --rom ti84p.rom --load myprog.8xp --run-ms 500 --screen-text --screen-png out.png
```

**Top 3 monochrome TI-84+ gotchas:**

- **RAM program header & origin:** `.8xp` assembly programs execute at **`$9D95`** (`userMem`) and must begin with the two-byte `AsmPrgm` token **`t2ByteTok, tAsmCmp`** (`$BB, $6D`).
- **`textShadow` address:** The 16×8 homescreen text buffer lives at **`$8508`–`$8587`** (128 bytes), **not** `$86E8`.
- **Silent Link loading:** When sending `.8xp` files over the link port (`--load-mode link`), TI-OS uses the Silent Link protocol rather than injecting directly to `$9D95`; use `--load-mode ram` for direct headless execution testing.

## The 10 Reference Pillars

| # | Pillar | Status | Reference Links & Paths | Notes |
| --- | --- | --- | --- | --- |
| 1 | Z80 CPU instruction set & timing | Available | [Z80 CPU User Manual](/ti-84-asm/z80-manual/), [Z80 Instruction Set](/ti-84-asm/z80-manual/instructions/), [Reading Opcode Tables](/ti-84-asm/z80-manual/reading-opcode-tables), [Undocumented Opcodes & `spasm`](/ti-84-asm/z80-manual/undocumented-opcodes), `content/public/pdf/z80_cpu_user_manual.pdf` | Zilog Z80 CPU User Manual (`UM008011-0816`), all 150 instructions, flags, cycle timing, and undocumented opcodes with `spasm` macros. |
| 2 | Hardware ports & I/O (keypad, LCD, link, APD, busy indicator) | Available | [Keyboard](/ti-84-asm/dev-guide/keyboard), [GetKey](/ti-84-asm/dev-guide/keyboard-getkey), [Display](/ti-84-asm/dev-guide/display), [Run (Busy) Indicator](/ti-84-asm/dev-guide/run-busy-indicator), [APD](/ti-84-asm/dev-guide/apd-automatic-power-down), [Link Port](/ti-84-asm/dev-guide/link-port) | Covers OS driver layer. Direct port quick-ref table is not yet written. |
| 3 | Memory map, RAM structure & safe RAM | Available | [RAM Map Quick Reference](/ti-84-asm/ram-map-quick-ref), [Z80 RAM Structure](/ti-84-asm/dev-guide/z80-ram-structure), [Safe RAM Locations](/ti-84-asm/dev-guide/safe-ram-locations) | `textShadow` is at **`$8508`–`$8587`** (128 bytes, 16×8), **not** `$86E8`. |
| 4 | Flash ROM layout, 16 KB pages & archiving | Available | [Flash ROM Structure](/ti-84-asm/dev-guide/flash-rom-structure), [Archiving and Unarchiving](/ti-84-asm/dev-guide/archiving-and-unarchiving) | TI-83+ (512 KB, 32 pages) and Silver Edition (2 MB, 128 pages). |
| 5 | TI-OS system routines (`B_CALL` / `bcall`, `RST`, `B_JUMP`) | Available | [TI-OS System Routines (A–Z)](/tios-system/), [System Development Environment](/ti-84-asm/dev-guide/system-development-environment), `content/public/pdf/83psysroutines.pdf` | Full per-routine pages under `content/tios-system/<Routine>.md`. |
| 6 | System flags (`IY` offsets), `OP1`–`OP6` & system variables | Available | [System Flags](/ti-84-asm/dev-guide/system-flags), [OP1–OP6 RAM Registers](/ti-84-asm/dev-guide/op1-through-op6-ram-registers), [System Variables Area](/ti-84-asm/dev-guide/system-variables-area) | Quick-grep subset also in [RAM Map Quick Reference](/ti-84-asm/ram-map-quick-ref). |
| 7 | Display, fonts, buffers (`textShadow`, `plotSScreen`) & graphing | Available | [Display](/ti-84-asm/dev-guide/display), [Display Format & Driver](/ti-84-asm/dev-guide/display-format-and-driver), [Graphing and Drawing](/ti-84-asm/dev-guide/graphing-and-drawing), [ClrTxtShd](/tios-system/ClrTxtShd), [PutS](/tios-system/PutS), [SaveDisp](/tios-system/SaveDisp) | Homescreen is 16×8 text; LCD is 96×64 monochrome (768 bytes). |
| 8 | User variables, Symbol Table (VAT), AppVars & FPS | Available | [User RAM](/ti-84-asm/dev-guide/user-ram), [Variable Naming Conventions](/ti-84-asm/dev-guide/variable-naming-conventions), [Accessing User Variables](/ti-84-asm/dev-guide/accessing-user-variables), [Creating Variables](/ti-84-asm/dev-guide/creating-variables), [Symbol Table Structure](/ti-84-asm/dev-guide/symbol-table-structure), [Floating Point Stack](/ti-84-asm/dev-guide/floating-point-stack) | Includes resizing, storing, recalling, and deleting variables. |
| 9 | Program formats (`.8xp` vs. `.8xk`), headers, signing & exiting | Available | [RAM vs. Flash Programs](/ti-84-asm/ram-vs-flash), [Entering and Exiting](/ti-84-asm/dev-guide/entering-and-exiting), [Hello Application](/ti-84-asm/dev-guide/application-development-process/hello-application), [Signing and Downloading](/ti-84-asm/dev-guide/application-development-process/signing-and-downloading) | `.8xp` runs at `$9D95` (~8,811 B limit); `.8xk` runs at `$4000` (16 KB pages). |
| 10 | Cross-platform build, signing & headless emulation toolchain | Available | [CodingFor84/ti84-tools](https://github.com/CodingFor84/ti84-tools) (`z80-toolchain/`, `ti84emu/`) | `spasm-ng` + `rabbitsign` + cross-platform TilEm2 `libtilemcore` headless CLI (`ti84emu`) for Linux, macOS, and Windows. |
| — | C programming (`z88dk`, `sccz80` / `zsdcc`) | Available | [C Programming (z88dk)](/ti-84-c/), [Getting Started](/ti-84-c/getting-started), [Size Benchmarks & Hybrid](/ti-84-c/size-benchmarks-and-hybrid), [RAM & Safe C](/ti-84-c/ram-management-and-safety), [Flash Apps (`.8xk`)](/ti-84-c/flash-apps-and-multipage) | Use `+ti83p -subtype=asm -compiler=sdcc -SO3 -Cs--reserve-regs-iy` for `.8xp` or `-subtype=app_one_page` for signed `.8xk`. |
| — | TI-BASIC ↔ Flash App library calls | Available | [OpenLib( and ExecLib](/ti-basic/openlib-and-execlib), [Writing ExecLib Flash Apps](/ti-84-asm/writing-execlib-flash-apps) | Calling and implementing `$4087` / Library Hook (`$9B80`) Flash Apps from TI-BASIC, plus Parser Hook (`$9BAC`) & `_FindApp` alternatives. |

## Original Reference PDFs

- **TI-83 Plus SDK Developer Guide:** [sdk83pguide.pdf](/pdf/sdk83pguide.pdf) (web version: [Assembly Developer Guide](/ti-84-asm/dev-guide/introduction/))
- **TI-83 Plus System Routines:** [83psysroutines.pdf](/pdf/83psysroutines.pdf) (web version: [TI-OS System Routines](/tios-system/))
- **Zilog Z80 CPU User Manual:** [z80_cpu_user_manual.pdf](/pdf/z80_cpu_user_manual.pdf) (web version: [Z80 CPU User Manual](/ti-84-asm/z80-manual/))
