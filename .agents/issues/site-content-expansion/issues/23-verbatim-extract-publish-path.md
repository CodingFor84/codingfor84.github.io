# How a verbatim extract becomes a site page

Type: grilling
Status: open
Blocked by:

## Question

Ticket [01](./01-pdf-to-md-skill-shape.md) put the only maintained Markdown copy of an official source PDF under `source-material/verbatim-extracts/`. **Publish** is still defined as: it appears in `content/` and shows up in the site nav.

SDK Ch1–2 already live in `content/ti-84-asm/dev-guide/`. Until we pick a path, those pages are a second copy.

How does a **verbatim extract** become a site page without two maintained books?

Decide:

1. **Stay put** — VitePress serves the extract folder, or `content/` only has a symlink. Change what **publish** means.
2. **Waiting room, then move** — when a chunk passes the **coverage + fidelity gate**, move it into `content/`. After the move, that is the only copy.
3. Something else you name.

Also decide what happens to the existing `content/ti-84-asm/dev-guide/` pages.

Do not invent a second copy of the conversion rules. Ticket 01 owns the skill shape. Ticket [22](./22-write-pdf-to-md-skill-and-prove-slice.md) writes the extract. This ticket only decides the publish path.

Use `/grilling` and `/domain-modeling`.
