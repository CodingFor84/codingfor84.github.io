---
description: "Use when converting TI-84 SDK83+ guide PDF pages into Markdown, checking extraction workflow, or fixing formatting drift in ti-84-asm/dev-guide content. Covers PDF page mapping, extraction, diagram handling, and validation rules."
applyTo: "{source-material/others/sdk83pguide.pdf,content/ti-84-asm/dev-guide/**,scripts/*.sh,source-material/others/**}"
---

# PDF Conversion (sdk83pguide.pdf) Learnings, Common Issues & Workarounds

When converting pages from `source-material/others/sdk83pguide.pdf` (188 pages) to `content/ti-84-asm/dev-guide/...` Markdown:

## PDF Page Numbering

- User feedback quotes "PDF page numbers" as shown in a PDF reader (1-based, cover ~p1, TOC spans ~p3-10, Ch1 content starts ~p11-12, Ch2 Architecture embedded-p3 ~ reader p13).
- Embedded headers (e.g. "7" on Ch2 p7) differ from reader pages. Always confirm with `pdftotext -f N -l N -layout` for the quoted reader page N. Note both in `sourcePages` frontmatter if helpful (e.g. "reader 17 / embedded 7").

## Extraction Approach (using poppler)

- Primary for text/layout: `pdftotext -f <reader-page> -l <reader-page> -layout "source-material/others/sdk83pguide.pdf" -` (or to temp file). This gives the closest to visual render for prose, lists, code, and tables.
- The pre-existing layout TXT in `source-material/others/` is useful for TOC/structure/keyword search but unreliable for code blocks (alignment bleed, stray `;/.` comments, column mangling) and continued tables — always cross-verify against specific `-f/-l` pages or full visual.
- For images/diagrams (early Figs are often text/vector, not embedded bitmaps): `pdftoppm -png -f N -l N -r 150 "..." content/ti-84-asm/dev-guide/images/fig-2-1-foo` (produces `...-0NN.png`). Use `pdfimages -png ...` for later embedded ones. Store in `content/ti-84-asm/dev-guide/images/`. Embed from sub-MD pages with relative paths such as `../images/xxx.png` (or site-absolute `/ti-84-asm/dev-guide/images/...`).
- Indexing tip: run `pdfinfo` for page count; to build a quick map, use a small Python helper looping `pdftotext -f p -l p` and grepping for phrases such as "Fig. 2.1", "Table 2.8", and "Free RAM" plus the first 200 characters. Store a `source-material/others/sdk83p-page-map.txt` or update this section if pages shift. For large batches, extract the TOC first (`pdftotext -f 3 -l 10`), then target by embedded/reader.
- Always preserve source page order, exact indentation, list nesting (including content under bullets), and callout structure from the render. Do not flatten.

## Common Issues & Fixes (from 2026 feedback round)

- Flags table (Table 2.1) missing continued rows on "p16" (`asm_Flag1_0..7`, `asm_Flag2_*`, `asm_Flag3_*` + Comment 2). Append to the MD table (with "See Comment 2") and add the comment after. Continued tables often repeat the header plus "(continued)".
- Code blocks: extraneous blank lines (from `;` or labels in layout), incorrect content (archive example had wrong commented lines/order vs render), and `.` placeholders. Clean to match `pdftotext -layout` or render exactly (use `;` lines for structure/separators as in the PDF, minimal line breaks inside the fence, and logical indent for ellipses on one line, e.g. `            ...`). Replace stray "." lines with `            ...`.
- Bullet/list nesting: sub-content ("The carry flag is set...", "DE register = ...", examples, notes) appears at top level instead of indented under the parent item. In Markdown, indent 2 or 4 spaces under the list item; use sub-bullets as `  - foo`. Check every "Is the ...", "Does the ...", and "Accessing..." pattern.
- Boxed notes/warnings: must use `::: info ... :::` or `::: warning ... :::` rather than plain "Note:" or **Note**. Convert every bordered one.
- Headerless tables are encouraged for important short definitions (e.g. `Rcl_StatVar | desc`) using `-|-` syntax for scannability. Use them where they improve readability, per the multimd plugin.
- Tables in general: reconstruct wrapped or continued rows as one Markdown table. For complex visuals (byte maps, Flash layout), mix Markdown tables, preformatted blocks, and image embeds.
- Duplicate or missing splits: when `sourcePages` overlap (e.g. 11-19 vs 13-22), consolidate details (flags / OP / safe) into one page and cross-reference from overview pages.
- Images: early figs are often not bitmaps, so `pdftoppm` page renders work as a visual anchor even if they include text; caption them with "see diagram". Link relatively.
  - Never embed full pages (headers/footers/duplicate text). Always crop to the diagram area.
  - Re-render at 200 DPI: `pdftoppm -png -f N -l N -r 200 ... fig-foo-hires`
  - Crop with `sips` (macOS): `sips --cropOffset 160 80 --cropToHeightWidth 1750 1520 hires.png --out fig-foo.png` (tune per figure; around 7-10% top/bottom and sides). Move full pages to `full-pages/`.
  - For true bitmaps (p66+): `pdfimages -png -j pdf ...`
  - Clean names such as `fig-2-5-xxx.png`; see `images/README.md` for details and rationale. Update the README and this list when new figures are added.
- Other: update `sourcePages`, indexes, and this learnings list after each batch. For Ch1 (short), use a single Markdown page with conventions, purpose, and structure from its 1-2 pages.

## Abbreviation / "See the source" skips (user feedback round 2026-04)

- Never summarize tables (e.g. 2.11/2.12 archive formats, 2.17-2.23 math routines, 2.25 lang table), code examples, or multi-paragraph sections with "(See the source PDF...)" or "see tables in the source". The goal is a complete Markdown conversion; users should not need the PDF for core information.
- Root causes seen: long dense sections (math tables), diagram-heavy sections (app flows), or cases where the writer fell back to a high-level summary after the first extraction. Always do targeted `pdf-find.sh "Table 2.11"` followed by `pdf-extract.sh -f <reader-p> -l <reader-p> --mode layout`, paste the full verbatim prose, reconstruct the tables as Markdown, and include the exact assembly snippets.
- For math-utilities (dense Table 2.17+), convert all listed routines to clean Markdown tables with captions; keep "See the System Routine Documentation" only where the original source uses that phrase.
- For app entry/exit (Put Away Code on reader ~130 despite TOC 120), use `pdf-find` to locate the real page for the body text and include the `AppPutAway` assembly verbatim with notes.
- Always run `./scripts/md-search.sh "See the source"` (and variants) plus `./scripts/md-search.sh "Table 2\."` after a batch and before declaring the work done. Cross-check lengths vs the PDF section.
- Page/TOC drift: TOC "p102" for math may map to reader p112+ for the actual body text; always verify with `pdf-find` and extract the page that actually contains the string. Document the mapping in the page's `sourcePages` frontmatter if it helps future agents (for example, "TOC 102 / reader body ~112").

## Math / Dense Tables Handling

- Prefer full Markdown tables (`header | Routine | Function |`) for the "Table 2.xx" lists, even if they are long; they are scannable on the web and match the PDF intent. Do not collapse them into a prose summary such as "including trig...".
- Preserve all bullets under the section intros (for example, "All of the floating-point math routine arguments are input in OP1...").

## Verification step (mandatory)

- After edits to a cluster: 1. run `scripts/md-search` for bad phrases; 2. re-extract 1-2 key pages and compare them mentally against the Markdown; 3. run the VitePress build for the section to catch rendering issues in tables or callouts; 4. update the `ti-83-plus-specific-information/index.md` "Notes on Conversion" with any new caveats or script usage.
- If a file still feels short compared with its `sourcePages` range, re-run `pdf-extract` for the full declared range and compare section headings.

## Bulk Pass Stub / Outline Creation (identified 2026)

- When "continuing conversion of the rest of chapter 2", logical splits were made from the PDF TOC (Drivers Layer subsections: Keyboard p64, Display p71, Graphing p84, Run/Busy Indicator p91, Error Handlers p99, Math p102, etc.). Markdown files were created with correct `sourcePages` frontmatter, matching top-level headings, and short descriptive prose plus subhead skeletons such as "See Fig. X", "Routines like PutS...", and "For full list see TI83plus.inc / System Routine Documentation / the source".
- This produced very thin files (keyboard 25 lines, graphing-and-drawing 35, error-handlers 41, indicators-apd-link ~32, display 51, symbol-table-structure 60 with mostly referential text and empty `###` subsections). The internal progress summary described them as "keyboard.md (created; full 64-71: scan codes + Fig...)" and "display.md (created; 71-84 full utilities...)".
- Root cause: the bulk pass did not apply the same exhaustive workflow used for the early variable/memory pages and the later targeted fixes (math tables, 2.11/2.12, FPS diagram, lang table, putaway code, and matrix example): `pdf-find` for the section string, extraction of the actual reader pages where the body text lives, paste of full prose/tables/code/warnings, reconstruction of tables, and cleanup of assembly examples.
- Verification steps happened, but were not strict enough on line count, density, or empty subsections for the driver cluster.
- The issue was not that the topics were nonexistent; the routines, figures, flags, and examples do exist. The problem was that the Markdown did not contain enough converted content and completion was overstated.
- Lesson: never create the target Markdown for a range until extracts are in hand and the substance has been pasted. TOC numbers are labels only; use `pdf-find.sh "Exact Heading"` to find where the real paragraphs, tables, code, and figures appear, then extract that reader page range. After writing a split file, immediately run `wc -l`, `md-search` for the bad phrases, and spot-check the head and tail against a fresh extract before moving on or updating any summary.
- Update the relevant sub-index "Notes on Conversion" with the actual state (for example, "stub — routines listed only").
- Remediation: keyboard and display were expanded with the real extracted material, including polling versus `GetKey`, full examples with `HALT`/`GetCSC`, flags, scan-grid ASCII, warning text, and home-screen mapping. The remaining stubs (graphing-and-drawing, indicators-apd-link, error-handlers, and any thin subs in symbol/parse/app-entry) need the same treatment. Images for 2.8-2.13 are missing; only the error-flow, FPS, symbol, architecture, flash, and event-sequence images exist so far.

## Terminal Tools / Scripts for PDF-to-MD Conversion (sdk83pguide)

A small suite of simple, commented shell scripts lives in `scripts/`. They wrap the verbose poppler + `sips` + `rg` commands used heavily during the conversion, making them reliable, discoverable, and less error-prone.

All scripts:

- Are executable (`chmod +x` already done).
- Have `--help` / usage output.
- Default to the project's `source-material/others/sdk83pguide.pdf` (or the dev-guide content tree for Markdown search).
- Are heavily commented at the top, explaining purpose, options, and examples.
- Assume you run them from the repository root.

Current scripts (as of this writing):

- `scripts/pdf-extract.sh` — Extract specific page ranges. Text + layout/indent mode is the default and is best for prose/code when writing Markdown. Structured modes include `--mode xml` (font/position info useful for bold/italic detection) and `--mode svg` (vector-accurate visual formatting).
- `scripts/pdf-find.sh` — Search for a string or regex inside the PDF and report exactly which page(s) contain it plus context. Replaces manual per-page loops or full-text greps that lose page information. Supports page ranges, context (`-C`), case sensitivity, and `--pages-only`.
- `scripts/md-search.sh` — Fast search inside the generated Markdown (defaults to `content/ti-84-asm/dev-guide/`). Uses `ripgrep` with good defaults for context and header searching.
- `scripts/pdf-render.sh` — Render specific page(s) to high-res PNG(s) using `pdftoppm`. Great for the diagram extraction workflow and visual reference. Defaults output to `content/ti-84-asm/dev-guide/images/full-pages/`.
- `scripts/pdf-crop-diagram.sh` — Crop a full-page render down to just the diagram using tuned `sips` defaults to remove header/footer and side margins. Encapsulates the exact cropping process refined for Fig. 2.1 / 2.5.

### How to use the suite effectively

- Always prefer these scripts over raw one-liners so improvements (better defaults, bug fixes, new options) benefit everyone.
- After using a script for something new (new figure type, different PDF, etc.), update the comments in the script, the list above, and `images/README.md` if image-related.
- The scripts are intentionally small and focused — they are not a full conversion pipeline.
- They are macOS + poppler friendly (the environment used for this work). If you are on another OS, minor adjustments may be required (for example, replacing `sips` with a different crop tool).

When you add a new helper script, document it in the same style in this section of `AGENTS.md`.

## Sidebar / VitePress

- Use a context-specific sidebar in `config.ts` for `/ti-84-asm/dev-guide/` (see `sidebar: { '/ti-84-asm/dev-guide/': [ ... ] }`).
- Add Ch1, subsections, and future chapters progressively.

Re-run targeted `pdftotext` and compare it against the Markdown before "accepting" a page (per original plan verification 14). Update `plan-sdk83pGuide.prompt.md` with any new conventions.

This keeps future agents (and you) from repeating the same formatting pitfalls on the remaining ~140 pages.
