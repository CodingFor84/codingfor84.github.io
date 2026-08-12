# Research WikiTI hooks landscape

Type: research
Status: resolved
Blocked by:

## Question

What OS-hook and related undocumented system material exists on **WikiTI** (`wikiti.brandonw.net`) that is high value for monochrome TI-83+/84+, and how is it organized?

Capture:

1. Entry points for hooks / interrupts / bcalls / flags that are community-discovered rather than in TI’s official PDFs
2. Approximate volume and quality (stub vs detailed)
3. License/reuse signals and author attribution norms
4. Overlap vs contradiction risk with `sdk83pguide` / `83psysroutines` official conversion
5. Suggested grouping for a future site section (names only — no IA decision yet)

Write findings to `.agents/issues/site-content-expansion/research/wikiti-hooks-landscape.md` with citations. Resolve with a prioritized shortlist of hook topics worth planning as a content stream.

## Answer

Full write-up: [research/wikiti-hooks-landscape.md](../research/wikiti-hooks-landscape.md).

**Organization:** WikiTI 83+ family is address-keyed (`83Plus:Hooks:9Bxx`, same for BCALLs/Flags/Ports/RAM). Hooks: **24** complete monochrome pages + [OS:Hooks](https://wikiti.brandonw.net/index.php?title=83Plus:OS:Hooks) primer + Catalog combo; adjacent: Interrupts (no OS IRQ hooks → IM2), ~37 hook BCALLs, `sysHookFlg*`, ~80 ports, ~28 OS-info pages, ~454 BCALLs mixed official/undoc.

**Volume/quality:** Hook set is **small & mostly solid** (Parser/Font/Menu/Catalog/Localize/input stack detailed; Silent Link/Link Activity thinner; many Disable BCALL redlinks). BCALL corpus large/mixed.

**License:** [WikiTI:Copyrights](https://wikiti.brandonw.net/index.php?title=WikiTI:Copyrights) — **no CC/content license**; cite sources; no OS disassembly. Credits sections common. → archive offline; publish only curated rewrite.

**vs official:** Repo `sdk83pguide`/`83psysroutines` extracts have **~zero hook docs** — WikiTI is primary for hooks/interrupts/ports depth. Overlap on documented BCALL/flag *symbols*; contradiction risk mainly **misnaming** and **OS version** (e.g. USB hook 2.30+, token-hook convention changes).

**Prioritized shortlist for a content stream:**
1. Hooks primer (install/chain/`.db $83`)
2. Input: Raw Key, GetCSC, Homescreen, Cursor
3. Parser + Token
4. UI: Menu, Font, Catalog
5. Graph family (Graph/Regraph/Y=/Window/Trace/Graphics)
6. Link/USB (version-gated)
7. App Change, Library/OpenLib, Localize, Help, cxRedisp
8. Support: Interrupts/IM2, hook flags, VersionDifferences

**Section names only:** OS Hooks; Hook Primer; Input/Parser/UI/Graph/Link-and-USB Hooks; Interrupts (IM2); System Flags; Community BCALLs; Hardware Ports; OS Version Differences.

**CE:** only ~2 stub hook pages — label separately; not the value prop.
