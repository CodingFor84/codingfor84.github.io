# Map: Dev guide (sdk83p)

Label: `wayfinder:map`

## Destination

Finish converting `sdk83pguide.pdf` and keep the live **dev guide** at `content/ti-84-asm/dev-guide/` as the only maintained copy.

New work for this book lives here as small numbered tickets. Ticket numbers start at 21 (moved from [site-content-expansion](../site-content-expansion/map.md)).

## Notes

- **Publish:** waiting room, then move ([23](./issues/23-verbatim-extract-publish-path.md)). Convert under `source-material/verbatim-extracts/sdk83pguide/`. After accept, the page lives under `content/ti-84-asm/dev-guide/`.
- **Sidebar:** nested to the PDF TOC ([25](./issues/25-dev-guide-sidebar-nesting.md)). Chapter 2 pages sit at the section root, not in a chapter folder.
- **Skill:** shape is [site-content-expansion 01](../site-content-expansion/issues/01-pdf-to-md-skill-shape.md). Write-up and proving slice are [22](./issues/22-write-pdf-to-md-skill-and-prove-slice.md).
- **Settings:** `source-material/verbatim-extracts/sdk83pguide/settings.md`.

## Decisions so far

- [Write the PDF-to-Markdown skill and prove it](./issues/22-write-pdf-to-md-skill-and-prove-slice.md) — skill + extras + settings exist; slice 51–66, 114–122, 142–146 accepted.
- [How a verbatim extract becomes a site page](./issues/23-verbatim-extract-publish-path.md) — waiting room, then move. Fonts deferred ([24](./issues/24-sdk83pguide-character-fonts.md)).
- [Nest the dev-guide sidebar to the PDF TOC](./issues/25-dev-guide-sidebar-nesting.md) — nested menu; Chapter 2 folder gone.

## Not yet specified

- Fate of leftover `scripts/pdf-*.sh` helpers ([21](./issues/21-leftover-sdk-conversion-scripts.md))
- Whether/how to publish the character-font appendices ([24](./issues/24-sdk83pguide-character-fonts.md))
