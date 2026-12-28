# Research: tibasicdev.wikidot.com archive surface

Date: 2026-08-12  
Method: sampling + public metadata only (no full live scrape). Primary measurements from live `sitemap.xml` and the community GitHub mirror tree.

## Executive summary

| Dimension | Estimate |
| --- | --- |
| Live sitemap URLs | **~3,099** unique page paths |
| Wikidot source dump (Aug 2025) | **~3,206** `.txt` pages (~4.9 MB markup) |
| Attached files in dump | **~3,145** blobs (~**171 MB**) |
| Community GitHub repo size | API `size` ≈ **124 MB**; sum of blob sizes ≈ **250 MB** (dedup/pack differences) |
| Published static MD mirror | **~1,209** Markdown pages (+ subset of assets under `docs/`) |
| License (site default) | **CC BY-NC 2.5** |
| Urgency | **High historically, medium now**: site closed Aug 2025; full content+file backup already public |

**Bottom line:** A “full offline mirror” of content + images + ZIP/`.8xp` is already largely solved by cloning [tibasicdev/tibasicdev.github.io](https://github.com/tibasicdev/tibasicdev.github.io) (`2025-08-01/source` + `2025-08-01/files`). Prefer that over live Wikidot scraping — Wikidot ToS **forbids automated use** of the service, and the live site is decaying / read-only.

---

## 1. Site structure

### Product identity

- **Name:** TI-Basic Developer (TI\|BD)
- **URL:** http://tibasicdev.wikidot.com/ (also https variants via Wikidot)
- **Host:** Wikidot free wiki platform
- **Focus:** Community TI-BASIC documentation (command reference, techniques, optimization, starter kits), plus program archives, member pages, news, forums/chat (community features now closed)

### Major sections / namespaces

From live sitemap path analysis (~3,099 unique paths) and the Aug 2025 source dump (~3,206 pages; namespaces align):

| Area | Namespace / prefix | Approx. pages | Role |
| --- | --- | --- | --- |
| Z80 TI-83/84 docs (default) | bare slugs | ~870–875 | Command pages, techniques, routines, hubs |
| 68k BASIC (TI-89/92+/V200) | `68k:` | ~300 | Parallel command reference + SK (out of monochrome scope) |
| Starter Kit (Z80) | `sk:` | ~66 | Progressive tutorial |
| Nspire | `nspire:` | ~35 | Small parallel section (out of scope) |
| Program listing pages | `archive:` | ~165 | Program metadata/pages |
| Archive downloads (meta pages) | `archivefile:` | ~316 | File-attachment pages for downloads |
| Archive screenshots | `archiveimage:` | ~162 | Image-attachment pages |
| Archive category/index | `archives:`, `archive-categories:` | ~150 | Genre indexes, FAQ, etc. |
| Did You Know | `dyk:` | ~80 | Short tips (compiled in mirror) |
| News | `news:` | ~199 | Site news posts |
| Members | `member:` | ~194 | Profiles |
| Forum leftovers / board system | `board:`, `post:`, `forum`, `forum/*` | ~200+ | Community posts / categories |
| Includes / templates / CSS / nav | `inc:`, `template:`, `css:`, `nav:`, `system:` | ~120 | Scaffolding, not reader content |
| ASM helpers | `asm:`, `84ce:`, `84cse:`, `z80:` | few | Shells/libs/hexcodes notes |
| Challenges, portable, projects, pages | various | ~90 | Secondary content |
| Deleted | `deleted_*` in dump | ~91 | Present in backup only |

**Rough content-ish count (excl. pure infra):** ~1,800 paths if including archive listings; **~1,200** if matching the published MD selection (default + 68k + sk + nspire + asm).

### Key hubs (navigation entry points)

| Hub | URL | Notes |
| --- | --- | --- |
| Home | http://tibasicdev.wikidot.com/home | Primary landing; shutdown banner on every page |
| Command index | `/command-index`, `/command-index-bw`, `/command-map` | Z80 command catalog |
| Starter Kit | `/starter-kit`, `/sk:introduction`, … | Tutorial spine |
| Sitemap (hierarchical) | `/sitemap` | TI-83 section tree (human) |
| XML sitemap | http://tibasicdev.wikidot.com/sitemap.xml | Machine list used for counts |
| Catalog / commands | `/catalog`, `/commands` | Discovery |
| Optimization cluster | `/optimize`, `/optimize-*`, `/optimization` | Technique set |
| Routines / techniques | `/routines`, `/techniques`, … | Community algorithms |
| Compatibility / tokens | `/compatibility`, `/tokens`, `/one-byte-tokens` | Cross-cutting ref |
| Program archives home | `/archives`, `/archive:_home` | **Community feature closed** (Aug 2025) |
| 68k / Nspire homes | `/68k:home`, `/nspire:home` | Other platforms |
| Downloads | `/downloads` | Tools/manuals (some large ZIPs) |
| License note on pages | footer CC BY-NC 2.5 | Per-page default |

Human hierarchical sitemaps also exist for 68k and Nspire: `/68k:sitemap`, `/nspire:sitemap`.

### Hardware scope vs this repo

- **Primary value for monochrome TI-83+/84+:** default namespace + `sk:` + techniques/optimization/routines + limited `asm:` notes.
- **Usually out of scope for publish:** `68k:`, `nspire:`, CE-specific archive programs, member/news/forum.
- **Archive-only value:** full dump including archives and scaffolding for preservation.

---

## 2. Asset types

Measured from GitHub tree `2025-08-01/files/` (~3,145 blobs, ~171 MB):

| Type | Count (approx.) | Bytes (approx.) | Role |
| --- | --- | --- | --- |
| `.png` | 1,174 | ~11.8 MB | Command icons, screenshots, UI chrome |
| `.gif` | 1,059 | ~51.4 MB | Animated demos, token/command illustrations (common on command pages) |
| `.zip` | 528 | ~73.9 MB | Program packs, tools (largest bulk) |
| `.8xp` | 199 | ~0.3 MB | TI-83+/84+ programs |
| `.bmp` / `.jpg` / `.tiff` / `.heic` | ~70 | ~10+ MB | Misc images |
| `.pdf` | 13 | ~13.3 MB | Manuals / docs attachments |
| `.8xg` / `.8xk` / `.8xu` / `.8xv` / `.8xi` / `.83p` | ~20+ | ~1 MB+ | Other calc variable/OS/group formats |
| `.rar` / `.7z` / `.gz` | ~12 | ~3+ MB | Alternate archives |
| Oddities | few | varies | `.swf`, `.mov`, `.exe` (tiny), fonts, etc. |

**Attachment layout:** per-page directories under `2025-08-01/files/<page-id>/` (~1,246 page dirs). Program downloads often live under `archive_*` / `archivefile_*` pages.

**CSS/JS for content fidelity:**

- Wikidot chrome CSS/JS is **not** required to preserve article meaning.
- Site-specific `css:*` pages exist (~6) for forum/theme tweaks — low priority for offline docs.
- Math/code were Wikidot modules (`[[math]]`, `[[code]]`); the GitHub `build.py` converts these to Markdown/fenced code/MathJax-style `$$`.
- Live pages depend on Wikidot includes (`inc:command`, etc.) for command headers; the dump stores expanded or include-source form convertible by `build.py`.

**What “full offline” should include**

1. All Wikidot page sources (or rendered HTML/MD)
2. All file attachments (images + ZIP/8xp/etc.)
3. Optional: page title map (`titles.json` exists on mirror)
4. Optional: forum threads — **partially** present as `post:`/`board:` wiki pages; classic Wikidot forum may not be complete as independent HTML
5. Not required: Wikidot platform JS, ads, account pages

---

## 3. Technical scrape / export constraints

### robots.txt (live)

Fetched 2026-08-12:

```
Sitemap: http://tibasicdev.wikidot.com/sitemap.xml
User-agent: voltron
Disallow: /
```

- Effectively **allows** all agents except `voltron`.
- Sitemap is the authoritative URL inventory.

### Wikidot Terms of Service (critical)

From https://www.wikidot.com/legal:terms-of-service — prohibited usage includes:

> **any automated use of the Services that is not officially available**; this includes **reading**, posting or changing any Content… (RSS feeds excepted)

Implications:

- **Bulk live scraping of Wikidot is ToS-disallowed**, even though robots.txt is open.
- Prefer non-live sources: existing dump, GitHub clone, Internet Archive, manual browser save of gaps.
- If a live request is unavoidable (title check, single missing file), keep it human-scale and sparse. The official mirror’s `build.py` used `time.sleep(0.5)` when hitting live pages for titles only.

### Auth / access

- Content is **public**; no login required for reading.
- Site is **read-only** as of Aug 2025 (no community edits).
- Forums, chat, and program-archive **features closed**; pages may still exist or show farewell/redirect messaging.
- Shutdown banner on pages points users to Cemetech and TI-Planet.

### Export / official dump options

- Wikidot has no general public “download whole site” for arbitrary third parties.
- Site owners/admins can sometimes export; the **Aug 2025 backup already did** (internal Wikidot format → committed as `2025-08-01/source/*.txt`).
- Community mirror documents: *“backup of all content pages was (finally) extracted in August 2025”* — https://github.com/tibasicdev/tibasicdev.github.io

### Rate limits / fragility

- Wikidot hosting is described by TI\|BD maintainers as **decaying** / precarious.
- No published crawl-delay on robots.txt, but aggressive crawling risks IP blocks (Wikidot ToS also allows IP blocking) and worsens a fragile host.
- Some fetches redirect heavily (tooling hit redirect loops on a few paths).

### Existing machine-readable inventories

| Source | Use |
| --- | --- |
| `sitemap.xml` | ~3.1k live URLs |
| `2025-08-01/source/` | Full page source inventory |
| `titles.json` | Filename → title map (~130 KB) |
| `docs/*.md` | Converted subset for web reading |

---

## 4. License / attribution signals

| Signal | Detail | Citation |
| --- | --- | --- |
| Default page license | “Unless otherwise stated, the content of this page is licensed under **Creative Commons Attribution-Noncommercial 2.5**” | Footer on content pages (e.g. command pages) |
| GitHub mirror LICENSE | Full **CC BY-NC 2.5 Generic** text | https://github.com/tibasicdev/tibasicdev.github.io/blob/main/LICENSE |
| Wikidot platform rights | Wikidot does **not** claim copyright of user content; limited license to host only | Wikidot ToS “Copyrighted materials” |
| Site license rule | Posting must be compatible with the wiki’s site license | Wikidot ToS “Copyright policy” |
| Program-specific licenses | Separate guidance page for **program** licenses authors should choose | http://tibasicdev.wikidot.com/copyrights |
| Attribution | BY requires credit; multi-author wiki → attribute “TI-Basic Developer contributors” + page URL + license link is practical |
| NonCommercial | **NC** restricts uses “primarily intended for or directed toward commercial advantage or private monetary compensation” | CC BY-NC 2.5 deed |

**Publish implications (for later licensing ticket):**

- Offline archival for preservation is generally aligned with community mirror practice and CC redistribution (non-commercial context).
- Republishing on a **non-commercial** docs site with attribution is the cleanest posture.
- **Commercial** packaging/sale of the wiki text would conflict with NC.
- **Program binaries** (`.8xp`/ZIP) may be under **author-chosen** licenses, not automatically CC BY-NC — treat as separate rights when publishing downloads.
- “Unless otherwise stated” means spot-check pages that rehost manuals/PDFs (some attachments are TI manuals / third-party tools).

---

## 5. Overlap with official TI PDF content (this project)

This repo’s official conversion stream:

- `83psysroutines.pdf` → `content/tios-system/` (OS routines, hooks, RAM)
- `sdk83pguide.pdf` → `content/ti-84-asm/dev-guide/` (ASM SDK)

| TI\|BD content class | Overlap with official PDFs | Notes for selective publish |
| --- | --- | --- |
| TI-BASIC **command reference** (Disp, getKey, …) | **Low** | Official PDFs are not a full BASIC language reference; TI\|BD is primary community BASIC encyclopedia |
| Token sizes / hex / compatibility notes | **Low–medium** | Complements SDK; verify against official where both exist |
| Optimization / techniques / routines | **None** | Pure community IP; high unique value |
| Starter Kit | **None** | Tutorial not in SDK PDFs |
| Memory/archive/basic OS behavior from BASIC POV | **Medium** | Conceptual overlap with system docs; rewrite carefully if both published |
| ASM shells/libs/hexcodes (`asm:`, xLIB, Celtic) | **Low** | Community libraries; not TI SDK prose |
| Program archives (games) | **None** | Software, not documentation |
| 68k / Nspire | **N/A** | Outside monochrome TI-84 focus |

**Repo state:** `content/ti-basic/` is essentially empty — largest structural gap vs TI\|BD’s strength.

**Selective publish stance (research only):** archive everything offline; publish curated BASIC/reference/technique slices, not bulk mirror of 68k/forums/binaries.

---

## 6. Urgency indicators

| Indicator | Status | Source |
| --- | --- | --- |
| Official closure | **Aug 2025** — forums, chat, archives closed; wiki read-only; redirect banner | TI\|BD pages; [Cemetech thread](https://www.cemetech.net/forum/viewtopic.php?t=20927) |
| Host risk | Wikidot “decaying for years” / precarious | Same |
| Community backup | **Exists:** https://tibasicdev.github.io/ + https://github.com/tibasicdev/tibasicdev.github.io | README: Aug 2025 internal-format dump → MD |
| Backup freshness | Dump dated **2025-08-01**; repo updated through **2026-07-21** (build/mirror fixes) | GitHub API |
| Missing pages | Maintainers note “certain missing pages” / rendering kinks | README + Cemetech |
| Wayback Machine | Likely has captures (not fully inventoried here); useful gap-fill only | — |
| Live site still online | Yes (as of research date), but **not a durable primary** | Sample fetches |

**Urgency today:** Risk of **total loss** is greatly reduced by the public dump. Remaining risks: GitHub org disappearance, incomplete forum HTML, attachment edge cases, live site vanishing before any gap-fill. **Still worth a local clone under `source-material/archives/tibasicdev/`** for project control — but this is **copy-existing-backup**, not emergency scrape.

---

## Size / complexity estimate

| Package | Approx. size | Complexity |
| --- | --- | --- |
| A. Git clone of community mirror (recommended baseline) | ~125–250 MB disk | **Low** — `git clone` |
| B. Local rearrange into `source-material/archives/tibasicdev/` | same | **Low** — path mapping + provenance note |
| C. Re-run / adapt `build.py` for MD subset | minutes–hours | **Medium** — already written |
| D. Live HTML scrape of Wikidot | 3k pages + assets; fragile | **High + ToS conflict** — avoid |
| E. Full forum reconstruction | unknown gaps | **High** — out of scope for docs site |
| F. Selective VitePress publish (later) | per-page editorial | **Medium–high** — licensing + rewrite bar |

**For monochrome TI-BASIC docs interest set only:** ~800–900 default pages + 66 SK + techniques ≈ **order of 1k pages of text**, plus a few thousand small GIFs/PNGs — manageable; ZIPs dominate bulk if archives included.

---

## Recommended archive approach sketch

*(Method decision deferred to grilling ticket `10-tibasicdev-archive-and-publish-plan`; this is a research sketch only.)*

1. **Primary:** Clone https://github.com/tibasicdev/tibasicdev.github.io into or vendor under `source-material/archives/tibasicdev/` (preserve `2025-08-01/source` + `files` + LICENSE + README provenance).
2. **Do not** bulk-scrape live Wikidot (ToS automated-use ban + fragile host).
3. **Define “full” for this project as:** all page sources + all attachments from the Aug 2025 dump; treat forums as best-effort (`post:`/`board:` pages if present).
4. **Gap-fill only if needed:** Internet Archive / rare manual downloads; document gaps rather than hammering Wikidot.
5. **Publish later, selectively:** prefer Z80 BASIC reference + SK + techniques; exclude or deep-link 68k/Nspire; hold program binaries behind license review; always CC BY-NC attribution.
6. **Coordinate with ticket 07** (licensing playbook) before any VitePress text lands.

---

## Citations

- Live robots: http://tibasicdev.wikidot.com/robots.txt  
- Live sitemap: http://tibasicdev.wikidot.com/sitemap.xml  
- Home / banner context: http://tibasicdev.wikidot.com/home  
- Example CC footer: e.g. http://tibasicdev.wikidot.com/archive (command page license line)  
- Program copyrights page: http://tibasicdev.wikidot.com/copyrights  
- Community mirror site: https://tibasicdev.github.io/  
- Community mirror repo: https://github.com/tibasicdev/tibasicdev.github.io  
- Mirror README / LICENSE / build.py: same repo `main`  
- Closure discussion: https://www.cemetech.net/forum/viewtopic.php?t=20927  
- Wikidot ToS: https://www.wikidot.com/legal:terms-of-service  
- Awesome-list pointer: https://github.com/TI-Toolkit/awesome-ti-docs  

---

## Sampling notes / limitations

- Did **not** download the full live site or clone the repo locally in this research pass; counts from sitemap parse + GitHub recursive tree API.
- Sitemap HTML conversion glued `lastmod` timestamps onto paths; cleaned with regex (validated against namespace totals matching source dump prefixes).
- Forum completeness beyond wiki `post:`/`board:` pages not verified.
- Wayback coverage not exhaustively checked.
