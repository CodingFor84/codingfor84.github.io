# PDF conversion process notes (sdk83pguide run)

Notes from converting `sdk83pguide.pdf` (Chapters 1–4 + glossary, 2026-08-20). Accuracy was fine. Speed was not. Do not fold these into the skill or `pdf-conversion.md` until we pick items.

## What actually cost time

- **Full extract set on every tiny slice.** Each section paid `pdftotext`, `pdftohtml -xml`, `pdftoppm`, `dump_table_grid`, `pdfimages`, then a write, a checklist, and `check_extract`. A 1–2 page heading still took 5–10 minutes of agent time. Most of that was tooling and re-reading rules, not typing Markdown.
- **Two copies of every page.** Waiting room + live `content/`. Same body, extra frontmatter on live. Easy to drift (waiting-room H2 vs live H1 showed up).
- **Two progress books.** `settings.md` page-coverage *and* progress. Same facts twice. Subagents were banned from both, so the parent had to catch up after every batch.
- **Re-reading the whole rule stack.** Skill + repo `pdf-conversion.md` + `settings.md` + a long prompt, every subagent, every section. A lot of that text is the same.
- **Split-page `check_extract` FAILs.** The script counts the whole PDF page. The file only owns half. Agents then spent a turn proving the body was there. That is not a real fail.

## Conflicting or doubled instructions

- **Wait vs keep going.** The skill (and the last line of `pdf-conversion.md`) still say: after 2–3 accepted examples, do not start the next section until the human accepts. This run’s standing rule was: flag complete, keep converting, status stays `written`. Those two rules fight. The skill should have a “batch mode” once conventions are locked.
- **Who writes the sidebar.** `pdf-conversion.md` says add the `config.ts` row in the same write as the live page. Subagent briefs said *do not touch* `config.ts` (parent owns it, because two agents race). Result: sidebar rows got dropped until the parent remembered. That is the “forgotten sidebar” bug. Pick one owner and say it once.
- **Who writes `settings.md`.** Same split: skill says update progress after every write; briefs said skip `settings.md`. Coverage then lagged the files.
- **VitePress tables, list indent, hanging name|meaning, two blank lines between tables, assembly indent.** Written in the skill *and* in `pdf-conversion.md`. Agents had to read both. Keep the general rule in the skill. Repo file should only add what is special here (publish path, key map pointer, VitePress table rule if the skill does not already have it).
- **Key glyphs.** “Do not guess” is right. Once the human names a glyph, the map in `settings.md` is enough. Later agents should not re-ask.

## Subagents: worth it?

**Yes, for wall-clock, after conventions were locked** — two or three agents on *non-overlapping* 4–8 page slices beat one agent doing the book in series.

**No, as used on 1–2 page leftovers.** Briefing two agents for Miscellaneous Math (half a page) and Complex Math (two pages) cost more in prompt + extract overlap than it saved. PDF 115 was extracted twice.

What went well:

- Parallel Chapter 3 / Chapter 4 / glossary once the table and heading rules were stable.
- Parent-only `settings.md` and `config.ts` avoided merge fights.
- A short parent read of each live file caught real bugs (pdftotext wraps left as hard breaks, waiting-room heading levels, claiming a page with no body).

What went badly:

- **The same novel every time.** Each brief restated the skill path, VitePress table rule, frontmatter, key map, “don’t edit settings/config”, Windows PATH, `PYTHONIOENCODING`. That is repetition. One locked-conventions file (or “read settings.md + this 30-line brief”) would have been enough.
- **Subagents marked `accepted` or edited `config.ts` anyway.** The parent had to revert. “Don’t touch X” in a long prompt is weak.
- **Split pages across two agents** (114/115, 115/116) need a written cut in the brief. Without it they either overlap or leave a gap.
- **Parent still did a full pass.** Subagents did not remove review. They moved the slow part off the main thread.

## Recommendations (clear)

1. **Batch mode in the skill.** After 2 accepted sections on a PDF, stop asking after every heading. Convert until the next oddity or a real `check_extract` fail. Status stays `written`.
2. **Bigger slices.** Default 4–8 PDF pages or one H2/H3 cluster, not every H4 on its own. Only split when a cluster would go past ~8 pages or the heading is a natural stop.
3. **One owner for shared files.** Parent (or a single agent) writes `settings.md` and `config.ts` after each batch. Subagents never open those files. The live-page rule in `pdf-conversion.md` should say “parent adds the sidebar row when landing a batch”, not “same write as the Markdown”.
4. **One briefing pack for subagents.** A short locked-conventions page: publish paths, extra live YAML, heading flatten, table rule, key-map pointer, PATH, “do not edit settings/config”. Do not paste the whole skill into every prompt. Point at it.
5. **Write live first for this project.** Waiting room is useful before the first accept. After publish-on-write is locked, one canonical `content/` file is enough. If you still want a waiting-room copy, generate it from live, do not hand-maintain both.
6. **Teach `check_extract` about leftovers.** Pass the `until` / `from` heading, or accept a lower ratio when `pageCoverage` says split. Print `PASS (split leftover)` instead of `FAIL` so agents do not debug a known gap.
7. **Deduplicate rules.** Skill = how to extract. `pdf-conversion.md` = this repo’s publish path and VitePress extras. `settings.md` = this PDF’s map, oddities, key map, coverage. If a sentence appears in two of those, delete one.
8. **Use 2 parallel subagents, not 3, on long remaining ranges.** Third agent only when three chapters are still open. Never split a 1–2 page heading across agents.
9. **Put machine setup in `settings.md`.** Poppler PATH and `PYTHONIOENCODING=utf-8` once, not in every prompt.
10. **Keep the parent glance.** Two minutes on headings, tables, images, and the split cut is cheap. That is where quality stayed high. Do not skip it to go faster.

## Suggested first adoptions

Do these even if you ignore the rest:

- Batch mode (1) and bigger slices (2) — biggest speed win, little accuracy risk now.
- Sidebar/settings owner (3) — stops the forgotten menu rows.
- Split-aware `check_extract` (6) — stops fake fails.

Leave dual waiting-room copies and the full checklist until a second long PDF proves they still earn their keep.
