# Decide what the PDF-to-Markdown skill should look like

Type: grilling
Status: resolved
Blocked by:

## Question

Agents keep losing formatting when they convert PDFs. Then we spend a lot of time cleaning up.

What should this skill be, so later sessions can convert pages without that mess?

Decide:

1. **What we build**
   - A skill (`SKILL.md` with steps)
   - More detail in `.agents/instructions`
   - A thin skill that just calls better extract tools
   - Or some mix of these

2. **How wide it is**
   - Only for `sdk83pguide`
   - Or one shared process that can also handle other PDFs later (`83psysroutines`, and more), with a small settings file per PDF

3. **How we check the result**
   - Saved example pages we compare against
   - A checklist every conversion must pass
   - Scripts only
   - Or a human looks at the page

4. **What happens to the files we already have**
   - `.agents/instructions/pdf-sdk83pguide-conversion.instructions.md`
   - `scripts/pdf-*.sh`
   - We should not keep two copies of the same rules

5. **When is it good enough?**
   - What has to work before we convert large batches of pages?

Use `/grilling` and `/domain-modeling`. This is the first real task after planning. The answer feeds Phase 0/1 of the roadmap.

## Comments

- Rewrote this ticket into plain English so it can be the sample for the write-plain-english skill. The decisions above are the same as before.
- Round 1: one maintained Markdown copy, under `source-material/`. General skill plus thin extra rules for this repo. Keep **faithful conversion** for the site gate; call the word-for-word work a **verbatim extract**.
- Round 2: do not decide **publish** in this ticket (existing `content/` pages stay; two copies of SDK Ch1–2 until a later ticket). First version is good enough after a hard slice of `sdk83pguide`, not the whole official pile. General skill lives in the shared skills folder; this repo keeps a pointer.
- Round 3: names are **project-specific PDF conversion rules** and **PDF-specific settings**. File set is the shared skill plus this repo’s extras; retire the old instructions (do not keep a second rulebook). Work by section, about 3–5 reader pages, and keep split lists/tables/boxes whole. Check is script → rigorous checklist → human review or tweaks → that chunk becomes the example for later work.
- Round 4: ticket 01 ends when the decisions are written; a follow-up task writes the files and proves the hard slice. Extracts + settings live at `source-material/verbatim-extracts/sdk83pguide/`; project-specific rules replace the old instructions file. Human looks at every section until 2–3 different examples exist, then only on flags. Rule split accepted (general skill / project-specific rules / PDF-specific settings).
- Round 5: one document map per PDF, then one real write per section. No whole-book headings pass. No skeleton files.
- Glossary: most PDF process words stay in the skill. CONTEXT.md gets a small **PDF conversion** subsection only for terms that are easy to mix up. File-name terms removed from the glossary. **Document map** and **accepted example** stay in the skill. Subsection terms: **verbatim extract**, **PDF page number**, **PDF printed page number**.
- Proving slice (`sdk83pguide.pdf`, PDF page numbers): 51–66, 114–122, and 142–146. Mix of tables, code, bullets, and diagrams. Work as several 3–5 page sections, not one sitting.
- The full conversion-rules list from the grilling notes is now in the Answer (it was not stored anywhere after the prompt file moved to `temp/`). Ticket 22 must implement that list.

## Answer

A **general PDF-to-Markdown skill** plus thin extras in this repo. Later sessions convert into a **verbatim extract** under `source-material/`. They do not write live site pages in this pass.

### What we build

- A shared `SKILL.md` (steps + the general rules). It must work for other projects and other models. It names common tools (poppler: `pdftotext`, `pdfinfo`, `pdftoppm`, `pdfimages`). It does not require this repo’s wrappers.
- **Project-specific PDF conversion rules** in this repo: VitePress `:::note` / `:::warning`, TI names in backticks, never “see the source PDF”, this repo’s folders. These replace [`.agents/instructions/pdf-sdk83pguide-conversion.instructions.md`](../../../instructions/pdf-sdk83pguide-conversion.instructions.md). Do not keep both.
- **PDF-specific settings** for each PDF: path, output folder, document map (page count, tagged or not, TOC, PDF page number ↔ PDF printed page number), default code language, known oddities. The **shared skill must describe this file** — what fields it has, who writes them (the document-map pass), and when the agent must read them. The sdk83pguide `settings.md` is one instance, not the only place that knowledge lives.
- A pointer in `Agents.md`. No second copy of the rules.

Scripts (`scripts/pdf-*.sh`) stay ticket [21](../../dev-guide/issues/21-leftover-sdk-conversion-scripts.md). The skill can say “use project wrappers if they exist.”

### How wide

- The skill is for documentation PDFs in general, not only `sdk83pguide`.
- First version is good enough after it works on the proving slice below. Guidebooks wait. `83psysroutines` stays on the `.txt` + generator path unless we add that PDF later.

### Where files live

- Verbatim extract: `source-material/verbatim-extracts/sdk83pguide/` (images beside it). One Markdown file per section.
- PDF-specific settings: `source-material/verbatim-extracts/sdk83pguide/settings.md`.
- Do not dump new work into `source-material/others/`.
- **Publish** (how an extract becomes a `content/` site page) is not decided here. Existing `content/ti-84-asm/dev-guide/` pages stay as they are. That means two copies of SDK Ch1–2 until ticket [23](../../dev-guide/issues/23-verbatim-extract-publish-path.md).

### How we convert

- Once per PDF: write the document map into the PDF-specific settings. No Markdown pages yet. No skeleton files. No whole-book headings pass.
- Then work by real section, about 3–5 **PDF page numbers** per sitting. If a list, table, or box crosses the edge, pull the extra page and keep that unit whole.
- One real write per section (words, lists, tables, figures, boxes). Then the check. Never save an empty outline and call it done.

### How we check

1. A short script for obvious things (approx word count, key phrases present, empty headings, leftover “see the source”).
2. The agent completes a written checklist (headings match, lists still nested, tables joined, headers/footers gone, and the rest of the rules).
3. A human reviews, gives feedback, or edits the file.
4. That section becomes an **accepted example** for later work.

Human looks at every section until 2–3 different accepted examples exist, then only when the script or checklist fails, or the agent hits an anomaly. If the agent is stuck, it stops before guessing. It does not start the next section until the current check is done.

### Conversion rules (input to ticket 22)

These are the grilling notes, filed here so they are not only in a prompt. Ticket [22](../../dev-guide/issues/22-write-pdf-to-md-skill-and-prove-slice.md) must implement this list. Do not drop an item because the short “rule split” above was shorter.

“PDF page numbers” here means **PDF page number** in the glossary (the reader number), not **PDF printed page number**.

#### General skill

- When tracking pages, always use PDF page numbers, not printed page numbers. The only exception is when updating references in the text (for example “See page 14 for how to…”), which needs a map of PDF page numbers to printed page numbers.
- Word-for-word accuracy. No rephrasing unless you are 90% sure it is a typo.
- If the PDF is tagged, use that structure to reproduce the text. Otherwise use other methods.
- Do not extract text only. That misses formatting, images, formulas, and the rest.
- Strip headers and footers.
- Heading levels must match the original, as close as you can tell.
- Convert bold, italic, and monospace accurately.
- Strip other styling (color, size, font) unless it has meaning in the text.
- Convert bullet points accurately, including nesting several layers deep, including when a list crosses a page.
- Keep paragraph breaks as in the original (this can be hard to detect — flag when unsure).
- Markdown cannot indent headings or paragraphs. Do not indent them. Paragraphs get no leading spaces unless the spaces mean something (for example assembly).
- Keep context across pages: a bullet, paragraph, table, or code block that splits across pages is still one unit.
- Convert code blocks accurately. Put the language after the opening fence. Keep indent as close as the original. Strip leftover leading spaces unless they mean something (in assembly, column 1 is different from indented).
- Convert tables accurately.
  - Simple tables (no spanning cells) → Markdown tables.
  - Tables that span pages → one final table.
  - No header row → ask: headerless Markdown, add a header, or HTML.
  - Complex tables (colspan, rowspan, bullets or paragraphs in a cell) → HTML, unless you think a simple Markdown table loses nothing — then ask.
- Multi-column → one column, left column first, then right. If the order looks wrong, flag for review.
- Do not put the table of contents in the final Markdown. It may be kept as metadata (titles, heading levels, page numbers). It must stay faithful. If the TOC spans pages, combine it.
- Do not put a back-of-book page index in the final Markdown.
- Keep hyperlinks pointed at their original targets. If text is blue and underlined but is not a link, flag it.
- Math → LaTeX if you can, otherwise an image.
- Vector diagrams → SVG if you can, otherwise an image. Convert only the diagram, not the rest of the page.
- Raster images: extract as they are (no extra compression if already JPG/PNG), original resolution, into a separate folder. Convert to PNG if they are some other form. Link from the Markdown with a relative path.
  - Strip purely decorative images (page or table borders) unless they are part of a real diagram.
- Boxed notes that split across pages are one box.
- Flag noteworthy issues before going on to the next step or page, and confirm how to handle them.
- Leave in-text page references (“See page 14…”) as they are on the first pass. Flag them for later update.
- Image-only PDFs (scans): flag as image-based and skip. Images inside an otherwise text PDF are extracted as above.

#### Project-specific PDF conversion rules

- Wrap code labels, memory addresses, and variable/function names in backticks.
- Boxed text (notes, warnings, tips) → VitePress admonitions (`:::note`, `:::warning`, …), with a custom title if needed.
- Never summarize with “see the source PDF” (lesson from the old instructions).
- This repo’s folders (verbatim extract path, image folder).

#### PDF-specific settings

- Path to the PDF, output folder, document map, tagged or not, default code language, known oddities.
- The skill itself must include a description of this file (fields + when to write/read it). Do not leave that only in this ticket or only in the sdk83pguide instance.

Process words (document map, accepted example, those two file names) live in the skill. The site glossary only keeps the PDF terms that are easy to mix up: **verbatim extract**, **PDF page number**, **PDF printed page number**. See [`.agents/CONTEXT.md`](../../../CONTEXT.md).

### When it is good enough

Write the files above, then prove them on `sdk83pguide.pdf` at **PDF page numbers 51–66, 114–122, and 142–146** (tables, code, bullets, diagrams). Split those ranges into 3–5 page sections. Do not convert the rest of the book on that ticket.

Follow-up: [22](../../dev-guide/issues/22-write-pdf-to-md-skill-and-prove-slice.md).
