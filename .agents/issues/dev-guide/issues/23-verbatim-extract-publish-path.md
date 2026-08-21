# How a verbatim extract becomes a site page

Type: grilling
Status: resolved
Blocked by:

## Question

Ticket [01](../../site-content-expansion/issues/01-pdf-to-md-skill-shape.md) put the only maintained Markdown copy of an official source PDF under `source-material/verbatim-extracts/`. **Publish** is still defined as: it appears in `content/` and shows up in the site nav.

SDK Ch1–2 already live in `content/ti-84-asm/dev-guide/`. Until we pick a path, those pages are a second copy.

How does a **verbatim extract** become a site page without two maintained books?

Decide:

1. **Stay put** — VitePress serves the extract folder, or `content/` only has a symlink. Change what **publish** means.
2. **Waiting room, then move** — when a chunk passes the **coverage + fidelity gate**, move it into `content/`. After the move, that is the only copy.
3. Something else you name.

Also decide what happens to the existing `content/ti-84-asm/dev-guide/` pages.

Do not invent a second copy of the conversion rules. Ticket 01 owns the skill shape. Ticket [22](./22-write-pdf-to-md-skill-and-prove-slice.md) writes the extract. This ticket only decides the publish path.

Use `/grilling` and `/domain-modeling`.

## Answer

**Waiting room, then move.** Convert in `source-material/verbatim-extracts/sdk83pguide/`. After a section is accepted for the live site, the page lives in `content/ti-84-asm/dev-guide/<chapter>/`. That published page is the only maintained copy. It stays a **verbatim extract** — not a curated rewrite.

Also locked with this ticket (2026-08-20 grilling):

- Scope: Chapters 1–4 + glossary. Character fonts deferred ([24](./24-sdk83pguide-character-fonts.md)).
- Delete the old early `content/ti-84-asm/dev-guide/` conversion before publishing new pages. No placeholder hub; Assembly nav points at the first published page until Chapter 1 exists.
- One folder per chapter; images beside the pages. One sidebar link per markdown file, grouped by chapter.
- Split: about 1–5 PDF pages (stay under 8), usually H2/H3.
- Move the 7 complete proving-slice files first; redo truncated headings from scratch when their range is converted.
- Live-page frontmatter: extract fields plus `title`, `breadcrumb`, `chapterNumber`. Page H1 is the section title.

## Comments

- Glossary: **waiting room**, **publish**, **verbatim extract** — see [`.agents/CONTEXT.md`](../../../CONTEXT.md).
