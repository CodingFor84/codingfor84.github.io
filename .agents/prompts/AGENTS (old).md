# AI Agent Instructions

This repository is a VitePress documentation website for Texas Instruments TI-84+ calculator programming.

## General guidelines

- **KNOW YOUR LIMITATIONS**
    - If you are asked to do something that is outside your capabilities, explain why and suggest a workaround.
    - If you cannot read or view something the way a human would (e.g. a PDF page, webpage, image, video, interactive element, complex table etc.), explain the limitations and suggest how to proceed (e.g. ask for text extraction, a description of the image, or a simplified table).
    - If you are unsure about something, ask for clarification before proceeding.
- Be concise. Responses are billed per token, so avoid unnecessary verbosity as long as you're clear.

## What this project is

- A static documentation site built with VitePress.
- Content is written in Markdown under `content/`.
- The site is a coding reference for the Texas TI-84+ calculator, including system OS routines, TI-BASIC, and TI-OS system behavior.

## OS

- When running console commands and writing shell scripts, if the current environment is Windows, do NOT use Bash. Use Python, Node, Powershell, or Windows Command Prompt syntax as appropriate. 
- Pay close attention to escaping and quoting rules for these environments. AI LLMs can be prone to generating Bash syntax by default, or create errors due to not following Windows escaping rules.

## Key files and directories

- `package.json` - contains development scripts and dependencies.
- `content/` - all site pages and the VitePress app content.
- `content/index.md` - home page.
- `content/.vitepress/config.ts` - VitePress site configuration.
- `content/.vitepress/theme/` - theme customizations.
- `content/ti-basic/`, `content/tios-system/`, `content/ti-84-asm/` - main topical sections for calculator programming.
- `source-material/` - converted reference text that can be used for source verification.

## TI-OS Routine Generation Workflow

(This was used for initial generation of TI-OS routine reference pages which have since been manually edited for formatting and readability. Future updates may need manual editing or regeneration depending on the nature of the update.)

- The current authoritative TI-OS routine generator is `generate_routine_docs_v3.py`.
- The source input for this pipeline is `source-material/83psysroutines.txt`.
- Generation is two-stage:
	1. Raw export stage writes exact per-routine text files to `source-material/tios-system-raw/`.
	2. Markdown stage converts raw files to `content/tios-system/*.md`.
- Raw export is intended to preserve source content exactly (no normalization or text cleanup in raw files).
- Markdown conversion may normalize problematic conversion artifacts for readability.

### Regeneration rules

- Keep links out of fenced code blocks.
- Do not overwrite these manually maintained files in `content/tios-system/`:
	- `index.md`

### Routine doc generation command

- Run from repo root:
	- `python generate_routine_docs_v3.py`

## Agent guidance

- If any instruction is unclear, conflicting, confusing, or there multiple ways to interpret something, ask for clarification before proceeding. If possible, use the `askQuestions` tool to do this.
- Focus on editing Markdown content and VitePress configuration, not on building a separate application.
- Preserve the existing site structure and navigation conventions in `content/.vitepress/config.ts`.
- When adding new pages, keep them under the appropriate section directory and update sidebar/navigation items if needed.
- Use `markdown-it-multimd-table` and the existing custom icon plugins where appropriate; do not replace them without confirming the effect on site rendering.
- The `markdown-it-multimd-table` plugin is used for enhanced table formatting, such as headerless tables and cell merging with `||` syntax. Use this syntax for tables that require it.
- Avoid changing the original `source-material/` files unless the user specifically asks to update reference text conversions.
- For PDF-to-Markdown conversion work, preserve the source page order, indentation, list nesting, and note/callout structure from the PDF renderings; do not flatten those into generic prose during the first pass.
- Keep fenced assembly/code examples raw. Do not add inline Markdown formatting inside a fenced code block.

## Notes

- There is no existing `.agents/copilot-instructions.md`; this file is the primary source of AI guidance for this repository.
- The site is configured for AU English (`lang: 'en-AU'`) and uses `dark` appearance by default.

## PDF Conversion (sdk83pguide.pdf) Learnings, Common Issues & Workarounds

When converting pages from source-material/others/sdk83pguide.pdf (188 pages) to content/ti-84-asm/dev-guide/... MD:

**PDF Page Numbering**
- User feedback quotes "PDF page numbers" as shown in a PDF reader (1-based, cover ~p1, TOC spans ~p3-10, Ch1 content starts ~p11-12, Ch2 Architecture embedded-p3 ~ reader p13).
- Embedded headers (e.g. "7" on Ch2 p7) differ from reader pages. Always confirm with `pdftotext -f N -l N -layout` for the quoted reader page N. Note both in sourcePages frontmatter if helpful (e.g. "reader 17 / embedded 7").

**Extraction Approach (using poppler, now available)**
- Primary for text/layout: `pdftotext -f <reader-page> -l <reader-page> -layout "source-material/others/sdk83pguide.pdf" -` (or to temp file). This gives the closest to visual render for prose, lists, code, tables.
- The pre-existing layout TXT in source-material/others/ is useful for TOC/structure/keyword search but unreliable for code blocks (alignment bleed, stray ;/. comments, column mangling) and continued tables — always cross-verify against specific -f/-l pages or full visual.
- For images/diagrams (early Figs are often text/vector, not embedded bitmaps): `pdftoppm -png -f N -l N -r 150 "..." content/ti-84-asm/dev-guide/images/fig-2-1-foo` (produces ...-0NN.png). Use `pdfimages -png ...` for later embedded ones. Store in `content/ti-84-asm/dev-guide/images/`. Embed from sub-MD pages with relative like `../images/xxx.png` (or site-absolute `/ti-84-asm/dev-guide/images/...`).
- Indexing tip: Run `pdfinfo` for page count; to build a quick map, a small python helper looping pdftotext -f p -l p + grep for key phrases (e.g. "Fig. 2.1", "Table 2.8", "Free RAM") + first 200 chars. Store a `source-material/others/sdk83p-page-map.txt` or update this section if pages shift. For large batches, extract TOC first (`pdftotext -f 3 -l 10`), then target by embedded/reader.
- Always preserve source page order, exact indentation, list nesting (including content under bullets), and callout structure from the render. Do not flatten.

**Common Issues & Fixes (from 2026 feedback round)**
- Flags table (Table 2.1) missing continued rows on "p16" (asm_Flag1_0..7, asm_Flag2_*, asm_Flag3_* + Comment 2). Append to the MD table (with "See Comment 2"), add the comment after. Continued tables often repeat header + " (continued)".
- Code blocks: extraneous blank lines (from ; or labels in layout), incorrect content (archive example had wrong commented lines/order vs render), . placeholders. Clean to match pdftotext -layout or render exactly (use ; lines for structure/separators as in PDF, minimal \n inside fence, logical indent for ... on one line e.g. "            ..."). Replace stray "." lines with "            ..." .
- Bullet/list nesting: sub-content ("The carry flag is set...", "DE register = ...", examples, notes) appears at top level instead of indented under parent - item. In MD: indent 2 spaces (or 4) the sub-paras/subs under the list item. Sub-bullets as "  - foo". Check every "Is the ...", "Does the ...", "Accessing..." etc.
- Boxed notes/warnings: must be `::: info Note ... :::` or `::: warning ... :::` (not plain "Note:" or **Note**). Convert every bordered one.
- Headerless tables: encouraged for important short defs (e.g. `Rcl_StatVar` | desc ) using -|- syntax for scannability. Use where it improves over normal table (per multimd plugin).
- Tables in general: reconstruct wrapped/continued as one MD table. For complex visual (byte maps, Flash layout): mix MD table + preformatted block + image embed.
- Dupe/missing in splits: when sourcePages overlap (e.g. 11-19 vs 13-22), consolidate details (flags/OP/safe) into one page; cross-ref from overview pages.
- Images: early figs not bitmaps → pdftoppm page renders work as visual anchor (even if includes text; caption "see diagram"). Link relatively.
  - **Never embed full pages** (headers/footers/duplicate text). Always crop to diagram area.
  - Re-render at 200 DPI: `pdftoppm -png -f N -l N -r 200 ... fig-foo-hires`
  - Crop with sips (macOS): `sips --cropOffset 160 80 --cropToHeightWidth 1750 1520 hires.png --out fig-foo.png` (tune per figure; ~7-10% top + bottom + sides). Move fulls to `full-pages/`.
  - For true bitmaps (p66+): `pdfimages -png -j pdf ...`
  - Clean names `fig-2-5-xxx.png`; see `images/README.md` for details + rationale (used on 2.1/2.5). Update README + this list for new figures.
- Other: update sourcePages, indexes, and this learnings list after each batch. For Ch1 (short): single MD with conventions/purpose/structure from its 1-2 pages.

**Abbreviation / "See the source" skips (user feedback round 2026-04)**
- Never summarize tables (e.g. 2.11/2.12 archive formats, 2.17-2.23 math routines, 2.25 lang table), code examples, or multi-para sections with "(See the source PDF...)" or "see tables in the source". The goal is a complete MD conversion; users should not need the PDF for core info.
- Root causes seen: long dense sections (math tables), diagram-heavy (app flows), or when writer fell back to high-level after initial extract. Always do targeted `pdf-find.sh "Table 2.11"` then `pdf-extract.sh -f <reader-p> -l <reader-p> --mode layout`, paste the full verbatim prose + reconstruct tables as | MD (or pre+caption for byte diagrams), and the exact asm after.
- For math-utilities (dense Table 2.17+): converted all listed routines to clean MD tables with captions; kept "See the System Routine Documentation" only where the *original source* uses that phrase.
- For app entry/exit (Put Away Code on reader ~130 despite TOC 120): use pdf-find to get real reader page for the body text; include the AppPutAway asm verbatim + notes.
- Always run `./scripts/md-search.sh "See the source"` (and variants) + `./scripts/md-search.sh "Table 2\."` after a batch and before declaring done. Cross-check lengths vs PDF section.
- Page/TOC drift: TOC "p102" for math may map to reader p112+ for actual body text; always verify with pdf-find + extract on the number that actually contains the string. Document the mapping in the page's sourcePages frontmatter comment if it helps future agents ("TOC 102 / reader body ~112").

**Math / dense tables handling**
- Prefer full MD tables (header | Routine | Function | ) for the "Table 2.xx: ..." lists even if long — they are scannable on web and match the PDF intent. Do not collapse to "including trig..." prose.
- Preserve all bullets under the section intros (e.g. "All of the floating-point math routine arguments are input in OP1...").

**Verification step (mandatory per instructions)**
- After edits to a cluster: 1. scripts/md-search for bad phrases. 2. Spot re-extract 1-2 key pages and diff mentally vs MD. 3. Run the VitePress build for the section (see below) to catch render issues in tables/callouts. 4. Update the ti-83-plus-specific-information/index.md "Notes on Conversion" with any new caveats or script usage.
- If a file still feels short vs its sourcePages range, re-run pdf-extract for the full declared range and compare section headings.

**Bulk pass stub / outline creation (identified 2026)**
- When "continuing conversion of the rest of chapter 2", logical splits were made from the PDF TOC (Drivers Layer subsections: Keyboard p64, Display p71, Graphing p84, Run/Busy Indicator p91, Error Handlers p99, Math p102, etc.). MD files were created with correct frontmatter sourcePages (the TOC numbers), matching top-level headings, and short descriptive prose + subhead skeletons + "See Fig. X", "Routines like PutS...", "For full list see TI83plus.inc / System Routine Documentation / the source".
- This produced very thin files (keyboard 25 lines, graphing-and-drawing 35, error-handlers 41, indicators-apd-link ~32, display 51, symbol-table-structure 60 with mostly "refer to", parse with empty ### subs). The internal progress summary at the time described them as "keyboard.md (created; full 64-71: scan codes + Fig...)", "display.md (created; 71-84 full utilities...)" etc.
- Root cause: the bulk pass did not apply the same exhaustive "pdf-find for the section string, extract the actual reader pages where body text lives (often offset from TOC), paste full prose/tables/code/warnings, reconstruct tables, clean asm examples" that was used for the early variable/memory pages (after the explicit 14-item correction list) and the later targeted fixes (math tables, 2.11/2.12, FPS diagram, lang table, putaway code, matrix example). Verification ("review all... flag anything amiss") happened but was not strict on line count / "see the" density / empty subs for the driver cluster.
- Not hallucinating nonexistent content (the topics, routines, Figs 2.8-2.13, flags like indicOnly, detailed poll/GetKey examples, utility tables, warnings all exist in the PDF on/after the TOC pages), but the MD files did not contain the converted content, and completion status was overstated.
- Lesson: Never create the target .md for a range until you have the extracts in hand and have pasted the substance. TOC numbers are labels only; use pdf-find.sh "Exact Heading" to find where the real paragraphs + tables + code + Figs actually appear, then extract that reader page range. After writing a split file, immediately run wc -l, md-search for "See the|see the source|Routines like|For full", and spot-check head/tail against a fresh extract before moving on or updating any summary. Update the sub-index "Notes on Conversion" with the actual state (e.g. "stub — routines listed only").
- Remediation: keyboard and display were expanded with the real extracted material (poll vs GetKey, full examples with HALT/GetCSC local, flags, scan grid ascii + image note; utility routines table, big WARNING, home screen mapping + curRow/curCol/font/flags). The remaining stubs (graphing-and-drawing, indicators-apd-link, error-handlers, and any thin subs in symbol/parse/app-entry) need identical treatment. Images for 2.8–2.13 are missing (only error-flow, fps, symbol, architecture, flash, event-sequence exist so far).

## Terminal Tools / Scripts for PDF-to-MD Conversion (sdk83pguide)

A small suite of simple, commented shell scripts lives in `scripts/`. They wrap the verbose poppler + sips + rg commands that were used heavily during the conversion, making them reliable, discoverable, and less error-prone.

All scripts:
- Are executable (`chmod +x` already done).
- Have `--help` / usage.
- Default to the project's `source-material/others/sdk83pguide.pdf` (or the dev-guide content tree for MD search).
- Are heavily commented at the top explaining purpose, options, and examples.
- Assume you run them from the repository root.

Current scripts (as of this writing):

- **`scripts/pdf-extract.sh`**  
  Extract specific page ranges.  
  - Text + layout/indent mode (default, best for most prose/code when writing MD).  
  - Formatted/structured modes: `--mode xml` (font/position info useful for bold/italic detection), `--mode svg` (vector-accurate visual formatting).  
  Examples: `./scripts/pdf-extract.sh 13`, `./scripts/pdf-extract.sh --mode xml -f 16 -l 18`

- **`scripts/pdf-find.sh`**  
  Search for a string/regex inside the PDF and report exactly which page(s) contain it + context.  
  Replaces manual per-page loops or full-text greps that lose page information.  
  Supports page ranges, context (`-C`), case sensitivity, and `--pages-only`.  
  Example: `./scripts/pdf-find.sh "Applications should never use this area" -C 1`

- **`scripts/md-search.sh`**  
  Fast search inside the generated Markdown (defaults to `content/ti-84-asm/dev-guide/`).  
  Uses ripgrep with good defaults (context, color, heading, MD-only).  
  Example: `./scripts/md-search.sh "Table 2.1" -C 3`

- **`scripts/pdf-render.sh`**  
  Render specific page(s) to high-res PNG(s) using pdftoppm.  
  Great for diagram extraction workflow and visual reference.  
  Defaults output to `content/ti-84-asm/dev-guide/images/full-pages/`.  
  Example: `./scripts/pdf-render.sh 18 --dpi 200`

- **`scripts/pdf-crop-diagram.sh`**  
  Crop a full-page render down to just the diagram using tuned `sips` defaults (removes header/footer/side margins).  
  Encapsulates the exact cropping process refined for Fig. 2.1 / 2.5.  
  Example: `./scripts/pdf-crop-diagram.sh full-pages/xxx-018.png images/fig-2-5-flash-rom-structure.png`

### How to use the suite effectively
- Always prefer these scripts over raw one-liners so that improvements (better defaults, bug fixes, new options) benefit everyone.
- After using a script for something new (new figure type, different PDF, etc.), update the comments in the script + the list above + `images/README.md` (if image-related).
- The scripts are intentionally small and focused — they are not a full conversion pipeline.
- They are macOS + poppler friendly (the environment used for this work). If you are on another OS you may need minor adjustments (e.g. different crop tool instead of sips).

When you add a new helper script, document it in exactly the same style in this section of AGENTS.md.

**Sidebar / VitePress**
- Use context-specific sidebar in config.ts for '/ti-84-asm/dev-guide/' (see `sidebar: { '/ti-84-asm/dev-guide/': [ ... ] }`).
- Add Ch1, sub sections, future chapters progressively.

Re-run targeted pdftotext + compare to MD before "accepting" a page (per original plan verification 14). Update plan-sdk83pGuide.prompt.md with any new conventions.

This keeps future agents (and you) from repeating the same formatting pitfalls on the remaining ~140 pages.
