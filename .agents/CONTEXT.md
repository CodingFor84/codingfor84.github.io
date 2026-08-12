# Coding for TI84

Domain language for the TI-84+ programming documentation site and its content-expansion planning.

## Language

**Official source**:
A Texas Instruments primary document (especially `sdk83pguide.pdf` and `83psysroutines.pdf`) treated as authoritative for faithful conversion.
_Avoid_: vendor PDF, TI manual (when you mean these SDK/sysroutines docs specifically)

**Community source**:
Third-party wiki, forum, or developer write-up (e.g. tibasicdev, WikiTI, Cemetech, OmniMaga) used as input for archive and optional curated publish.
_Avoid_: unofficial docs (too vague)

**Faithful conversion**:
Markdown that meets a coverage + fidelity gate against an official source: every section has a target page, no stub/thin stand-ins, no “see the source PDF” gaps for core content.
_Avoid_: complete conversion (ambiguous), full port

**Offline archive**:
A full preserved dump of a community source under `source-material/archives/<source>/`, not necessarily published on the site.
_Avoid_: backup, scrape (scrape is the act; archive is the result)

**Publish**:
Material that appears in VitePress `content/` and is reachable from site navigation.
_Avoid_: ship, go live (when you mean “on the docs site”)

**Curated rewrite**:
Editorial rewrite of community material into site voice/structure with attribution — default shape is decided per source, not globally.
_Avoid_: mirror, dump, port

**Content stream**:
A major line of work on the site content expansion roadmap (e.g. official conversion, PDF skill, tibasicdev archive).
_Avoid_: workstream (unless speaking generically outside this effort)

**Coverage + fidelity gate**:
Done-criteria for official conversion: section coverage, non-stub density, no forbidden gap phrases, sample page review against the PDF, residual cleanup ticketed or closed.
_Avoid_: LGTM, finished (without the gate)
