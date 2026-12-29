# Ticket 47: Publish & Polish Z80 CPU User Manual into `content/` (Cross-Links, Page-Number Removal & Clarity Pass)

- **Status:** open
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

- [ ] Full verbatim conversion of `z80_cpu_user_manual.pdf` (PDF 15–330) is complete.
- [ ] All `"See ... on page ..."` references in the published `content/` copy are converted to verified internal Markdown links with page numbers removed.
- [ ] Hard-to-follow tables and descriptions identified by CEO are clarified for readability without losing technical accuracy.
- [ ] Sidebar links added in `content/.vitepress/sidebar.js` and `npm run build` passes with zero dead links.

## Completion checklist (do not skip)

- [ ] All acceptance criteria met
- [ ] Independent `/verify-simon` `PASS` recorded
- [ ] CEO `"Approved"` received before merge
