# Ticket 62: Polish, Publish Public C Guides, Private Research Docs & Central Agent C Index

- **Status:** `ready-for-review`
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

## Steps to verify

1. Run `python3 ../\.agents/skills/docs-craft-simon/scripts/lint-docs.py content/ti-84-c/*.md research/c-z80/*.md` (expect exit `0`).
2. Run `npm run build` (expect exit `0`, `0` dead links).
3. Review the 6 public guides under `content/ti-84-c/` and confirm zero internal workflow notes or VM paths appear on published pages.
4. Review `research/c-z80/AGENT-C-INDEX.md` and confirm all 13 relative links resolve to existing public, private, and scratch files.

## Verification brake

- **2026-12-29 — Fresh `/verify-simon` PASS** (`Subagent ID: c_4a3422f6a659b226`, `Model: unknown`, audited `26697aff..93ac6cd1`):
  - `lint-docs.py` exited `0` with zero warnings across all 9 new Markdown files.
  - `npm run build` exited `0` (`50.38s`, `0` dead links).
  - Zero internal/production note leaks in `content/ti-84-c/`.
  - All key empirical figures spot-checked against `.agents/tracks/c-z80-toolchain/scratch/*.md` (exact match).
  - All `13/13` relative links in `research/c-z80/AGENT-C-INDEX.md` verified on disk.

## Code improvement opportunities

- Add a direct download/repo link for `ti84emu` and a brief note on creating `home.sav` first in `content/ti-84-c/getting-started.md`.
- Number the new C Programming row (`11`) in `content/AGENT-INDEX.md` to match rows `1`–`10`.

## Completion checklist (do not skip)

- [x] All 6 public guides written under `content/ti-84-c/` and wired into VitePress nav, sidebar, homepage, and `content/AGENT-INDEX.md`.
- [x] Private Gemini+VM research docs written under `research/c-z80/` and linked from `research/c-z80/AGENT-C-INDEX.md`.
- [x] `lint-docs.py` (exit `0`) and `npm run build` (`0` dead links) passed.
- [x] Independent fresh `/verify-simon` audit passed (`c_4a3422f6a659b226`).
