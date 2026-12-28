# Track: Agent Z80 Toolchain & End-to-End Coding Milestone

Label: `wayfinder:map`

## Archetype
software

## Destination
An AI agent can autonomously write, assemble, run, inspect (16×8 text screen, 96×64 monochrome LCD image, RAM, Z80 registers, Flash/RAM search), and verify a real monochrome TI-84+ Z80 assembly program end to end on Linux — backed by the core reference docs it needs to code accurately.

## Notes
- **Hardware target**: Monochrome TI-84+ (Z80 CPU), typically TI-OS v2.55MP (ROM/OS image supplied by CEO).
- **Primary audience**: AI agents coding in Z80 assembly, C, and TI-BASIC; human-friendly VitePress site is secondary.
- **Core emulator requirements (CEO 2026-12-29)**:
  1. Load TI-84+ OS (v2.55MP).
  2. Load `.8xp` RAM program or `.8xk` Flash app and execute it.
  3. Capture screen at checkpoints as both 16×8 ASCII grid (`textShadow` / homescreen) and 96×64 monochrome image.
  4. Inspect RAM contents and Z80 CPU registers at checkpoints (breakpoints/stepping).
  5. Search across Flash ROM and RAM pages for hooks, system routines, and tables.
  6. Programmatically trigger calculator hardware buttons (single presses, held/simultaneous keys, supporting both OS `GetKey`/`GetCSC` and direct port `$01` reads).

## Decisions so far
- [28 - Research Linux TI-84+ emulators for headless agent testing](./28-linux-ti84-emulator-research.md): Build a thin headless Linux C CLI wrapper around TilEm2's `libtilemcore` (LGPL-2.1+, GTK-free); WabbitEmu C core (MIT, with BootFree) as fallback. `textShadow` is at `$8508`.
- [29 - Research Linux Z80 assembly toolchain and canonical ti83plus.inc](./29-linux-z80-assembler-toolchain-research.md): Use `spasm-ng` (`make NO_APPSIGN=1`) for native `.8xp` assembly + `rabbitsign` (`apt-get`) for `.8xk` signing; fetch `ti83plus.inc` externally rather than vendoring TI-copyrighted file.

## Not yet specified
- Exact emulator architecture (native Linux emulator vs. custom headless CLI wrapper around `libtilemcore` / WabbitEmu core / JS core) — waiting on [28 - Research Linux TI-84+ emulators for headless agent testing](./28-linux-ti84-emulator-research.md)
- Exact Z80 assembler + include files + signing pipeline on Linux — waiting on [29 - Research Linux Z80 assembly toolchain and canonical ti83plus.inc](./29-linux-z80-assembler-toolchain-research.md)
- Missing reference guides needed before the first coding milestone: RAM locations / safe RAM map, RAM vs. Flash assembly programs (8 KB limit, headers, trade-offs), and agent-facing index (`content/AGENT-INDEX.md`)
- Exact specification of the first basic Z80 assembly milestone task

## Out of scope
- TI-84+ CE (eZ80) emulator or primary toolchain (note key compatibility differences only)
- GUI-only interactive emulator workflows that cannot be driven headlessly from CLI/scripts
