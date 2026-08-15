# Official conversion gap inventory

Type: task
Status: resolved
Blocked by:

## Question

Produce a factual inventory of gaps in the **official conversion stream** (both PDFs) so sequencing can be decided without guessing.

### Sysroutines (`83psysroutines.pdf` → `content/tios-system/`)

- Count pages vs routines expected from source/index
- Thin-page stats and samples of likely stubs
- Known cleanup from `TODO.md` and generation scripts
- Whether source text in `source-material/` / `tios-system-raw/` is enough for review without re-PDF work

### SDK guide (`sdk83pguide.pdf` → `content/ti-84-asm/dev-guide/`)

- TOC/section coverage vs existing markdown files
- Known stubs/thin pages (from conversion instructions and line counts)
- Missing figures/images
- Remaining chapters beyond current Ch2 set

### Output

Write `.agents/issues/site-content-expansion/research/official-conversion-gap-inventory.md` with tables/lists an agent can use. Resolve this ticket by pointing at that file and stating the top 5 gap clusters by severity.

This is **inventory only** — do not fill content gaps here.

## Answer

Inventory is at [research/official-conversion-gap-inventory.md](../research/official-conversion-gap-inventory.md).

**Top 5 gap clusters by severity**

1. **SDK Chapter 2 driver stubs** — `graphing-and-drawing`, `indicators-apd-link`, `error-handlers` are outlines; display / symbol-table / parse / app-entry are only partly filled.
2. **SDK after Chapter 2** — no Markdown for Chapter 3, Chapter 4, the glossary, or the font appendices (~58 of 188 reader pages).
3. **SDK missing figures** — 14 of 20 TOC figures have no cropped PNG.
4. **Sysroutines dropped tails** — a stray `-----` cut `TwoVarSet` in half; two other source fragments never parsed. Coverage is otherwise complete (533/533 sidebar names).
5. **Sysroutines leftover cleanup** — `TODO.md` hyperlink pass and some mashed tables. Short pages are usually real official cards, not stubs.

Sysroutines source text is enough for review without a new PDF extract. SDK stub-fill and later chapters still need the PDF.
