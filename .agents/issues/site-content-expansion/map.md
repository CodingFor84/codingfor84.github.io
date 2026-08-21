# Map: Site content expansion

Label: `wayfinder:map`

## Destination

A **sequenced content roadmap** at [roadmap.md](./roadmap.md) that locks order, approach, licensing posture, and scope for expanding the VitePress site — so later sessions can execute without re-deciding the route. This map does **not** deliver the content itself.

## Notes

- **Domain**: TI-84+ (monochrome Z80) programming docs site; see [`.agents/CONTEXT.md`](../../CONTEXT.md).
- **Site identity**: hybrid — official PDFs get **faithful conversion**; community sources are **archived offline first**, then **published** only when justified, with **curated rewrite** decided **case-by-case per source**.
- **Hardware**: monochrome TI-83+/84+ primary; CE only when clearly labeled.
- **Sequencing principle**: tooling first → in-flight official work → endangered archives → research-backed community streams.
- **Official conversion stream**: both `83psysroutines.pdf` → `content/tios-system/` and `sdk83pguide.pdf` → `content/ti-84-asm/dev-guide/` (**dev guide**), under one fidelity track.
- **Dev-guide sidebar** ([25](../dev-guide/issues/25-dev-guide-sidebar-nesting.md)): nest closer to the PDF TOC; drop the Chapter 2 heading and folder. Implemented.
- **First executable mile after wayfinding**: PDF→Markdown skill shape is decided ([01](./issues/01-pdf-to-md-skill-shape.md)); write-up and proving slice are [22](../dev-guide/issues/22-write-pdf-to-md-skill-and-prove-slice.md).
- **Dev-guide tickets** 21–25 moved to [dev-guide](../dev-guide/map.md).
- **Archives path**: `source-material/archives/<source>/`.
- **Roadmap output path**: `.agents/issues/site-content-expansion/roadmap.md`.
- **Skills**: `/grilling`, `/domain-modeling`, `/research`; existing PDF learnings in `.agents/instructions/pdf-sdk83pguide-conversion.instructions.md` and `scripts/pdf-*.sh`.
- **Known state (charting session)**: ~534 tios-system pages but many thin (`<25` lines common); sdk83 Ch2 has known stubs (graphing, indicators, error-handlers, missing figs); ti-basic section largely empty in nav.
- **Dual audience**: docs must work well for **humans and agents**; a local repo copy should give agents easy access to the same material (ticket 18).
- **tibasicdev archive preference (human, 2026-08-12)**: live site still up (unmaintained notice); **full original-site archive** is the goal; GitHub mirror is secondary (clunky). Existing **wget2** scrape needs verification (ticket 15) before method is locked on ticket 10.
- **Parking lot**: deferred detail dumps live in [parking-lot.md](./parking-lot.md) — promote into tickets/roadmap when sharp.
- **Plan, don't do**: resolve decisions only; do not implement conversions/scrapes inside this map unless a **task** ticket explicitly unblocks a decision.

## Decisions so far

- [Research Z80 assembly reference candidates](./issues/02-z80-reference-candidates.md) — link-out Zilog/ClrHome/WikiTI/Sean Young; publish only curated TI subset; archive offline; not RGBDS
- [Research WikiTI hooks landscape](./issues/04-wikiti-hooks-landscape.md) — 24 monochrome hooks (WikiTI primary; absent from official PDFs); archive + curated rewrite; primer→input→parser→UI→graph stream
- [Research OmniMaga/Cemetech gems](./issues/05-omnimaga-cemetech-gems.md) — thin yes: consider publish Doors CS mono hybrid/shell SDK (curated); optional Axe if scope; archive Hot Dog/Learn@Cemetech/Omni attachments; no bulk forums/hooks-as-WikiTI-replacements
- [Research tibasicdev.wikidot archive surface](./issues/03-tibasicdev-archive-surface.md) — ~3.1k pages + assets; CC BY-NC 2.5; research suggested GitHub dump clone — **human override: prefer full original-site archive (wget2 path); GitHub dump secondary** (see parking-lot + ticket 15)
- [Official conversion gap inventory](./issues/06-official-conversion-gap-inventory.md) — sysroutines coverage complete (533/533); short pages mostly real; SDK Ch2 still has stubs + 14 missing figs; nothing after Ch2 is on the site yet
- [PDF-to-Markdown skill shape](./issues/01-pdf-to-md-skill-shape.md) — general shared skill + project-specific PDF conversion rules + PDF-specific settings; verbatim extract under `source-material/verbatim-extracts/`; no skeleton pass; prove on sdk83pguide PDF pages 51–66, 114–122, 142–146
- [Write the PDF-to-Markdown skill and prove it](../dev-guide/issues/22-write-pdf-to-md-skill-and-prove-slice.md) — skill + extras + settings exist; slice 51–66, 114–122, 142–146 accepted. What broke: text-column list indent (including figures), SVG table grids, two blank lines between tables, fence-in-list indent, YAML quotes. Later: drawn figures are cropped SVG (`crop_figure.py`, white fill); 528-wide screenshot canvas is in the original embed and gets `--trim`. Project-only: hanging `-|-`, VitePress notes, `asm`/4-space, `<kbd>` keys. `/temp` preview retired after ticket 23.
- [How a verbatim extract becomes a site page](../dev-guide/issues/23-verbatim-extract-publish-path.md) — **waiting room, then move**. Live SDK pages are the verbatim extract under `content/ti-84-asm/dev-guide/<chapter>/`. Old early conversion deleted. Fonts deferred ([24](../dev-guide/issues/24-sdk83pguide-character-fonts.md)).
- [Licensing and attribution playbook](./issues/07-licensing-attribution-playbook.md) — NC site; host both TI PDFs with credit; facts vs rewrite; ask living authors; no third-party programs on the site; ToS/robots not a bar; commit only if the content license allows, except stricter-license files stay local-only and go in `flagged.md`

## Not yet specified

- Exact first tibasicdev **publish** slice after full **offline archive** (→ ticket 10; method refined by 15)
- C programming section depth/toolchains (→ ticket 16; parking-lot)
- Footer link set and “where to find more” inventory (→ ticket 17)
- Agent-facing conventions beyond “local markdown works” (→ ticket 18)
- Comment system provider/moderation (→ ticket 19)
- Correction intake channel (email form vs issues vs both) (→ ticket 20)
- Whether Axe docs are in monochrome scope (gated by Omni/Cemetech research)
- Doors CS SDK permission path before any publish (see ticket 05 research)
- Whether/how to publish sdk83pguide character-font appendices (→ [dev-guide 24](../dev-guide/issues/24-sdk83pguide-character-fonts.md))
- Fate of leftover `scripts/pdf-*.sh` helpers after the skill exists (→ [dev-guide 21](../dev-guide/issues/21-leftover-sdk-conversion-scripts.md); unblocked now that 01 is resolved)
- CE labeling convention detail (banner? path prefix? frontmatter?)
- How to handle multi-author wiki history and orphan pages in archives
- Diagram/image pipeline unification across official PDFs and wiki assets
- Hosting/size policy if archives are large (LFS, submodule, external)

## Out of scope

- Building a separate app (not VitePress content/docs)
- First-class TI-84+ CE / eZ80 documentation as equal to monochrome in this effort
- Bulk republishing of forums as a full mirror on the live site
- Changing original `source-material/` conversion dumps except via deliberate archive additions under `archives/`
- Treating the tibasicdev **GitHub** HTML mirror as the primary archival source (secondary/gap-fill only)
