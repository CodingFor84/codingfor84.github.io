# Newcomer-Friendly Explanations for Z80 Register & Bit-Encoding Tables

- **ID:** 57
- **Track:** `site-content-expansion`
- **Status:** open
- **Review:** batch
- **Created:** 2026-12-29

## Goal

Make the Z80 instruction pages under `content/` approachable for newcomers who find the compact opcode bit-pattern and register-encoding tables (`r`, `r'`, `dd`, `qq`, `ss`, `pp`, `rr`, `cc`, `b`, `n`, `nn`, `d`, `e`) baffling — without pasting a wall of repetitive explanation onto every single instruction page.

## Proposed Patterns (To Choose / Combine During Implementation)

1. **Shared VitePress `#include` inside a collapsible `::: details` box**: Write a small set of reusable snippet partials (e.g., `_partials/how-to-read-opcode-tables.md` or per-table-type partials for 8-bit registers `r`, 16-bit pairs `dd`/`qq`/`ss`, condition codes `cc`, and bit numbers `b`) included via VitePress's native `<!--@include: ...-->` syntax inside a collapsed `::: details How to read this table` container right beneath the table.
2. **Dedicated explainer article + short inline link**: Write one thorough, newcomer-friendly guide (*"How to Read Z80 Opcode & Register Encoding Tables"* — covering bit positions `7..0`, prefix bytes `CB`/`DD`/`ED`/`FD`, register bit codes, two's-complement displacements `d`/`e`, and M-cycles vs. T-states) and link to it cleanly from each instruction card (or from the bottom of the shared `::: details` box).
3. **VitePress & docs rules**: Keep `source-material/verbatim-extracts/z80_cpu_user_manual/` untouched; apply this only to the published living pages under `content/` (coordinating with Ticket 47's publish & clarity sweep), following `../.agents/skills/vitepress-docs/SKILL.md` and `../.agents/skills/perfect-docs-simon/SKILL.md`.

## Acceptance Criteria

- [ ] Dedicated explainer article published under `content/` explaining Z80 opcode bit tables, register encodings (`r`, `dd`, `qq`, `ss`, `cc`), and timing columns in clear everyday language.
- [ ] Lightweight, non-intrusive help hook (shared VitePress `<!--@include: ...-->` `::: details` box and/or short link to the explainer) wired into published Z80 instruction pages under `content/` without cluttering the cards for experienced readers.
- [ ] `npm run build` passes with zero broken links.

## Executive Summary + Action Steps

- **Summary**: Deferred UX ticket requested by CEO (2026-12-29) so newcomers aren't lost when reading Z80 instruction register/opcode tables, while keeping individual instruction cards concise.
- **Next steps**: Keep `Status: open` until the Z80 manual is published into `content/` (Ticket 47); confirm with CEO whether to combine a short `<!--@include: ...-->` `::: details` box with a link to the full explainer article.
