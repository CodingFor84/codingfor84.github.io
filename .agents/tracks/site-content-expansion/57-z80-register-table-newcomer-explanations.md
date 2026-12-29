# Newcomer-Friendly Explanations for Z80 Register & Bit-Encoding Tables

- **ID:** 57
- **Track:** `site-content-expansion`
- **Status:** ready-for-review
- **Review:** batch
- **Created:** 2026-12-29

## Goal

Make the Z80 instruction pages under `content/` approachable for newcomers who find the compact opcode bit-pattern and register-encoding tables (`r`, `r'`, `dd`, `qq`, `ss`, `pp`, `rr`, `cc`, `b`, `n`, `nn`, `d`, `e`) baffling — without pasting a wall of repetitive explanation onto every single instruction page.

## Proposed Patterns (To Choose / Combine During Implementation)

1. **Shared VitePress `#include` inside a collapsible `::: details` box**: Write a small set of reusable snippet partials (e.g., `_partials/how-to-read-opcode-tables.md` or per-table-type partials for 8-bit registers `r`, 16-bit pairs `dd`/`qq`/`ss`, condition codes `cc`, and bit numbers `b`) included via VitePress's native `<!--@include: ...-->` syntax inside a collapsed `::: details How to read this table` container right beneath the table.
2. **Dedicated explainer article + short inline link**: Write one thorough, newcomer-friendly guide (*"How to Read Z80 Opcode & Register Encoding Tables"* — covering bit positions `7..0`, prefix bytes `CB`/`DD`/`ED`/`FD`, register bit codes, two's-complement displacements `d`/`e`, and M-cycles vs. T-states) and link to it cleanly from each instruction card (or from the bottom of the shared `::: details` box).
3. **VitePress & docs rules**: Keep `source-material/verbatim-extracts/z80_cpu_user_manual/` untouched; apply this only to the published living pages under `content/` (coordinating with Ticket 47's publish & clarity sweep), following `../.agents/skills/vitepress-docs/SKILL.md` and `../.agents/skills/perfect-docs-simon/SKILL.md`.

## Acceptance Criteria

- [x] Dedicated explainer article published under `content/` explaining Z80 opcode bit tables, register encodings (`r`, `dd`, `qq`, `ss`, `cc`), and timing columns in clear everyday language.
- [x] Lightweight, non-intrusive help hook (shared VitePress `<!--@include: ...-->` `::: details` box and/or short link to the explainer) wired into published Z80 instruction pages under `content/` without cluttering the cards for experienced readers.
- [x] `npm run build` passes with zero broken links.

## Changes made 2026-12-29

- **Model:** unknown
- **Why:** Help newcomers read Z80 opcode bit-box and register-encoding tables without cluttering all 150 published instruction cards.
- **Special things to note:**
  - Combined both patterns: a dedicated explainer guide (`reading-opcode-tables.md`) plus a single concise shared partial (`_partials/opcode-table-help.md`) included inside a collapsed `::: details How to read this opcode table` box right before `## Description` on all 150 instruction cards.
  - Added `'**/_partials/**'` to `srcExclude` in `content/.vitepress/config.ts` so VitePress does not emit the partial as a standalone page; verified in built HTML that `ld-r-r-prime.html` and `rrc-m.html` expand the include cleanly.
- **Change outline:**
  - `content/ti-84-asm/z80-manual/reading-opcode-tables.md` (new full guide with worked examples for `LD A, B`, `LD HL, 9D95h`, and `JR NZ, -5`).
  - `content/ti-84-asm/z80-manual/_partials/opcode-table-help.md` (new 8-line shared partial).
  - `content/ti-84-asm/z80-manual/instructions/*.md` (all 150 instruction cards wired; `index.md` untouched).
  - `content/.vitepress/config.ts` (`srcExclude` updated).

## Steps to verify

1. Open `/ti-84-asm/z80-manual/reading-opcode-tables` and verify all worked examples, tables, and links.
2. Open `/ti-84-asm/z80-manual/instructions/ld-r-r-prime` and `/ti-84-asm/z80-manual/instructions/rrc-m`, expand **"How to read this opcode table"**, and confirm the partial renders cleanly and links to the full guide.
3. Confirm `/ti-84-asm/z80-manual/_partials/opcode-table-help` is not emitted in `content/.vitepress/dist/`.

## Verification brake

- **Pass 2 (`2026-12-29`, Subagent `c_e1905fbf1ea263dc`, Model: `unknown`) — `PASS`**: Verified `reading-opcode-tables.md` wording update, `_partials/opcode-table-help.md` expansion across all 150 built instruction HTML files, `_partials` exclusion from `dist/`, and clean `npm run build` (`33.66s`, exit `0`, 0 dead links).

## Executive Summary + Action Steps

- **Summary**: Implemented alongside Ticket 47 with a full explainer guide plus collapsed shared partial wired into all 150 published instruction cards. Independently verified `PASS` (Pass 2 `c_e1905fbf1ea263dc`).
- **Next steps**: Bundled on `agent/t47-t57-publish-z80-manual` (`Review: gate` via Ticket 47); ready for CEO `"Approved"` to merge into `main`.
