> **Superseded.** [Ticket 01](../issues/site-content-expansion/issues/01-pdf-to-md-skill-shape.md) locked the process; [ticket 22](../issues/dev-guide/issues/22-write-pdf-to-md-skill-and-prove-slice.md) writes the files. For new conversion work use the **pdf-to-markdown-high-quality** skill and [`.agents/instructions/pdf-conversion.md`](../instructions/pdf-conversion.md). Do not follow this prompt.

## Plan: Convert SDK83P Guide

Convert `source-material/others/sdk83pguide.pdf` into a structured set of Markdown pages under `content/ti-84-asm/dev-guide`, using subfolders for each major chapter. Preserve the guide’s chapter/section hierarchy, keep tables and diagrams usable, and split the content into subsection-sized pages rather than a single giant file. The best approach is a staged pipeline: use the best text extraction for structure, use OCR/layout cues only where needed, then manually review and patch the generated Markdown with special handling for wrapped tables, headerless tables, diagrams, and cross-links. Keep the source wording intact wherever possible; only reflow, lightly rephrase, or otherwise adjust text when it is required for web formatting, page structure, or to repair page-break artifacts.

**Steps**
1. Confirm the target page layout and naming scheme before implementation: one Markdown file per subsection cluster, aiming for roughly 1 to 10 source pages per page, with short clusters merged and long clusters split. Place pages in `content/ti-84-asm/dev-guide`, grouped by major chapter in subfolders, and anchor the split points to the PDF’s table of contents and actual heading hierarchy, not just page count.
2. Build a document map from the PDF’s table of contents and sampled pages. Use the TOC as the starting outline, then validate heading depth and hierarchy from extracted text/layout cues so the final structure preserves the 5 to 6 level nesting where it exists.
3. Establish the conversion source of truth. Start from the existing text-extraction variants in `source-material/others/`, with `pdftotext -layout` as the likely baseline for prose and hierarchy, and compare against the ghostscript extraction where the layout text is ambiguous or broken.
4. Recover formatting from the PDF itself, not from the plain TXT files alone. Use the PDF page renderings to retain bold, italics, monospace, headings, indentation, list nesting, and callouts where those styles are meaningful. If extraction tooling loses emphasis or paragraph order, restore it manually from the source page image or a style-aware PDF extraction pass.
5. Define the extraction pipeline in phases: page grouping, heading detection, formatting recovery, table reconstruction, image extraction, and final Markdown rendering. Keep each phase independently reviewable so failures can be isolated to a narrow slice of the guide.
6. Add special handling for document noise and non-content elements: strip page headers/footers, collapse repeated TOC entries, preserve code blocks and inline monospace text, and keep notes/info boxes as Markdown callouts where they improve readability. Do not paraphrase ordinary prose unless a sentence must be changed to make sense outside the PDF page flow. Preserve the original paragraph order and indentation from the PDF; if a line belongs under a bullet or numbered item in the source, keep it nested in Markdown instead of flattening it.

	When a note box is present in the source, render it as a callout such as `::: info Note` ... `:::` rather than as plain paragraphs or a bullet list.

	Keep fenced assembly/code examples raw. Do not inject inline backticks or Markdown formatting into the body of a fenced code block.
7. Design table handling for the hardest cases first. Convert normal tables to Markdown tables, merge wrapped tables across pages into single logical tables, and use headerless table syntax where the content has no true header row. When a table cannot be reconstructed reliably, flag it for manual review instead of forcing a bad automated result.
8. Extract bitmap images from the PDF as PNG or JPG assets and embed them in the Markdown pages. Diagrams such as the Flash ROM structure should be treated as first-class assets, with a fallback plan to recreate them manually if extraction quality is too poor.
9. Add cross-linking rules for references between chapters and sections in the guide, and also allow links out to existing TI-83 Plus documentation on the site when they are truly relevant. Keep links protected from code blocks and literal examples.
10. Add breadcrumb frontmatter to each generated page so the page knows its place in the hierarchy. Use parent-only breadcrumb entries, for example:

	 ```
	 ---
	 breadcrumb:
		 - "TI83+ Assembly"
		 - "[Developer Guide](/ti-84-asm/dev-guide)"
		 - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
	 ---
	 ```

	 The page itself should not appear in its own breadcrumb trail.
11. Retain chapter numbering in a non-visual way for cross-referencing. Display titles do not need chapter numbers, but the conversion should preserve the original numbering in metadata or hidden identifiers so the hyperlinking phase can still refer to chapters unambiguously.
12. Review and repair the generated pages manually in batches, using the chapter outline to keep work within model context limits. Prioritize the most structurally complex chapters first, especially sections with nested subsections, multi-page tables, and image-heavy material.
13. Finish with an end-to-end validation pass: verify the page tree is complete, the hierarchy matches the TOC, tables render correctly in VitePress, images load, breadcrumb metadata is present, code blocks are syntactically sane, inline monospace is not accidentally inserted into prose, paragraph order matches the source pages, indentation and list nesting survive conversion, note boxes render as callouts, and cross-links resolve. Only after that should the content be considered ready for publication.

14. Before accepting a page, compare the Markdown slice against the corresponding PDF page renderings for three failure classes that extraction often hides: reordered paragraphs, lost indentation/list nesting, and note boxes or code fences that were flattened into prose. If any of those are present, fix them before moving on.

**Relevant files**
- `source-material/others/sdk83pguide.pdf` — source document to convert.
- `source-material/others/sdk83pguide (converted using pdftotext - layout mode).txt` — likely primary text-extraction input for structure and headings.
- `source-material/others/sdk83pguide (converted using ghostscript).txt` — alternate extraction for layout comparison and ambiguous regions.
- `generate_routine_docs_v3.py` — useful as an architectural reference for staged extraction, raw-to-Markdown conversion, and link-safe rendering patterns.
- `test_markdown_gen.py` — reference for how extracted content is validated in this repository.
- `content/ti-84-asm/dev-guide/` — destination for the converted Markdown pages and assets, organized by major chapter.
- `content/.vitepress/config.ts` — needed later for navigation/sidebar integration of the new guide and breadcrumb-aware routing.

**Verification**
1. Sample the generated Markdown pages in VitePress to confirm headings, tables, and images render correctly, especially headerless tables and multi-page table joins.
2. Compare a handful of converted pages against the PDF around the front matter, a table-heavy chapter 2 page, and a later appendix page to confirm the hierarchy and formatting survived conversion.
3. Run a link check or targeted search for unresolved internal references after the first conversion batch.
4. Manually inspect pages with diagrams or wrapped tables to confirm no headers, footers, or page-number artifacts leaked into content.
5. Validate that the final page tree covers all 188 pages without gaps in the chapter/subsection outline.
6. Confirm that each page has breadcrumb metadata with only parent nodes and that chapter identifiers remain available for internal cross-link generation even when the visible titles omit chapter numbers.

**Decisions**
- Use a subsection-cluster granularity, not one monolithic document and not necessarily one file per page.
- Use `content/ti-84-asm/dev-guide` as the output root, with a folder per major chapter.
- Treat the TOC as the primary structural guide, but confirm heading depth from extracted page text/layout where the TOC is too shallow or ambiguous.
- Extract images as assets first; recreate only the cases where extraction fails or the diagram needs editorial clarity.
- Cross-link within the guide and, where genuinely useful, to existing TI-83 Plus site docs.
- Keep chapter numbers available for linking, but do not require them in visible page titles.
- Add breadcrumb frontmatter to every page so the hierarchy is discoverable in navigation.
- Do not assume automation can fully solve the conversion; manual review is a required part of the process.
- Preserve the source text as written in the first conversion pass; defer editorial rewriting to a later pass.
- For source-faithful PDF conversions, treat page renderings as the authority for paragraph order, indentation, and callout structure. The extraction text is only a draft input, not the final layout.

**Further Considerations**
1. I recommend a first pass that converts only the front matter plus one dense chapter 2 slice, because that will expose heading depth, table complexity, and image handling early before the full guide is processed.
3. If the extracted text proves inconsistent in later chapters, a hybrid approach may be needed where some pages are built from layout-extracted text and others are rebuilt from page images plus OCR.
4. The breadcrumb convention should be finalized early so every generated page uses the same parent-chain shape and so nav helpers can rely on it.
5. Any prose cleanup beyond formatting should be treated as a separate editorial pass after the source-faithful conversion is complete.
