# Ticket 47: Publish & Polish Z80 CPU User Manual into `content/` (Cross-Links, Page-Number Removal & Clarity Pass)

- **Status:** ready-for-review
- **Type:** task
- **Priority:** medium
- **Review:** gate
- **Track:** agent-z80-toolchain
- **Created:** 2026-12-29

## Goal

After all 332 pages of `z80_cpu_user_manual.pdf` are converted verbatim under `source-material/verbatim-extracts/z80_cpu_user_manual/`, publish a live, curated version under `content/` that:

1. **Replaces `"See XYZ on page XX"` cross-references with live Markdown links** (removing stale printed page numbers, since the PDF itself hyperlinks many of them).
2. **Improves hard-to-follow Zilog tables and descriptions** in a clarity sweep (following `../.agents/skills/vitepress-docs/SKILL.md` and `../.agents/skills/perfect-docs-simon/SKILL.md`) while keeping the untouched verbatim originals preserved under `source-material/verbatim-extracts/z80_cpu_user_manual/`.
3. **Wires navigation & sidebar** in `content/.vitepress/sidebar.js` and verifies `npm run build` passes with zero dead links.

## Why Deferred Until Full Conversion Finishes

- Many `"See XYZ on page XX"` targets live in sections/instructions not yet converted; running one automated + verified cross-link sweep once all files and anchors exist avoids broken links and rework.
- Keeping `source-material/verbatim-extracts/z80_cpu_user_manual/` strictly verbatim preserves our untouched source reference, while `content/` is free to evolve for human readability and live hyperlinks.

## Acceptance Criteria

- [x] Full verbatim conversion of `z80_cpu_user_manual.pdf` (PDF 15–330) is complete.
- [x] All `"See ... on page ..."` references in the published `content/` copy are converted to verified internal Markdown links with page numbers removed.
- [x] Hard-to-follow tables and descriptions identified by CEO are clarified for readability without losing technical accuracy (see Ticket 57 for newcomer opcode-table guide + shared partial; 3 raster PNGs rebuilt as vector SVGs).
- [x] Sidebar links added in `content/.vitepress/sidebar.js` and `npm run build` passes with zero dead links.

## Changes made 2026-12-29

- **Model:** unknown
- **Why:** Publish the completed verbatim Z80 CPU User Manual into `content/ti-84-asm/z80-manual/` with crisp vector SVGs, live internal cross-links, VitePress navigation, and updated `AGENT-INDEX.md`.
- **Special things to note:**
  - Rebuilt the 3 remaining Rotate/Shift raster PNGs (`op-rla.png`, `op-rrc-m.png`, `op-rr-m.png`) as vector SVGs derived from their SVG twins (`op-rl-m.svg`, `op-rrca.svg`, `op-rra.svg`) with glyphs scaled by exact `'0'` glyph-height ratios and centered under each 8-bit box; `git rm`d the 3 PNGs and updated `source-material/.../instructions/{rla,rrc-m,rr-m}.md` and `settings.md`.
  - Preserved real technical phrases like *"Page 0 of memory"* and frontmatter `possibleTypos` notes verbatim while replacing all 37 prose printed-page cross-references with live internal links.
  - `settings.md` was intentionally excluded from `content/ti-84-asm/z80-manual/`.
- **Change outline:**
  - `source-material/verbatim-extracts/z80_cpu_user_manual/images/op-{rla,rrc-m,rr-m}.svg` (new); `op-{rla,rrc-m,rr-m}.png` (`git rm`).
  - `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/{rla,rrc-m,rr-m}.md` & `settings.md` (updated image references/note).
  - `content/ti-84-asm/z80-manual/` (published chapters, SVGs, 150 instruction cards + `instructions/index.md`, new `index.md`, 37 cross-links converted).
  - `content/.vitepress/sidebar.js` (added `/ti-84-asm/z80-manual/` with 11 collapsed instruction groups), `content/.vitepress/config.ts` (added `Z80 CPU Manual` nav item & `'**/_partials/**'` in `srcExclude`), `content/index.md` (added homepage feature card), `content/AGENT-INDEX.md` (flipped Pillar 1 to Available and added Quickstart + top 3 gotchas).

## Steps to verify

1. Run `python3 scripts/check_instruction_cards.py --check-index source-material/verbatim-extracts/z80_cpu_user_manual/instructions/` — expect `150 card(s): 0 error(s), 12 warning(s)`.
2. Run `npm run build` — expect exit code `0` with zero dead links.
3. Open `/ti-84-asm/z80-manual/`, `/ti-84-asm/z80-manual/instructions/rla`, `/ti-84-asm/z80-manual/instructions/rrc-m`, and `/ti-84-asm/z80-manual/instructions/rr-m` to confirm crisp SVG rendering and working internal links/sidebar.
4. Check `/AGENT-INDEX` to confirm Pillar 1 links to the published manual and the Quickstart commands match `tools/z80-toolchain/` and `tools/ti84emu/`.

## Verification brake

- **Pass 1 (`2026-12-29`, Subagent `c_d5a952d1944b89dd`, Model: `unknown`) — `FAIL`**: Caught non-existent CLI flag `--text-shadow` in `content/AGENT-INDEX.md:25` (real flag is `--screen-text`). Fixed `--text-shadow` → `--screen-text` and tightened `reading-opcode-tables.md:49` wording; dispatched Pass 2 fresh `/verify-simon`.
- **Pass 2 (`2026-12-29`, Subagent `c_e1905fbf1ea263dc`, Model: `unknown`) — `PASS`**: Verified `--screen-text` in `content/AGENT-INDEX.md` and built `dist/AGENT-INDEX.html` (0 `--text-shadow`), 0 remaining PNGs, XML-valid SVG parity for `op-{rla,rrc-m,rr-m}.svg`, `check_instruction_cards.py` (`150 cards, 0 errors, 12 expected warnings`), and `npm run build` (`33.66s`, exit `0`, 0 dead links, `_partials` excluded from `dist/`).

## Code improvement opportunities

- Pre-existing Zilog source typos noted in `source-material/verbatim-extracts/z80_cpu_user_manual/instructions/rrc-m.md` (`OE` vs `0E`) and `rr-m.md` (row `00001 r*` vs `00011 r*`) remain verbatim; a curated errata note or callout in `content/` could help readers.
- VitePress Sass deprecation warnings (`legacy-js-api`) appear during `npm run build` (pre-existing).

## Completion checklist (do not skip)

- [x] All acceptance criteria met
- [x] Independent `/verify-simon` `PASS` recorded
- [ ] CEO `"Approved"` received before merge
