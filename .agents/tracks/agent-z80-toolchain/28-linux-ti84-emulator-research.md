# 28 — Research Linux TI-84+ emulators for headless agent testing

Type: research
Status: resolved
Review: auto
Blocked by:

## Question

What is the most robust method for AI agents running on Linux to execute monochrome TI-84+ Z80 programs (`.8xp` and `.8xk` on TI-OS v2.55MP) and get real output and debugging feedback?

Specifically evaluate:
1. Whether a maintained/buildable Linux port of **WabbitEmu** exists (or whether its C/C++ core can be compiled/wrapped headlessly on Linux).
2. Other monochrome TI-84+ emulators for Linux (e.g., **TilEm2 / `libtilemcore`**, **MAME `ti84p`**, **jsTIfied**, **z80emu / other open-source TI-83+/84+ emulators**, etc.).
3. If no emulator supports headless CLI/agent debugging out of the box, which open-source codebase is cleanest to fork/wrap into a small headless Linux CLI harness for agents.

Every candidate must be graded against the 5 required agent capabilities:
- Load TI-84+ OS (typically v2.55MP ROM/OS image)
- Load a `.8xp` program or `.8xk` Flash app and execute it (including scripted keypresses / startup)
- View screen at checkpoints as **both** a 16×8 ASCII grid (default large-font homescreen / `textShadow`) and a **96×64 monochrome image** (pixel-accurate LCD)
- View RAM contents and Z80 CPU registers at checkpoints (breakpoints / stepping)
- Search across Flash ROM pages and RAM pages for hooks, system routines, and tables
- Programmatically trigger calculator hardware buttons (single presses, held/simultaneous keys, supporting both OS `GetKey`/`GetCSC` and direct port `$01` keypad reads)

## Report location

- `.agents/tracks/agent-z80-toolchain/research/linux-ti84-emulators.md`

## Answer

- **Recommended path**: Build a thin headless Linux C CLI wrapper around **TilEm2's `libtilemcore` (`emu/`)** (GNU LGPL v2.1+, GTK-free C core, already in Debian/Ubuntu repos and proven in headless TI-84+ OS v2.55MP research). Estimated effort: 2–4 days for MVP, 1–2 weeks for a polished JSON/stdin-stdout agent daemon.
- **Strong fallback**: **WabbitEmu's C core (`sputt/wabbitemu`, MIT)** — separable from Win32 UI and includes **BootFree** for building a ROM from a `.8xu` OS upgrade file, though ~11 years stale upstream.
- **Other candidates ruled out**: MAME (`ti84p` marked `NOT_WORKING`), jsTIfied (closed-source minified browser JS), CEmu (eZ80 / TI-84+ CE only), VirtualTI/PindurTI (legacy Windows-only), KnightOS `z80e` (targets KnightOS rather than full TI-OS v2.55MP fidelity).
- **Key technical catches**: `textShadow` (16×8 homescreen buffer) is at **`$8508`–`$8587`** (not `$86E8`); a `.8xu` OS file lacks the protected boot page (`0x3F`) and requires BootFree or a full `.rom` dump; compile `libtilemcore` with `#undef WORDS_BIGENDIAN`.
- Full comparison table and build details: [`research/linux-ti84-emulators.md`](./research/linux-ti84-emulators.md).
