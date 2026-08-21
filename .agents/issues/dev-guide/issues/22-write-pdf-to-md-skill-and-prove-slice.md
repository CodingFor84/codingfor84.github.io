# Write the PDF-to-Markdown skill and prove it on the SDK slice

Type: task
Status: resolved
Blocked by:

## Question

Turn the [ticket 01](../../site-content-expansion/issues/01-pdf-to-md-skill-shape.md) answer into files, then convert a hard slice of `sdk83pguide.pdf` so we know the process works.

Do not invent a second copy of the conversion rules. Follow the 01 answer — especially **Conversion rules (input to ticket 22)** — and the glossary in [`.agents/CONTEXT.md`](../../../CONTEXT.md). Every item on that list must land in the shared skill or in this repo’s project-specific PDF conversion rules. Do not drop a rule because the short summary is shorter.

### Write these files

1. **Shared skill** in the parent skills folder (next to grilling / domain-modeling), named so other projects and other models can use it. Steps + general rules only. Name poppler tools. Do not require this repo’s `scripts/pdf-*.sh`. The skill must **describe PDF-specific settings**: required fields, who writes them (the document-map pass), and when later steps must read them.
2. **Project-specific PDF conversion rules** in this repo. Fold in the useful bits from [`.agents/instructions/pdf-sdk83pguide-conversion.instructions.md`](../../../instructions/pdf-sdk83pguide-conversion.instructions.md), then retire that file. Pointer from `Agents.md`. Mark [`.agents/prompts/plan-sdk83pGuide.prompt.md`](../../../prompts/plan-sdk83pGuide.prompt.md) superseded.
3. **PDF-specific settings** + document map at `source-material/verbatim-extracts/sdk83pguide/settings.md` (one instance of the file the skill describes).

Use **PDF page number** and **PDF printed page number** (not “reader page”).

### How to run this ticket

Do **not** re-grill ticket 01. The spine is already locked: document map once → one real section (3–5 PDF pages) → script → checklist → human review → next section.

Work in three phases. Grill only if a phase turns up a real fork (for example which extract is primary: tagged structure vs `pdftotext -layout`).

1. **Research (short).** Tool facts (poppler modes, tagged PDFs, image/SVG extract). Fold known hiccups from the old sdk83pguide instructions into a handling list. Skim existing PDF→MD skills for ideas, not as the process. Write notes under `.agents/issues/site-content-expansion/research/` so the skill has something to cite. Do not convert pages in this phase.
2. **Thin skill.** Write the shared skill (steps + general rules + a description of PDF-specific settings), this repo’s project-specific PDF conversion rules, and the sdk83pguide settings file (document map). Keep the skill short enough to follow. Do not convert the whole proving slice yet.
3. **Iterate on the first section.** Convert the first 3–5 PDF pages of the proving slice. Stop for human review. Fix the skill (and the extras file) from what broke. Then continue section by section through 51–66, 114–122, and 142–146.

## Comments

- Approach locked (after 01): research → thin skill → iterate on the first proving section. Grill only on real tool/process forks, not a second full grilling ticket.
- Skill name: **pdf-to-markdown-high-quality** (not `pdf-to-markdown` — that name is already used by many other skills).
- Research notes: `.agents/issues/site-content-expansion/research/pdf-to-markdown-tools.md`. `sdk83pguide.pdf` is untagged, so no tagged-vs-layout fork.
- First proving file ready for review: `source-material/verbatim-extracts/sdk83pguide/deleting-variables.md` (PDF 51–52). Checklist beside it. Script: `PASS` (381 markdown words vs 524 layout words, ratio 0.73). Do not start Archiving until this file is accepted.
- Skill edits after first write: dropped every this-repo pointer; check script now lives in the skill folder (`scripts/check_extract.py`); no “published site page” assumption; after each section the agent prints a short summary and asks accept/change (use `ask_user_question` when that tool exists).
- Progress lives in `settings.md` (file, PDF pages, split-page cut, status). That is how a later session knows where to resume, including pages that hold two headings.
- Frontmatter is YAML: quote a whole value or none of it.
- Assembly indent is 4 spaces on the first pass (settings + skill). Notes are `::: info Note:`. Fences are `asm`.
- Next file written: `archiving-and-unarchiving.md` (PDF 52–57, split both ends).
- Archiving accepted. Next file written: `manipulation-routines.md` (PDF 57–58; heading at bottom of 57; stops before Resizing on 59).
- Manipulation Routines accepted. Next file written: `resizing-appvar-program-equation.md` (PDF 59–60).
- Resizing accepted. Next file written: `symbol-table-structure.md` (PDF 61–65). `content/temp.md` now includes each new extract for the VitePress `/temp` preview.
- Symbol Table Structure accepted. Preview images go in `content/temp/images/` (not published `content/images/`). Hook is `content/temp/index.md`. Next file written: `floating-point-stack.md` (PDF 66 only).
- FPS opening accepted. Next file written: `math-tables-tail.md` (PDF 114–116: Table 2.20 + Miscellaneous Math + Complex Math).
- Math tables tail accepted. Next file written: `other-math-functions.md` (PDF 117).
- Other Math Functions accepted. Next file written: `function-evaluation.md` (PDF 118–119).
- Function Evaluation accepted. Next file written: `temporary-variables.md` (PDF 120–122; Fig. 2.15 + Table 2.24).
- Temporary Variables accepted. Next file written: `loading-the-application.md` (PDF 142 tail only).
- Loading accepted (`<kbd>` for calculator keys). Next file written: `debugging-the-application.md` (PDF 143–146 until Signing).
- Debugging accepted. Proving slice **51–66**, **114–122**, **142–146** is converted, checked, and accepted.

### Prove it

Convert `source-material/others/sdk83pguide.pdf` at PDF page numbers **51–66**, **114–122**, and **142–146** into `source-material/verbatim-extracts/sdk83pguide/`.

Those ranges are several sections, not one sitting. One Markdown file per section. About 3–5 PDF pages per write. Keep lists, tables, and boxes that cross a page as one unit. No skeleton files.

For each section: script check → written checklist → stop for human review. These first sections are the accepted examples. Do not start the next section until the current one is accepted.

### Done when

- The three files above exist and do not duplicate each other
- The old instructions file is gone (or is a one-line pointer)
- The proving ranges are converted, checked, and accepted
- A short note in the ticket says what broke and what we changed in the skill

### Out of scope

- The rest of `sdk83pguide`, the Guidebooks, and sysroutines
- Changing live pages under `content/ti-84-asm/dev-guide/`
- Deciding how extracts get published (ticket [23](./23-verbatim-extract-publish-path.md))
- Fate of `scripts/pdf-*.sh` (ticket [21](./21-leftover-sdk-conversion-scripts.md))

## Answer

The three files exist and do not copy each other:

- Shared skill: `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md` (plus `scripts/check_extract.py`, `scripts/dump_table_grid.py`, and `scripts/crop_figure.py`)
- Project extras: `.agents/instructions/pdf-conversion.md`
- PDF settings: `source-material/verbatim-extracts/sdk83pguide/settings.md`

Old instructions file is a one-line pointer. Proving-slice extracts are under `source-material/verbatim-extracts/sdk83pguide/`, each accepted in `settings.md` progress.

### What broke, and what we changed

**Skill (general Markdown / PDF):**

- List children over-indented and became code blocks. Rule is **text column** (first word of the item), not “always 2” or “always 3” or “nested so indent more.” Figures that belong to an item use that same column.
- Layout line breaks are not table rows. Boxed tables come from SVG rules + XML (`dump_table_grid.py`). Soft wraps join with a space; `<br>` only for a hard break.
- Two blank lines between consecutive Markdown tables (many renderers join them otherwise).
- Code fences in a list: backticks at the item’s text column; opcodes relative to the fence.
- YAML: quote a whole frontmatter value, or quote none of it (`"foo" (bar)` is invalid).

**Project / this PDF only (not in the skill):**

- Hanging name|meaning → headerless `-|-`. One table per function; shared Inputs their own table; several values in one cell with `<br>`.
- Notes → `::: info Note:`. Fences `asm`, 4-space opcodes.
- Calculator keycap font extracts as `Œ` / `‘` → `<kbd>APPS</kbd>`, `<kbd>CLEAR</kbd>`, `<kbd>2</kbd>`.
- Preview hook: `content/temp/index.md` + images only in `content/temp/images/` (not published `content/images/`).

**Figures, after the proving slice:**

- Drawn diagrams are now cropped SVG (`scripts/crop_figure.py`). `pdftocairo -svg -x -y -W -H` still writes a letter-page canvas; the helper sets `-paperw/-paperh -nocenter` and paints a white rect so black ink works on a dark page.
- Debugger shots on PDF 142–143 were 528 px wide in the original Word embeds (empty canvas on the right), not an extract bug. Trimmed in place. p144/p145 were already tight.
