# OmniMaga / Cemetech gem candidates (monochrome TI-83+/84+)

Research for [issues/05-omnimaga-cemetech-gems.md](../issues/05-omnimaga-cemetech-gems.md).  
Scope: durable tutorials, reference tables, hook write-ups, memory maps, guides worth **planning** as publish candidates — **not** a full forum mirror.  
Out of scope: implementing site content; bulk scrape of forum threads.

---

## Executive recommendation

| Lean | What |
| --- | --- |
| **Yes — thin shortlist only** | A few **structured secondary docs** (not forum chatter) are worth roadmap attention. Neither site is a WikiTI/tibasicdev-class encyclopedia. |
| **Top publish candidate** | **Doors CS monochrome Hybrid BASIC + ASM SDK** at [dcs.cemetech.net](https://dcs.cemetech.net/) — consolidated xLIB / Celtic III / PicArc / DCSB / partial Omnicalc + program headers. Official PDFs omit this; tibasicdev/WikiTI cover pure OS better than shell hybrid APIs. |
| **Optional publish (scope-gated)** | **Axe Parser** command/ref ecosystem (Omni project hub + mirrored `Commands.html` + ClrHome guide) if the site wants a monochrome *language beyond* TI-BASIC/Z80. |
| **Archive priority** | OmniMaga tutorial boards + library-doc attachments (availability risk); DCS SDK wiki snapshot; selective Cemetech sticky/reference posts. Prefer **static** `dcs.` / `learn.` hosts over Anubis-gated forum HTML. |
| **Do not plan as publish sources** | Bulk Omni/Cemetech forums; Manning books (commercial); Learn@Cemetech as *primary* (mostly mirrors of TIBD / z80 Heaven with extra reuse restrictions); tools (SourceCoder, jsTIfied). |
| **Hooks / memory maps** | No Omni/Cemetech-native durable maps that beat **WikiTI** (hooks, RAM, ports) or **official** `83psysroutines` / sdk guides. Forum hook threads = Q&A fragments → ignore for publish. |

**Bottom line for roadmap research track:** plan **one hybrid-BASIC/shell-SDK stream** (archive DCS docs → curated rewrite case-by-case); optionally **Axe** if IA allows; treat both forums as **discovery + archive-of-last-resort**, not content pipelines.

---

## How these sites differ from primary refs

| Source class | Role | Mono 83+/84+ fit |
| --- | --- | --- |
| Official PDFs (`sdk83pguide`, `83psysroutines`) | OS entrypoints, app model, TI-endorsed APIs | Core truth for TIOS |
| WikiTI | Hardware, ports, hooks, BCALLs, RAM | Core low-level truth |
| tibasicdev | Pure TI-BASIC commands/routines | Core high-level truth |
| **Cemetech** | Active community + **Doors CS** product docs + Learn@Cemetech wiki + file archives + tools | Strong **hybrid/shell** layer; forum Q&A; CE weight growing |
| **OmniMaga** | Project-centric SMF forum (Axe, Grammer, games, offtopic culture) | Strong **Axe / alt-language** culture; Hot Dog ASM series; less formal reference |

Neither replaces WikiTI/tibasicdev for OS/BASIC encyclopedias. Value is **what those skip**: hybrid libraries, shells, alt compilers, pedagogy packages hosted or discussed in-community.

---

## Access / archival constraints (operational)

| Host | Notes | Citation |
| --- | --- | --- |
| `www.cemetech.net` forum | **Anubis** proof-of-work bot gate; automated fetch often fails with JS challenge | [Cemetech Anubis interstitial](https://www.cemetech.net/.within.website/) pattern observed on topic URLs |
| `dcs.cemetech.net` | Static-ish product/SDK wiki; **fetchable** without Anubis in this research pass | [DCS main](https://dcs.cemetech.net/), [SDK](https://dcs.cemetech.net/SDK/) |
| `learn.cemetech.net` | MediaWiki; fetchable; explicit multi-license footer | [Main Page](https://learn.cemetech.net/index.php/Main_Page) |
| `www.omnimaga.org` | SMF forum; intermittent fetch failures this session; Reddit reports registration friction (2025) | Home/news still indexed; treat as **availability-risk** archive target |

Sampling is enough for planning; full-forum mirror remains out of scope and is actively hostile on Cemetech’s main domain.

---

## Candidate matrix

### 1. Doors CS 7 monochrome Developers’ SDK + Manual — **top gem**

| Field | Detail |
| --- | --- |
| **What** | Online SDK for **Doors CS 7** (TI-83+/84+ mono shell): [SDK hub](https://dcs.cemetech.net/SDK/), [Mono BASIC libraries](https://dcs.cemetech.net/SDK/Mono/BASIC/) (xLIB, Celtic III, PicArc, Omnicalc partial, **DCSB**), ASM headers (Ion/Mirage/DCS program headers, shell expansions, APs), user manual (e.g. [Quick Start](https://dcs.cemetech.net/Manual/Quick_Start_Guide/)). Self-contained SDK packages historically include PDF manual + tools ([SDK release news](https://www.cemetech.net/news/2010/8/403/_/doors-cs-7-sdk-released)). Source open on GitHub: [KermMartian/Doors_CS_7](https://github.com/KermMartian/Doors_CS_7). |
| **Why it complements official / WikiTI / tibasicdev** | Official PDFs document **TI-OS**, not community hybrid libraries. WikiTI documents hooks/BCALLs/hardware, not `real(` / `det(` / `sum(` hybrid APIs. tibasicdev is pure BASIC-first; hybrid coverage is incomplete vs DCS’s **one place** that ships xLIB+Celtic+PicArc+DCSB together and documents detection (`det([[42` → 42 / 0 / 1337) — see [DCSB page](https://dcs.cemetech.net/SDK/Mono/BASIC/DCS/)). ASM header formats for shells are practical “how programs appear in the ecosystem” material missing from TI guides. |
| **License / permission signals** | **Docs wiki:** no clear CC/GFDL footer observed on sampled SDK pages — treat as **© Christopher Mitchell / Cemetech product docs** until clarified. **Source code:** custom BSD-like license requiring express written permission for ≥400 lines of original source; smaller excerpts need attribution ([GitHub README license block](https://github.com/KermMartian/Doors_CS_7)). **Implication:** offline archive for reference OK under project policy; **wholesale republish of SDK pages needs permission**; **curated rewrite** of hybrid API facts + cite DCS is the publish path. |
| **Effort class** | **Archive:** Low–medium (static HTML tree + optional SDK zip/PDF from ticalc/Cemetech archives). **Curate/publish:** Medium (normalize tables, map token entrypoints, cross-link to pure BASIC/OS pages; separate CSE/CE material). |
| **Recommendation** | **Consider publish** (hybrid BASIC + shell program packaging) after archive + permission check. **Not** full DCS user manual as site product (shell marketing/howto — link-out). |

**Sample durable surface (mono):**

- [xLIB](https://dcs.cemetech.net/SDK/Mono/BASIC/XLib/) — graphics/LCD helpers via `real(`  
- [Celtic III](https://dcs.cemetech.net/SDK/Mono/BASIC/Celtic/) — program/VAT/binary edit via `det(`  
- [DCSB](https://dcs.cemetech.net/SDK/Mono/BASIC/DCS/) — GUI/mouse/stack/CALCnet helpers via `sum(`  
- [ASM Program Header](https://dcs.cemetech.net/SDK/Mono/Asm/Header/) — DCS/Ion-style headers  

CSE/CE SDK branches exist under same site — **label/exclude** for monochrome-primary roadmap.

---

### 2. Learn @ Cemetech (`learn.cemetech.net`)

| Field | Detail |
| --- | --- |
| **What** | MediaWiki billed as calculator programming help: TI-BASIC (incl. useful routines), **z80 Heaven import** (tutorials + appendices: free RAM, system flags, ports, opcodes, flash apps, interrupts, greyscale, sprites…), hybrid color beginner pages, CE C/ICE stubs. Entry: [Main Page](https://learn.cemetech.net/index.php/Main_Page); z80 index: [Z80:Main_Page](https://learn.cemetech.net/index.php/Z80:Main_Page); example TIBASIC content: [Useful Routines](https://learn.cemetech.net/index.php/TI-BASIC:Useful_Routines). |
| **Why complements** | Convenience **mirror + recovery path**, not unique primary research. Z80 Heaven material already flagged in [z80-reference-candidates](./z80-reference-candidates.md). TIBD pages are a 2016-era static import of tibasicdev (Cemetech staff have discussed this publicly in context of TIBD futures). Original useful-routines-style pages overlap tibasicdev community knowledge. |
| **License / permission signals** | Explicit on Main Page: **Category:TIBD** → **CC BY-NC-SA 2.0** (with TIBD admin permission at import); **Category:Z80 Heaven** → **GFDL** (with z80 Heaven admin permission); **other original pages** → **CC BY-NC-SA 2.0 + extra term: express written permission required to reproduce/remix more than one article**. NC + multi-page restriction = **awkward for commercial-ish or multi-page VitePress dumps**. |
| **Effort class** | **Archive:** Low–medium (MediaWiki dump or HTTrack). **Curate:** Prefer **primary** tibasicdev / z80-heaven / WikiTI rather than double-curating the mirror. |
| **Recommendation** | **Archive-only** as backup snapshot. **Ignore as independent publish stream** (except single-page fair cite). Prefer archiving tibasicdev and z80 Heaven at source. |

---

### 3. Axe Parser ecosystem (OmniMaga-centered; docs multi-host)

| Field | Detail |
| --- | --- |
| **What** | On-calc language for monochrome 83+/84+ (BASIC-like tokens, compiles toward ASM). OmniMaga hosts the **project community** (e.g. [Getting Started with Axe Parser](https://www.omnimaga.org/the-axe-parser-project/getting-started-with-axe-parser/)). Canonical-ish **command list** mirrored at [axe.eeems.ca/Commands.html](https://axe.eeems.ca/Commands.html) (v1.2.2: size/speed tables). Pedagogy: [ClrHome Ultimate Guide to Axe](https://clrhome.org/tutorials/axe/02/). Packages on ticalc (e.g. [Axe 1.2.2](https://www.ticalc.org/archives/files/fileinfo/456/45659.html) ships `Commands.html`). WikiTI stub: [Axe](https://wikiti.brandonw.net/index.php?title=Axe). |
| **Why complements** | Neither official PDFs nor pure TI-BASIC docs cover Axe. WikiTI is sparse on Axe language. Fills a large historical monochrome game/dev niche that pure “OS reference” sites skip. |
| **License / permission signals** | Omni forum posts = default author copyright. Command list travels with Axe distributions (author **Runer112** / community maintainers — treat as **software+docs copyright** unless license file says otherwise). ClrHome tutorials: site-level copyright; not free to wholesale republish without ask. |
| **Effort class** | **Archive:** Low for `Commands.html` + ticalc zip; medium for Omni project threads (HTML + attachments). **Curate/publish:** Medium–high if full language book; low if short “what is Axe + link to command list”. |
| **Recommendation** | **Consider publish** only if roadmap explicitly wants **alt monochrome languages**. Else **archive-only** + link-out. Not a substitute for TIOS/Z80 core track. |

---

### 4. Hot Dog’s *TI-83+ Z80 ASM for the Absolute Beginner* (OmniMaga)

| Field | Detail |
| --- | --- |
| **What** | Multi-lesson beginner ASM series hosted as an OmniMaga board with PDF/attachments (e.g. [old lessons attachments](https://www.omnimaga.org/hot-dog's-ti-83-z80-asm-for-the-absolute-beginner/hot-dog's-ti-83-z80-asm-for-the-absolute-beginner-old-lessons/), discussion threads). Also mirrored/discussed on Cemetech ([topic t=4699](https://www.cemetech.net/forum/viewtopic.php?t=4699)). Game-centric, absolute-beginner angle vs ASMin28Days’ structured nostub syllabus. Community notes mistakes / incomplete later lessons. |
| **Why complements** | Pedagogy alternative to [ASMin28Days](https://tutorials.eeems.ca/ASMin28Days/welcome.html) / z80 Heaven; not a reference encyclopedia. Complements by **teaching path**, not new RAM/hook truth. |
| **License / permission signals** | Author **Hot Dog** copyright on lessons; no open license found in sampling. Forum distribution ≠ relicense. |
| **Effort class** | **Archive:** Medium (many attachments + nested board). **Curate:** High if rewritten as modern path; do not paste unfinished lessons as site truth. |
| **Recommendation** | **Archive-only** (Omni availability risk). **Ignore for publish** unless author permission + heavy rewrite. Prefer ASMin28Days (GFDL) / curated TI subset for teaching. |

---

### 5. *Learn TI-83 Plus Assembly In 28 Days* (adjacent; not Omni/Cemetech-owned)

| Field | Detail |
| --- | --- |
| **What** | Classic 28-lesson nostub ASM syllabus by **Sean McLaughlin**. Primary archive: [ticalc 83pa28d.zip](https://www.ticalc.org/archives/files/fileinfo/268/26877.html). Live mirror: [tutorials.eeems.ca/ASMin28Days](https://tutorials.eeems.ca/ASMin28Days/welcome.html). Cemetech hosts long **update/modernization discussion** ([t=9275](https://www.cemetech.net/forum/viewtopic.php?t=9275)), not the canonical text. |
| **Why note here** | Cultural “gem” of both communities; roadmap Z80 track already covers teaching refs. |
| **License** | **GFDL 1.2+** with invariant section “Welcome” ([lawyer.html](https://tutorials.eeems.ca/ASMin28Days/ref/lawyer.html); zip `readme.txt` / `gfdl.html`). |
| **Recommendation** | **Link-out + offline archive** of the zip; GFDL full-host is awkward for non-GFDL site (same caution as Sean Young undoc PDF). **Not** an Omni/Cemetech publish candidate per se. |

---

### 6. Manning books by Christopher “Kerm Martian” Mitchell

| Field | Detail |
| --- | --- |
| **What** | *Programming the TI-83 Plus/TI-84 Plus* and *Using the TI-83 Plus/TI-84 Plus* — commercial books promoted via Cemetech ([news](https://www.cemetech.net/news/2012/9/531/_/programming-the-ti-83-plusti-84-plus-published), [project](https://www.cemetech.net/projects/item.php?id=40)). Hybrid BASIC chapter aligns with DCS libraries. |
| **License** | **Publisher copyright (Manning)** — not free to republish. |
| **Recommendation** | **Ignore** for archive/publish of prose. **Link-out** as paid pedagogy only. |

---

### 7. Omnicalc manual (Detached Solutions; Omni attachment mirror)

| Field | Detail |
| --- | --- |
| **What** | Classic hybrid App adding homescreen/BASIC functions. Manual: [detachedsolutions.com/omnicalc](https://detachedsolutions.com/omnicalc/manual/functions.php); Omni has historically mirrored PDF via “all library documentations” thread attachments (search hit: Omnimaga attach 10138). Partial DCS compatibility documented on DCS BASIC page. |
| **Why complements** | Hybrid function set beyond pure TI-BASIC; historical importance. |
| **License** | Detached Solutions product docs — all rights reserved unless stated. |
| **Recommendation** | **Archive-only** (prefer primary Detached Solutions + ticalc). Partial coverage under DCS hybrid publish stream if rewritten. **Ignore** as Omni-unique content. |

---

### 8. Grammer (Xeda; Omni discussion)

| Field | Detail |
| --- | --- |
| **What** | Alternate monochrome language (Xeda); Omni French/English tutorial threads (e.g. “Un Tuto Pour Grammer”). Docs primarily ship with software / author posts, not a polished multi-host wiki. |
| **Recommendation** | **Archive-only** if collecting alt languages; **ignore** for core publish unless Axe-class demand appears. |

---

### 9. Forum technical threads (hooks, syscalls, “good tutorials”)

| Field | Detail |
| --- | --- |
| **Examples** | Flash apps & hooks ([Cemetech t=16128](https://www.cemetech.net/forum/viewtopic.php?t=16128)); countless “which tutorial?” threads pointing to ASMin28Days / Hot Dog / TI PDFs; Axe optimization mega-threads on Omni. |
| **Why not gems** | Ephemeral Q&A; best facts usually already on **WikiTI** or official PDFs. Extraction cost high under Anubis / SMF noise. |
| **Recommendation** | **Ignore** for publish. Optional **archive-only** of a curated sticky list later if time — not roadmap-critical. |

---

### 10. Tools (SourceCoder, jsTIfied, downloads archives)

| Field | Detail |
| --- | --- |
| **What** | [SourceCoder 3](https://www.cemetech.net/sc/), emulators, program archives. |
| **Recommendation** | **Ignore** for *content* roadmap (tools ≠ docs). May link from “getting started” later. |

---

## OmniMaga vs Cemetech: publish yield

| Dimension | OmniMaga | Cemetech |
| --- | --- | --- |
| Best durable mono material | Axe project culture; Hot Dog ASM series; library PDF attachments | **DCS hybrid/shell SDK**; Learn@Cemetech mirrors; active file archive |
| Hooks / memory maps | Weak vs WikiTI | Weak vs WikiTI |
| Pure TI-BASIC | Forum Q&A | Learn@Cemetech TIBD mirror + routines; secondary to tibasicdev |
| Risk | Host flakiness / lower activity signals | Forum scrape blocked (Anubis); docs subdomains OK |
| Publish yield | Low (archive Axe/Hot Dog) | **Medium-low** (one strong SDK stream) |

**Note on “Cemetech acquiring Omni”:** [Omni news “Bringing the community together!”](https://www.omnimaga.org/news/bringing-the-community-together!/) is dated **2021-04-01** — treat as **April Fools / non-authoritative**, not a migration plan.

---

## Effort summary (archive vs curate)

| Item | Archive | Curate → site | Rec |
| --- | --- | --- | --- |
| DCS mono SDK + hybrid lib pages | Low–med | Med (rewrite tables) | **Consider publish** |
| DCS full user manual / screenshots | Low | Low value | Link-out / archive |
| Learn@Cemetech dump | Low–med | Prefer primaries | **Archive-only** |
| Axe Commands.html + guides | Low | Med if full language section | Scope-gated **consider publish** |
| Hot Dog lessons | Med | High (permission + fix) | **Archive-only** |
| ASMin28Days zip | Low | GFDL awkward | Link-out / archive (other ticket) |
| Manning books | n/a | Forbidden | **Ignore** |
| Bulk forums | High / hostile | Out of scope | **Ignore** |
| Hook mega-threads | Med | Low (WikiTI better) | **Ignore** |

---

## Shortlist for roadmap research track

1. **Yes — plan hybrid BASIC / Doors CS SDK stream**  
   Offline archive `dcs.cemetech.net` mono SDK → curated publish of library reference (xLIB, Celtic III, PicArc, DCSB, detection, shell headers). Seek permission or rewrite-only posture per licensing playbook ticket.

2. **Maybe — Axe (scope decision)**  
   If monochrome docs include alt languages: archive command list + Omni project intros; publish curated language overview + link to full command tables.

3. **Archive, don’t publish as-is**  
   Omni Hot Dog board; Omni library-doc attachments; Learn@Cemetech snapshot as TIBD/z80-Heaven backup.

4. **No**  
   Full forum mirrors; Manning books; treating Omni/Cemetech as OS/hook authorities over WikiTI/official PDFs.

---

## Citations (primary)

- [Doors CS main](https://dcs.cemetech.net/) · [Developers’ SDK](https://dcs.cemetech.net/SDK/) · [Mono BASIC](https://dcs.cemetech.net/SDK/Mono/BASIC/) · [xLIB](https://dcs.cemetech.net/SDK/Mono/BASIC/XLib/) · [Celtic III](https://dcs.cemetech.net/SDK/Mono/BASIC/Celtic/) · [DCSB](https://dcs.cemetech.net/SDK/Mono/BASIC/DCS/) · [ASM Header](https://dcs.cemetech.net/SDK/Mono/Asm/Header/)
- [Doors CS 7 source + license](https://github.com/KermMartian/Doors_CS_7)
- [Learn @ Cemetech Main Page (licenses)](https://learn.cemetech.net/index.php/Main_Page) · [Z80:Main_Page](https://learn.cemetech.net/index.php/Z80:Main_Page)
- [Axe Commands.html](https://axe.eeems.ca/Commands.html) · [Omni Getting Started with Axe](https://www.omnimaga.org/the-axe-parser-project/getting-started-with-axe-parser/) · [ClrHome Axe guide](https://clrhome.org/tutorials/axe/02/)
- [ASMin28Days welcome](https://tutorials.eeems.ca/ASMin28Days/welcome.html) · [GFDL notice](https://tutorials.eeems.ca/ASMin28Days/ref/lawyer.html) · [ticalc 83pa28d](https://www.ticalc.org/archives/files/fileinfo/268/26877.html)
- [Cemetech resources → Learn](https://www.cemetech.net/resources/) · [Programming book news](https://www.cemetech.net/news/2012/9/531/_/programming-the-ti-83-plusti-84-plus-published)
- Omni Hot Dog board paths under `omnimaga.org/hot-dog's-ti-83-z80-asm-for-the-absolute-beginner/`
- Related curated list (not Omni/Cemetech content): [TI-Toolkit/awesome-ti-docs](https://github.com/TI-Toolkit/awesome-ti-docs)

---

## Method notes

- Sampled durable hubs (`dcs.*`, `learn.*`, Axe mirrors, ASMin28Days) rather than bulk forum import.
- Cemetech forum HTML often blocked by Anubis; relied on search snippets + non-forum subdomains.
- OmniMaga full-page fetch often failed; used search index hits + known stable paths.
- CE/CSE material on DCS/Learn noted only to **exclude** from monochrome primary stream.
