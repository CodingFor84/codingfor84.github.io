# Getting Started with TI-84+ Assembly Guide

- **ID:** 52
- **Track:** `site-content-expansion`
- **Status:** open
- **Review:** batch
- **Created:** 2026-12-29

## Goal

Write a clear, beginner-friendly **"Getting Started with TI-84+ Assembly"** guide under `content/ti-84-asm/` that walks a human developer from zero to assembling, transferring, and running their first Z80 assembly program on a monochrome TI-84+ (both on an emulator and on a real calculator).

## Scope

1. **Tool setup**: Installing a modern Z80 assembler (`spasm-ng`), grabbing `ti83plus.inc`, and picking a desktop emulator (WabbitEmu / CEmu / TilEm2) plus our headless Linux CLI (`tools/ti84emu/`) where relevant.
2. **First program walkthrough**: Writing a minimal, working "Hello World" Z80 assembly program for TI-84+ RAM (`.8xp`), explaining the header, `.org $9D93`, `bcall(_ClrLCDFull)`, `bcall(_PutS)`, and returning cleanly to TI-OS.
3. **Compile & run**: Exact assemble command, running the `.8xp` in an emulator, and sending it to a physical TI-84+ via TI Connect / TiLP.
4. **Next steps**: Cross-link to the RAM vs. Flash guide, RAM map, Z80 instruction reference, and the TI-83 Plus Developer Guide.
5. **Style & VitePress rules**: Follow `../.agents/skills/vitepress-docs/SKILL.md` and `../.agents/skills/perfect-docs-simon/SKILL.md`, and wire the new page into `content/.vitepress/sidebar.js` and top-level/homepage navigation as appropriate.

## Acceptance Criteria

- [ ] Guide published under `content/ti-84-asm/` and wired into `content/.vitepress/sidebar.js`.
- [ ] Every example command and `.asm` snippet is tested with `spasm-ng` (and verified on `ti84emu` where practical) so there are zero broken instructions.
- [ ] Follows `vitepress-docs` and `perfect-docs-simon` guidelines (clear everyday language, runnable examples, clean cross-links).
- [ ] `npm run build` passes with zero broken links.

## Executive Summary + Action Steps

- **Summary**: Deferred human-facing onboarding guide requested by CEO (2026-12-29) so newcomers can set up modern TI-84+ Z80 tools and run their first program without digging through legacy 2000s toolchains.
- **Next steps**: Keep `Status: open` until the Z80 CPU User Manual conversion finishes; when ready to implement, scope exact target URL/sidebar placement and test the starter `.asm` with `spasm-ng` + `ti84emu`.
