# Ticket 62: Polish, Publish Public C Guides, Private Research Docs & Central Agent C Index

- **Status:** `claimed`
- **Type:** `docs`
- **Review:** `gate`
- **Track:** `c-z80-toolchain`
- **Blocked by:** 58, 59, 60, 61

## Goal

Synthesize all empirical scratch findings from Tickets 58–61 using `/perfect-docs-simon`, `/docs-craft-simon`, and `/vitepress-docs`:
1. Publish human-friendly, zero-internal-notes public VitePress articles under `content/ti-84-c/` (wired into `content/.vitepress/sidebar.js`, `content/index.md`, and `content/AGENT-INDEX.md`).
2. Keep Gemini+VM-specific setup, `ti84emu` automation, and benchmark harness notes in private research docs under `research/c-z80/`.
3. Create a central internal C-programming index for Gemini agents (`research/c-z80/AGENT-C-INDEX.md`) hyperlinking both the public articles and the private research docs.
4. Pass `lint-docs.py` (exit `0`) and `npm run build` (`0` dead links), plus fresh `/verify-simon` audit.

## Changes made

- Added 6 public VitePress guides under `content/ti-84-c/` (`index.md`, `getting-started.md`, `compilers-and-libraries.md`, `size-benchmarks-and-hybrid.md`, `ram-management-and-safety.md`, `flash-apps-and-multipage.md`) with exact empirical figures from scratch docs 01a, 01b, 02, 03, and 04 and zero internal/VM notes.
- Wired C Programming into `content/.vitepress/config.ts`, `content/.vitepress/sidebar.js` (`/ti-84-c/`, `/AGENT-INDEX`, `/ti-84-asm/`), `content/index.md`, and `content/AGENT-INDEX.md`.
- Added 3 private Gemini+VM research docs under `research/c-z80/` (`AGENT-C-INDEX.md`, `vm-z88dk-setup-and-workflow.md`, `ti84emu-automated-debug-workflow.md`).
