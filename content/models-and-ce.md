---
title: TI-83 / TI-84 Models & Programming the TI-84 Plus CE
---

# TI-83 / TI-84 Models & Programming the TI-84 Plus CE

Texas Instruments sold more than a dozen calculators under the TI-83 and TI-84 names. On the outside they look similar and share much of the same TI-BASIC language, but under the hood there is a sharp hardware split between the **monochrome Z80 models** and the **colour TI-84 Plus CE (eZ80)** models.

This site focuses on the **monochrome TI-84+ and TI-83+ (Z80)** family. If you own a **TI-84 Plus CE** (or **TI-83 Premium CE**), this page shows how the models compare, what changes on the CE, where to get the right tools, and which pages on this site still apply to you.

## Which Calculator Do You Have?

You can tell which family you have in a few seconds:

- **Black-and-white pixel screen (`96×64`):** You have a monochrome Z80 calculator (`TI-83`, `TI-83 Plus`, `TI-83 Plus SE`, `TI-84 Plus`, or `TI-84 Plus SE`). The TI-83 Plus and monochrome TI-84+ models are the main focus of this site.
- **Colour screen (`320×240`), thin rechargeable body:** You have a **TI-84 Plus CE**, **TI-84 Plus CE Python**, or **TI-83 Premium CE** (French edition). These use the 24-bit **eZ80** CPU and need the CE toolchain below.
- **Colour screen (`320×240`), thicker body with 4×AAA batteries or "C Silver Edition" on the bezel:** You have a **TI-84 Plus C Silver Edition (CSE)**—a short-lived bridge model with the older 15 MHz Z80 CPU and a colour screen.

## Model Comparison

| Model | CPU & Speed | Screen | Memory (RAM / Flash) | Works with this site? |
| --- | --- | --- | --- | --- |
| **TI-83** | Z80, 6 MHz | 96×64 mono | 32 KB / None (ROM) | **Partial.** Z80 instructions and most TI-BASIC apply, but there is no Flash ROM, no Flash Apps, and different OS call addresses. |
| **TI-83 Plus** | Z80, 6 MHz | 96×64 mono | 32 KB / 512 KB | **Yes.** Full match (6 MHz only, no USB port, OS caps at 1.19). |
| **TI-83 Plus SE** | Z80, 6 / 15 MHz | 96×64 mono | 128 KB / 2 MB | **Yes.** Full match (no USB port). |
| **TI-84 Plus** | Z80, 6 / 15 MHz | 96×64 mono | 48 or 128 KB / 1 MB | **Yes (primary target).** Full match across TI-BASIC, C (`z88dk`), and Z80 assembly. |
| **TI-84 Plus SE** | Z80, 6 / 15 MHz | 96×64 mono | 48 or 128 KB / 2 MB | **Yes.** Full match, with more Flash archive space (~1.5 MB). |
| **TI-84 Plus C Silver Edition (CSE)** | Z80, 6 / 15 MHz | 320×240 colour | 128 KB / 4 MB | **Limited.** Same Z80 CPU and TI-BASIC core, but a colour LCD controller, different RAM map/ports, and incompatible monochrome display code. |
| **TI-84 Plus CE / CE Python / TI-83 Premium CE** | **eZ80**, 48 MHz (24-bit) | 320×240 colour | 256 KB / 4 MB | **No for ASM/C; yes for TI-BASIC concepts.** Needs the CE C/C++ Toolchain (or built-in Python on CE Python). |

## How Programming Differs on the Colour Models

Moving from a monochrome TI-84+ to a TI-84 Plus CE changes almost everything below TI-BASIC:

- **Flat 24-bit eZ80 addressing instead of 16 KB paging:** In ADL (24-bit) mode, eZ80 registers (`HL`, `DE`, `BC`, `IX`, `IY`, `SP`, `PC`) hold 24-bit addresses across a flat 16 MB address space. You no longer juggle 16 KB Flash pages or squeeze RAM programs under an 8,811-byte execution cap.
- **C and C++ are the default on the CE:** With a 48 MHz CPU, 256 KB of RAM, and a mature LLVM/Clang-based toolchain, most CE games and utilities are written in standard C or C++ with ready-made graphics, keypad, and file I/O libraries—not hand-written assembly.
- **Memory-mapped colour LCD instead of monochrome ports:** The CE drives a 320×240 colour framebuffer directly in RAM (16-bit colour or 8-bit paletted mode) and uses memory-mapped I/O registers, rather than sending commands to the monochrome Toshiba T6A04 driver over ports `$10` and `$11`.
- **OS 5.5+ assembly lockout (and arTIfiCE):** Starting with OS 5.5, TI removed built-in `Asm(` execution on CE calculators. To run native C or eZ80 assembly programs on OS 5.5–5.8, you first install the **[arTIfiCE](https://yvantt.github.io/arTIfiCE/)** jailbreak, which restores ASM/C launching.
- **Built-in Python on CE Python models:** The TI-84 Plus CE Python (and TI-83 Premium CE Edition Python) includes a separate ARM coprocessor that runs Python scripts directly from the `PRGM` menu—no jailbreak or desktop compiler required.
- **A note on the TI-84 Plus C Silver Edition (CSE):** The CSE combines the old 15 MHz Z80 CPU with a 320×240 colour screen. Monochrome LCD and RAM-map code won't run on it, and eZ80 CE programs won't run on it either. Because it was short-lived and slow to redraw full-screen graphics, almost all colour development focuses on the CE instead.

## Getting Started on the TI-84 Plus CE

Use these tools and references if you are targeting the TI-84 Plus CE or TI-83 Premium CE:

- **[CE C/C++ Toolchain](https://ce-programming.github.io/toolchain/):** The standard compiler (`ez80-clang`) and C/C++ libraries (`graphx` for fast sprites and shapes, `keypadc` for key scanning, `fileioc` for AppVars, and `fontlibc` for text) for Windows, macOS, and Linux.
- **[CEmu Emulator](https://ce-programming.github.io/CEmu/):** Fast, cross-platform TI-84 Plus CE / TI-83 Premium CE emulator with a full debugger, memory viewer, TI-BASIC step debugger, and Python Edition support (downloads on [CE-Programming/CEmu](https://github.com/CE-Programming/CEmu)).
- **[arTIfiCE Jailbreak](https://yvantt.github.io/arTIfiCE/):** Restores native C and assembly program launching on CE calculators running OS 5.5 and later.
- **[TI Connect CE](https://education.ti.com/en/products/computer-software/ti-connect-ce-sw.html):** Texas Instruments' official USB transfer software and TI-BASIC editor (works with both monochrome TI-84+ and TI-84+ CE calculators).
- **[WikiTI: TI-84 Plus CE Hardware](https://wikiti.brandonw.net/index.php/Category:84PCE:General_Hardware_Information):** Low-level hardware reference covering memory layout, ports, and OS internals.
- **[EzCE eZ80 Docs](https://github.com/EzCE/ez80-docs):** Community documentation for eZ80 assembly, syscalls, and hardware on the CE.
- **[Learn @ Cemetech](https://learn.cemetech.net/index.php/Main_Page):** Active community wiki, tutorials, and forums covering TI-BASIC, CE C, and assembly.
- **[TI-Basic Developer](https://tibasicdev.wikidot.com/):** Deep command-by-command reference for TI-BASIC across the TI-83, TI-84+, CSE, and CE models.

## What on This Site Still Applies to the CE

Even though this site targets monochrome Z80 calculators, several sections carry over well:

- **[Z80 CPU User Manual](/ti-84-asm/z80-manual/) & [All 150 Instruction Cards](/ti-84-asm/z80-manual/instructions/):** The eZ80 builds directly on the Z80 instruction set (extending registers and addresses to 24 bits in ADL mode). Learning how flags, addressing modes, rotates, and core Z80 instructions work gives you a direct head start on eZ80 assembly.
- **[TI-BASIC: `OpenLib(` and `ExecLib`](/ti-basic/openlib-and-execlib):** Core TI-BASIC syntax, variables, lists, and control flow are shared across monochrome and CE calculators (the CE adds colour drawing commands and a wider 26×10 homescreen, though `ExecLib` Flash App hooks are monochrome-specific).
- **[RAM vs. Flash Programs](/ti-84-asm/ram-vs-flash):** Helpful for understanding the general split between RAM programs (`.8xp`) and Flash Apps (`.8xk` on monochrome; `.8ek` on CE), even though the exact addresses, size limits, and signing keys differ on the CE.

::: warning What does NOT carry over to the CE
Do not copy monochrome RAM addresses (`userMem`, `saveSScreen`, `textShadow`), `B_CALL` entry points from [TI-OS System Routines](/tios-system/), monochrome hardware ports (`$10`/`$11` LCD, `$06` Flash paging), or `z88dk` `+ti83p` compiler flags into a TI-84 Plus CE project. They target different hardware and will crash or fail to run on a CE.
:::
