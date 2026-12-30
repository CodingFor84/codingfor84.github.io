---
title: C Programming on the Monochrome TI-84+
---

# C Programming on the Monochrome TI-84+

You don't have to write every line of a monochrome TI-84+ (or TI-83+) project in Z80 assembly. With **`z88dk`**, you can write game logic, menus, parsers, and state machines in C, then drop into small assembly helpers only where speed or size really matters.

Most warnings that "C is too bloated for the TI-84+" come from calling `printf()` — not from C itself. A minimal C program with `CRT_ENABLE_STDIO=0` starts at **280–285 bytes**, and putting your code in a Flash App (`.8xk`) lifts the **~8,811-byte** RAM execution limit completely.

## C vs. Z80 Assembly vs. Hybrid

Pick the approach that fits your project's size budget and performance target.

| Approach | Typical overhead | Best for | Trade-off |
| --- | --- | --- | --- |
| **Pure C (`zsdcc`)** | **285 B** CRT floor (`CRT_ENABLE_STDIO=0`) | Menus, tools, puzzle games, prototypes, multi-page Flash Apps | Slightly larger and slower than hand-written Z80 (about 2× larger user code on typical loops) |
| **Hybrid (C + `.asm`)** | **285 B** CRT + tiny `__z88dk_fastcall` helpers | Most real games and utilities | Best balance: readable C logic with full-speed `LDIR` fills, sprite blits, and `bcall`s |
| **Pure Z80 assembly (`spasm`)** | **3 B** raw (`ret`) | Sub-500 B tools, interrupt-driven engines, tight frame-rate loops | Slowest to write, refactor, and debug |

::: tip Monochrome TI-84+ (Z80) only
These guides cover the **monochrome TI-84+ / TI-83+ (Z80 CPU)**. The colour **TI-84+ CE** uses a 24-bit eZ80 CPU and a different toolchain (`CE C/C++ Toolchain` / `ez80-clang`). If you're targeting a colour CE model, see the [Models & TI-84+ CE Guide](/models-and-ce) instead of using `+ti83p` flags or monochrome RAM addresses.
:::

## Guide Directory

Work through the guides in order, or jump straight to the task you need.

- **[Getting Started with `z88dk`](/ti-84-c/getting-started):** Install `z88dk`, avoid the `+ti8x` and `-subtype=default` traps, compile your first `.8xp` program with `sccz80` or `zsdcc`, and debug with a RAM log buffer in `ti84emu`.
- **[Compilers, Alternatives & Libraries](/ti-84-c/compilers-and-libraries):** Compare `sccz80` vs. `zsdcc`, see why other C toolchains (`CEdev`, `GCC4TI`, Small-C) don't fit, and check what TI-84+ Z80 C libraries exist.
- **[Code Size, Bloat Myths & Hybrid C + Assembly](/ti-84-c/size-benchmarks-and-hybrid):** Real byte-count benchmarks comparing `printf()`, `puts()`, `cputs()`, TI-OS `bcall(_PutS)`, `sccz80`, `zsdcc -SO3`, and `spasm`, plus copy-pasteable inline and linked assembly patterns.
- **[RAM Management & Safe C Guidelines](/ti-84-c/ram-management-and-safety):** Hardware stack limits (`~335–345 B`), `malloc()`/`free()` placement in safe RAM, `z88dk`'s RAM collisions (`statVars`, `saveSScreen`, `appBackUpScreen`), and a crash-prevention checklist.
- **[Single-Page & Multi-Page Flash Apps (`.8xk`)](/ti-84-c/flash-apps-and-multipage):** Build signed `.8xk` Flash Apps straight from `z88dk` without external signing keys, and scale past 16 KiB with a 14-byte RAM-resident port-6 trampoline.

## Related References

- [RAM vs. Flash Programs](/ti-84-asm/ram-vs-flash): Compare `.8xp` RAM programs and `.8xk` Flash Applications side by side.
- [RAM Map Quick Reference](/ti-84-asm/ram-map-quick-ref): Safe scratch RAM addresses, system flags, and key buffers.
- [Z80 CPU User Manual](/ti-84-asm/z80-manual/): Complete Z80 instruction set and timing tables for hybrid assembly helpers.
- [TI-OS System Routines](/tios-system/): Per-routine docs for `bcall` targets like [`PutS`](/tios-system/PutS) and [`ClrLCDFull`](/tios-system/ClrLCDFull).

Ready to compile your first program? Start with [Getting Started with `z88dk`](/ti-84-c/getting-started).
