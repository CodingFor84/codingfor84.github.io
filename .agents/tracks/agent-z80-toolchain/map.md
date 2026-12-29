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
- [30 - Install and smoke-test Linux Z80 assembly toolchain](./30-install-spasm-rabbitsign-toolchain.md): Installed `spasm` (`$HOME/.local/bin/spasm`, `v0.5-beta.3`) + `rabbitsign` (`2.1`) with verified `tools/z80-toolchain/smoke-test.sh` and `examples/hello.asm`.
- [31 - Build headless Linux TI-84+ emulator CLI](./31-build-ti84emu-headless-cli.md): Built self-contained `tools/ti84emu/` (`$HOME/.local/bin/ti84emu`) around TilEm2 `libtilemcore` with pure-C `.8xp`/`.8xk` parsers, zero GTK/X11/`libtifiles2` deps, and 8/8 passing synthetic-ROM & malformed-input tests.
- [32 - Core agent Z80 reference docs and Milestone 1 spec](./32-core-agent-reference-docs-and-milestone.md): Published `content/AGENT-INDEX.md`, `content/ti-84-asm/ram-vs-flash.md`, `content/ti-84-asm/ram-map-quick-ref.md`, fixed `AGENTS.md` `sidebar.js` path, and drafted [`milestone-1-spec.md`](./milestone-1-spec.md).
- [33 - Milestone 1: End-to-end Z80 assembly COUNTER.8xp on live TI-84+ OS 2.55MP](./33-milestone-1-counter-end-to-end.md): **Milestone 1 ACHIEVED** — added real TI-83+/84+ Silent-Link `.8xp` transfer to `tools/ti84emu/src/ti8xp.c`, authored `tools/z80-toolchain/examples/counter.asm` and `tools/z80-toolchain/verify-milestone-1.sh`, verified all 4 live TI-OS `2.55MP` checkpoints (`PASS`).

## Not yet specified
- Next core reference guides: hardware I/O ports quick reference, system hooks guide, and C compilation toolchain (`z88dk` / `sdcc`) targeting monochrome Z80
- Site architecture & `/perfect-docs-simon` alignment (plus verbatim TI PDF extracts vs. evolving curated docs policy)

## Out of scope
- TI-84+ CE (eZ80) emulator or primary toolchain (note key compatibility differences only)
- GUI-only interactive emulator workflows that cannot be driven headlessly from CLI/scripts
