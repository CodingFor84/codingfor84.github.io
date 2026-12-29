# Incorporate "Learn TI-83 Plus Assembly In 28 Days" (Modernized Pass)

- **ID:** 53
- **Track:** `site-content-expansion`
- **Status:** open
- **Review:** gate
- **Created:** 2026-12-29

## Goal

Evaluate and incorporate **"Learn TI-83 Plus Assembly In 28 Days"** (originally by Sean "Sigma" McLaughlin) into the reference guide, followed by a thorough cleanup-and-modernization pass that updates obsolete early-2000s tooling, assembler syntax, and workflows while preserving the tutorial's strong foundational explanations.

## Version & Source Notes (Initial Check 2026-12-29)

- **v3.0 (Modern community revision by Peter Marheine)**: Hosted at `https://taricorp.gitlab.io/83pa28d/` (source on GitLab; updates parts of v2.0 for newer tooling/HTML).
- **v2.0 (Classic 2004 release by Sean "Sigma" McLaughlin)**: Archived on ticalc.org (`https://www.ticalc.org/pub/text/z80/`, `83pa28d.zip`).
- **License gate (REQUIRED before committing any source text)**: Verify the exact license / redistribution terms of v3.0 (and original v2.0) against our licensing posture in `.agents/overseer/goals.md` and `.agents/tracks/site-content-expansion/07-licensing-attribution-playbook.md`. If redistribution/derivative works are permitted, archive the untouched source under `source-material/archives/` and adapt into `content/`; if restricted, pivot to an original tutorial inspired by the topic outline or link out with credit.

## Planned Phases

1. **License & version audit**: Confirm the latest version (v3.0 vs. any newer forks) and verify license/attribution requirements.
2. **Import / baseline conversion**: Convert the approved source into clean Markdown (preserving original attribution) under `source-material/` or `content/`.
3. **Modernization & cleanup pass**:
   - Replace obsolete assemblers (`TASM`, `DevPac8X`, DOS batch scripts) with modern `spasm-ng` / `ti83plus.inc` commands and syntax.
   - Update emulator & transfer instructions (e.g., WabbitEmu / TilEm2 / TI Connect CE / TiLP instead of Virtual TI / old GraphLink).
   - Cross-link lessons directly to our Z80 instruction cards, RAM map, TI-OS system routines, and the Getting Started guide (Ticket 52).
   - Align prose and formatting with `../.agents/skills/vitepress-docs/SKILL.md` and `../.agents/skills/perfect-docs-simon/SKILL.md`.
   - Flag any TI-84+ vs. TI-83+ differences cleanly.

## Acceptance Criteria

- [ ] Latest version and license/redistribution terms verified and documented before committing source text.
- [ ] Approved tutorial content integrated into `content/` with proper author attribution and wired into `content/.vitepress/sidebar.js`.
- [ ] Obsolete assembler directives, tools, and broken references updated to modern monochrome TI-84+ workflows (`spasm-ng` + `ti83plus.inc`).
- [ ] Code examples spot-checked/assembled with `spasm-ng` to confirm they compile cleanly.
- [ ] `npm run build` passes with zero broken links.

## Executive Summary + Action Steps

- **Summary**: Deferred content-expansion ticket requested by CEO (2026-12-29) to bring one of the classic TI-83+/84+ assembly tutorials into the site and modernize its outdated assembler commands and tooling.
- **Next steps**: Keep `Status: open` (`Review: gate` for the licensing & integration approach). When prioritized, run the license/version audit first and confirm the import vs. rewrite path with CEO before converting pages.
