# What to do with the leftover SDK conversion scripts

Type: grilling
Status: open
Blocked by:

## Question

The `sdk83pguide` conversion left a small set of helper scripts in `scripts/`. They wrap poppler, `sips`, and `rg` so agents do not have to remember long one-liners.

They are:

- `scripts/pdf-extract.sh` — pull text (or XML/SVG/HTML) from a page range
- `scripts/pdf-find.sh` — find a string in the PDF and report the reader page
- `scripts/pdf-render.sh` — render a page to PNG
- `scripts/pdf-crop-diagram.sh` — crop a full-page render down to the diagram
- `scripts/md-search.sh` — search the converted Markdown

The conversion notes still treat these as the way to work ([`.agents/instructions/pdf-sdk83pguide-conversion.instructions.md`](../../../instructions/pdf-sdk83pguide-conversion.instructions.md)). Ticket [01](../../site-content-expansion/issues/01-pdf-to-md-skill-shape.md) already asks whether they should live next to the PDF→Markdown skill. This ticket is only about the scripts themselves.

What should we do with them?

1. **Keep them** as the project tools, and point the skill (and `AGENTS.md`) at them
2. **Fold the useful bits into the skill** and delete the wrappers
3. **Generalise them** so they work for other official PDFs too (`83psysroutines`, the Guidebooks)
4. **Delete them** once the remaining stubs and figures are done

Also decide whether the one-off files in `scripts/temp/` get deleted now. Those are not the same suite.

Do not invent a second copy of the conversion rules. Ticket 01 owns the skill shape. This ticket only decides the fate of the leftover scripts.
