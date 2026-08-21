# Official conversion gap inventory

Inventory for [Official conversion gap inventory](../issues/06-official-conversion-gap-inventory.md).  
Counted 2026-08-15 from the repo and the two official PDFs. **Inventory only** — no content was filled.

The two streams are in different states. **Sysroutines has almost every page.** The leftover work is cleanup and a few dropped tails. **The SDK guide is unfinished.** Chapter 2 still has outline pages, most figures are missing, and everything after Chapter 2 has no Markdown yet.

---

## Top 5 gap clusters (by severity)

| # | Cluster | Why it matters | Size |
| --- | --- | --- | --- |
| 1 | **SDK Chapter 2 driver stubs** | Pages are in the nav and look done, but they are outlines. They fail the **coverage + fidelity gate** (every section has a real page, no stub stand-ins). | 3 clear stubs + 4 partial pages |
| 2 | **SDK after Chapter 2** | No site pages for Chapter 3, Chapter 4, the glossary, or the two font appendices. | ~58 of 188 reader pages (about 30% of the PDF) |
| 3 | **SDK missing figures** | Diagrams the stubs and even some fuller pages still point at. | 14 of 20 TOC figures have no cropped PNG |
| 4 | **Sysroutines dropped tails** | A stray `-----` in the source split `TwoVarSet` in half. Outputs, OS-version warning, and the example never reached raw or the site. Two other source fragments also failed to parse. | 1 known incomplete page + 2 orphan source blocks |
| 5 | **Sysroutines leftover cleanup** | Coverage is complete. What remains is the `TODO.md` hyperlink pass, a few mashed tables, and `Bit_VertSplit` missing from the raw export. Short pages are usually real, not stubs. | 533/533 pages present; polish, not missing routines |

**For [Official conversion stream sequencing](../issues/09-official-conversion-sequencing.md):** do not treat “325 sysroutines pages under 25 lines” as 325 stubs. Most of those cards are short in the official PDF too. The SDK stubs and the missing later chapters are the large unfinished work.

---

## 1. Sysroutines (`83psysroutines.pdf` → `content/tios-system/`)

Official source: 508-page PDF, *TI-83 Plus System Routines*, third release 25 Jan 2002. Live copy: `content/public/pdf/83psysroutines.pdf`.  
Site target: one Markdown page per routine, plus `index.md`.

### Counts

| What | Count | Notes |
| --- | --- | --- |
| Official PDF pages | 508 | Front matter, 17 category chapters, alphabetic reference list, glossary |
| PDF contents categories | 17 + Miscellaneous + reference list + glossary | Matches the site sidebar set |
| Source blocks in `source-material/83psysroutines.txt` | 414 separators → 414 generator blocks | First routine sits *before* the first `-----` |
| Routine names the generator parsed | **532** unique | 13 bundled name-groups (comma lists) expand to many files |
| Raw files `source-material/tios-system-raw/` | **532** | One `.txt` per parsed name. Exact source text. |
| Published routine pages | **533** | 532 generated + `Bit_VertSplit.md` (hand-kept; not in raw) |
| Published + index | **534** `.md` files | Matches the earlier “~534 pages” note |
| VitePress sidebar links | **533** | Exact match with published routine files. No extras, no missing names. |
| Sidebar categories | 18 | Display, Edit, Error, Floating Point Stack, Graphing and Drawing, IO, Interrupt, Keyboard, List, Math, Math Utility, Matrix, Memory, Miscellaneous, Parser, Screen, Statistics, Utility |

**Coverage verdict:** every named official routine in the source extract has a site page. This is not a missing-page problem.

The generator skips the text before the first `-----`, so `Bit_VertSplit` never gets a raw file. The published page is complete and is in the sidebar. Two later blocks also fail to parse (see dropped tails).

### Thin-page stats

Line counts for all 534 published `.md` files:

| Lines | Pages | Share |
| --- | --- | --- |
| 0–15 | 20 | 4% |
| 16–24 | 305 | 57% |
| 25–39 | 159 | 30% |
| 40–59 | 42 | 8% |
| 60–99 | 7 | 1% |
| 100+ | 1 | `BinOPExec.md` (102) |

Median **22** lines. Mean **26**. Shortest: `JErrorNo.md` (8 lines). Longest: `BinOPExec.md` (102).

**Short ≠ stub here.** Official cards are often a description plus an input/output table. Example: `JErrorNo` in the source is “Same as JError except the error code is stored in the byte (errNo).” The published page is that short on purpose.

Samples that look thin but match the source:

| Page | Lines | What it actually is |
| --- | --- | --- |
| `JErrorNo.md` | 8 | Full official card. Points at `JError`. |
| `ApdSetup.md` | 15 | Full official card. One-line description + I/O table. |
| `ConvOP1.md` | 14 | Full official card. No remarks/example in source either. |
| `TwoVarSet.md` | 10 / 1288 chars | **Not** a short official card. Dense inputs survived; the tail was cut off (see below). |
| `GetKey.md` | 19 vs raw 41 | Content is there. The Markdown table is just more compact than the raw text. |

### Dropped tails and parse failures

The generator splits on `-----`. Two extra separators sit in the middle of real entries:

1. **`TwoVarSet` (block after the inputs).** The published page and the raw file both stop at “List dimensions must match.” The next source block (no `Category:` line, so it is skipped) still holds:
   - Outputs (`statANSDISP`, FPS arguments removed)
   - OS 1.12+ warning (`GetBaseVer`)
   - Formula-list caveat (`Find_Parse_Formula`)
   - Full `LinReg(ax+b)` assembly example
2. **A later orphan assembly fragment** (around source block 403). Looks like the tail of a put-away / `JForceCmdNoChar` example. No `Category:` line, so it never became a page. Needs a human to attach it to the right routine against the PDF.

`CAdd` “Example: See CSub” *did* make it onto the site (“See CSub for example code”). The “missing example” count from a naive search is mostly that pattern, not lost listings.

### Known cleanup (`TODO.md` and the generator)

`TODO.md` still lists:

**Search-and-replace leftovers** — `` `L`.ke ``, `` `L`.D ``, `H,`, `L.`, `A =`, `-X`, `-Y`.  
A search of `content/tios-system/` found **none** of `` `L`.ke `` / `` `L`.D `` and **no** U+FFFD replacement characters in published pages. Treat this list as “confirm gone,” not “still everywhere.”

**Names to hyperlink** — `ParseInp`, `ClearRect`, `DarkLine`, `TwoVarSet`, `DrawRectBorder`, `plotLoc`, `UCLineS`, `CircCmd`, `IPoint`, `SrchVLstDn`, plus `THETA` and VitePress menu highlighting. Those pages exist. The leftover work is linking mentions of them from other pages.

Generator notes that matter for later repair:

- `scripts/generate_routine_docs_v3.py` is the official pipeline (`source-material/83psysroutines.txt` → raw → Markdown).
- `PRESERVED` currently only protects `index.md`. `Bit_VertSplit.md` is hand-kept because the first source block never becomes raw.
- Regeneration must not overwrite hand-edited pages unless the source changed. See `.agents/instructions/tios-routine-generation.instructions.md`.
- Some long remarks get flattened into one paragraph (`IPoint.md`). The facts are usually still there.

### Is the source text enough without re-PDF work?

**Yes, for almost all review and cleanup.**

| Source | Enough for |
| --- | --- |
| `source-material/83psysroutines.txt` (12,031 lines) | Name list, dropped-tail hunt, most wording checks |
| `source-material/tios-system-raw/*.txt` (532 files) | Side-by-side with published Markdown |
| Extra `pdftotext` dumps under `source-material/others/` | Search / layout comparison |
| `content/public/pdf/83psysroutines.pdf` | Only the two orphan fragments, any encoding doubt (`X � data` in the `.txt`), and proving the PDF index has no extra names |

You do **not** need a new PDF extract to sequence sysroutines work. Keep the PDF as the tie-break, not the daily input.

---

## 2. SDK guide (`sdk83pguide.pdf` → `content/ti-84-asm/dev-guide/`)

Official source: 188-page PDF, *TI-83 Plus Developer Guide*, third release 28 May 2002. `source-material/others/sdk83pguide.pdf`.  
Plan target: subsection-sized pages under `content/ti-84-asm/dev-guide/`, one folder per chapter. See `.agents/prompts/plan-sdk83pGuide.prompt.md` (verify all 188 pages).

Reader page vs embedded header: cover ~1, TOC ~3–10, Chapter 1 ~11–12, Chapter 2 starts ~13 (embedded page 3). Always confirm with `pdf-find.sh`.

### TOC vs existing Markdown

| Official section | Source pages (TOC) | Site files | State |
| --- | --- | --- | --- |
| Ch 1 Introduction | 1–2 | `introduction.md` (74 lines) | Present. Short chapter; looks complete enough to review, not a stub. |
| Ch 2 Architecture / hardware | 3–11 | `architecture-and-hardware.md` (216) | Substantial. Missing Figs 2.2, 2.3, 2.4, 2.5b. |
| Ch 2 System development environment | 11–12 | `system-development-environment.md` (55) | Matches a 2-page slice. Cross-links to later pages. |
| Ch 2 System RAM / variables | 13–22 | `system-ram-and-system-variables.md` (272) | Substantial (flags table called out as restored). |
| Ch 2 User RAM / structures | 22–26 | `user-ram-and-variable-structures.md` (131) | Substantial. Points at missing Fig 2.4. |
| Ch 2 Variable naming | 26–33 | `variable-naming-conventions.md` (318) | Substantial. |
| Ch 2 Accessing user variables | 33–51 | `accessing-user-variables-stored-in-ram.md` (821) | Densest page. Tables 2.11/2.12 restored. |
| Ch 2 Symbol table | 52–57 | `symbol-table-structure.md` (60) | **Partial.** Fig 2.6 present. Tables 2.13–2.16 are one-line summaries. |
| Ch 2 Floating-point stack | 57–64 | `floating-point-stack.md` (257) | Substantial. Fig 2.7 present. |
| Ch 2 Keyboard | 64–71 | `keyboard.md` (260) | Remediated (was a 25-line stub). Fig 2.8 still missing. |
| Ch 2 Display | 71–84 | `display.md` (87) | **Partial.** Utility table and warning restored. Later sections still say “follow the same structure in the source.” Figs 2.9–2.11 missing. |
| Ch 2 Graphing and drawing | 84–91 | `graphing-and-drawing.md` (35) | **Stub.** Headings only. Figs 2.12–2.13 missing. |
| Ch 2 Indicators, APD, link | 91–99 | `indicators-apd-link.md` (31) | **Stub.** Headings only. |
| Ch 2 Error handlers | 99–102 | `error-handlers.md` (41) | **Stub** with Fig 2.14 embedded. No error-type tables. |
| Ch 2 Math utilities | 102–108 | `math-utilities.md` (188) | Remediated (Tables 2.17–2.23). |
| Ch 2 Parse / temps / localisation | 108–114 | `parse-temporaries-localization.md` (62) | **Partial.** Table 2.25 and one example present. Empty `###` subsections. Fig 2.15 missing. |
| Ch 2 App entry / exit | 115–120 | `application-entry-and-exit.md` (104) | **Partial.** Put Away listing restored. Figs 2.16 and 2.18 still missing. Start-up still a pointer. |
| Ch 3 Application development process | 120–135 | *none* | **Missing.** Hello app, headers, multi-page / branch tables, signing, ZDS project. |
| Ch 4 Development tools | 136–156 | *none* | **Missing.** Simulator / debugger windows. Dated tools; still in the official guide. |
| Glossary | 151 | *none* | **Missing.** TOC page numbers overlap Ch 4 — confirm with `pdf-find`. |
| Large character fonts | 156 | *none* | **Missing.** |
| Small character fonts | 163 | *none* | **Missing.** |

Indexes: `dev-guide/index.md` and `ti-83-plus-specific-information/index.md` already describe this state (including the stub warning).

### Known stubs and thin pages

Called out in conversion notes and confirmed by line count vs claimed `sourcePages`:

| File | Lines | Claimed source pages | Verdict |
| --- | --- | --- | --- |
| `graphing-and-drawing.md` | 35 | 84–91 (8 pages) | Stub |
| `indicators-apd-link.md` | 31 | 91–99 (9 pages) | Stub |
| `error-handlers.md` | 41 | 99–102 (4 pages) | Stub (has the error-flow image) |
| `display.md` | 87 | 71–84 (14 pages) | Partial — not a skeleton, not finished |
| `symbol-table-structure.md` | 60 | 52–57 (6 pages) | Partial — tables 2.13–2.16 summarised |
| `parse-temporaries-localization.md` | 62 | 108–114 (7 pages) | Partial — empty subsections |
| `application-entry-and-exit.md` | 104 | 115–120 (6 pages) | Partial — put-away code yes; diagrams / start-up no |

`keyboard.md` was a stub and has been filled. Do not lump it with the remaining stubs.

Forbidden gap phrases (`See the source PDF`) were cleaned in the 2026 pass. The remaining stubs now wave at “System Routine Documentation” / `TI83plus.inc` instead of pasting the Chapter 2 body.

### Missing figures

TOC figure list vs files in `content/ti-84-asm/dev-guide/images/`:

| Figure | Have cropped PNG? |
| --- | --- |
| 2.1 Architecture | Yes |
| 2.2 TI-83 Plus RAM | No |
| 2.3 Z80 memory space | No |
| 2.4 RAM structure | No (still mentioned as pending in the Ch 2 index) |
| 2.5 Flash ROM | Yes |
| 2.5b Silver Edition Flash ROM | No |
| 2.6 Symbol table | Yes |
| 2.7 Floating-point stack | Yes |
| 2.8 Calculator scan code | No |
| 2.9 Home screen mapping | No |
| 2.10 Pen display mapping | No |
| 2.11 Command values | No |
| 2.12 Pixel coordinates | No |
| 2.13 Graph WINDOW setting | No |
| 2.14 Error flow | Yes |
| 2.15 System RAM | No |
| 2.16 Control flow | No |
| 2.17 Event sequence | Yes |
| 2.18 Application loader process | No |
| 3.1 Application development flow | No (Chapter 3 not started) |

**6 of 20** figures exist as cropped assets. Full-page renders exist only for 2.1 and 2.5. Extraction process is already written in `images/README.md` and `.agents/instructions/pdf-sdk83pguide-conversion.instructions.md`.

### Remaining chapters beyond the current Chapter 2 set

Nothing after Chapter 2 has a Markdown file.

Approximate reader-page remainder (embedded page + ~10):

- Chapter 3 — Application Development Process (~reader 130–145): TI-BASIC vs ASM vs apps, certificates, Hello application, multi-page branch tables, ZDS project, build / debug / sign / download
- Chapter 4 — Development Tools (~reader 146–160+): Z80 development system, TI simulator and debugger windows
- Glossary + large/small font tables (~reader 161–188)

That is the other ~58 pages of the 188-page PDF. Chapter 4 documents 2002-era TI tools. Sequencing should decide whether those pages are still **faithful conversion** targets or a later, clearly dated appendix.

### Is the SDK source text enough without the PDF?

**No.** Use the PDF (via `scripts/pdf-*.sh`) for every remaining SDK page.

`source-material/others/sdk83pguide (converted using pdftotext - layout mode).txt` is fine for TOC search. Conversion notes already say it mangles code, continued tables, and figures. Extra HTML/MD experiments under `source-material/others/` (`sdk part 1/`, `sdk part 2/`, CloudConvert, Mistral, and so on) are leftovers. Their fate is [What to do with the leftover SDK conversion scripts](../../dev-guide/issues/21-leftover-sdk-conversion-scripts.md), which waits on the PDF-to-Markdown skill.

---

## 3. What this does *not* decide

- Order of sysroutines cleanup vs SDK stub fill vs later chapters — that is [Official conversion stream sequencing](../issues/09-official-conversion-sequencing.md).
- Shape of the PDF-to-Markdown skill — [Decide what the PDF-to-Markdown skill should look like](../issues/01-pdf-to-md-skill-shape.md).
- Whether Chapter 4’s old toolchain pages stay in scope as **faithful conversion**.
- Filling any of the gaps above.
