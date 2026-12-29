# Ticket 62: Polish, Publish Public C Guides, Private Research Docs & Central Agent C Index

- **Status:** `open`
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
