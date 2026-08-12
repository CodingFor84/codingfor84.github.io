# Z80 assembly reference candidates (TI-83+/84+ monochrome)

Research for [issues/02-z80-reference-candidates.md](../issues/02-z80-reference-candidates.md).  
Scope: high-quality sources for **Z80 opcodes / instruction set** suitable for a monochrome TI-83+/84+ docs site; integrate vs link-out trade-offs.  
Not in scope: implementing site pages (see grilling ticket 12).

---

## Executive recommendation

| Lean | What |
| --- | --- |
| **Link-out (primary external refs)** | Zilog UM0080 for official prose; ClrHome table for hex-grid lookup; WikiTI for flag/undoc depth; Sean Young PDF for undocumented behaviour |
| **Host curated subset (publish)** | Site-owned **TI-flavoured** cheat sheet: mnemonic groups used in calc asm, T-states, flags, TI caveats (IY/system flags, RST/`B_CALL`, clock 6/15 MHz, undoc half-index + SLL callouts) — rewrite from public facts + MIT tables, not a full dump of any wiki |
| **Offline archive** | ClrHome `opcode-table.json` (MIT); Zilog PDF for local verify; Sean Young PDF (GFDL); optional WikiTI/z80-heaven snapshots — **archive ≠ publish** |
| **Avoid as TI Z80 truth** | RGBDS/gbz80 and other Game Boy (SM83) refs without loud subset warnings |
| **Avoid wholesale republish** | Zilog manuals (corporate copyright); WikiTI content (no clear content license); full z80-heaven mirror |

**Why not full local host of a complete opcode encyclopedia:** official docs are copyrighted; community tables already exist and are maintained better elsewhere; site value is **TI-OS / hardware context**, not competing with ClrHome/WikiTI as a generic Z80 encyclopedia.

---

## TI-83+/84+ relevance baseline

Monochrome TI-83+/84+ use a **real Z80** (CMOS), not Game Boy SM83 or eZ80 (CE).

| Topic | Notes | Sources |
| --- | --- | --- |
| ISA | Full Z80 instruction set (documented + usual undocumented encodings that work on silicon) | Zilog UM0080; community undoc refs |
| Clock | TI-83+ ~**6 MHz**; 83+SE / 84+ **6 MHz or 15 MHz** (programmable). T-state tables are relative; wall time scales with clock | [WikiTI hardware history](https://wikiti.brandonw.net/index.php?title=83Plus:History_of_TI-8x_hardware); [CE toolchain hardware overview](https://ce-programming.github.io/toolchain/v10.1/static/hardware.html) (compares monochrome) |
| Wait states | Gate array can insert waits on LCD/RAM/flash; some 84+ LCD driver revisions need wait-state config for games — **platform timing ≠ bare Z80 datasheet** | WikiTI hardware history |
| OS constraints | **IY** conventionally points at system flags; **RST** used for frequent OS entry (with `B_CALL` macros); IM1/IM2 interrupt practices are TI-OS-specific | sdk83pguide / site `system-development-environment.md` |
| Undocumented ops | IXH/IXL/IYH/IYL, SLL/SL1, undoc flag bits X/Y, indexed-bit “also store to reg” forms are **CPU-real** and often useful on calcs; still non-portable / assembler-dependent | Sean Young; WikiTI; ClrHome |
| Not CE | TI-84+ CE is **eZ80** — different encoding space, timings, and docs. Keep any eZ80 material clearly labeled | CE toolchain hardware page |

---

## Candidate matrix

### 1. Zilog Z80 CPU User Manual (UM0080) — official

| Field | Detail |
| --- | --- |
| **URLs** | Primary: [https://www.zilog.com/docs/z80/um0080.pdf](https://www.zilog.com/docs/z80/um0080.pdf) (ed. ~2016 still served). Hub mirrors/older revs: [z80.info datasheet/manual section](http://www.z80.info/); [redcode/Z80 technical literature](https://github.com/redcode/Z80/wiki/Technical-literature) lists historical UM0080xx PDFs |
| **License / reuse** | **Zilog copyright.** Older web notice on z80.info ([zopy.htm](http://www.z80.info/zopy.htm)) grants copy/distribute of “documents delivered from this WWW server” **with copyright notice**, “all other rights reserved,” no logo use without permission. Treat modern `zilog.com` PDF as **not freely relicenseable** for wholesale site republication. Fair-use short quotes + link may be OK; **do not host full manual as site content** without legal review. Offline archive of the PDF for agent verification is reasonable under “personal reference,” not publish. |
| **Completeness** | **Official documented set only.** No SLL, no IXH/IXL as first-class, incomplete undoc flag behaviour. Authoritative for intended semantics, timings (T-states / M-cycles), and instruction groups. |
| **TI-84+ relevance** | High for ISA semantics; low for OS/calc-specific practices. Timings are **CPU T-states**, not TI wall-clock with waits. |
| **Structure** | Long-form PDF: architecture prose + per-instruction descriptions + summary tables. |
| **Lean** | **Link-out** as canonical official prose. Optionally keep PDF under private/offline reference — **not** VitePress publish of the full manual. |

### 2. z80.info (Thomas Scherrer / Gaby Chaudry hub)

| Field | Detail |
| --- | --- |
| **URL** | [http://www.z80.info/](http://www.z80.info/) |
| **License / reuse** | Mixed: hosts Zilog-origin docs, community TXT/PDF tables, third-party papers. Each file has its own rights. Hub itself is a **link + file archive**, not a single license. |
| **Completeness** | Index into almost every classic Z80 ref (opcode lists sorted many ways, undoc PDF, datasheets). Quality varies by linked file. |
| **TI relevance** | Generic Z80; one link to ASMin28Days instruction page. |
| **Structure** | Link farm + downloadable TXT/PDF tables. |
| **Lean** | **Link-out** as discovery hub. Do not mirror the whole site. Cherry-pick individual files by their own license if archiving. |

### 3. Sean Young — *The Undocumented Z80 Documented*

| Field | Detail |
| --- | --- |
| **URLs** | [http://www.myquest.nl/z80undocumented/](http://www.myquest.nl/z80undocumented/) · PDF often mirrored: [http://www.z80.info/zip/z80-documented.pdf](http://www.z80.info/zip/z80-documented.pdf) · also cited from MAP |
| **License / reuse** | **GFDL 1.1 or later**, no invariant sections / cover texts (stated in PDF copyright block). Reuse allowed with GFDL attribution/copyleft constraints — awkward for a non-GFDL docs site if large excerpts are pasted. Short cited summaries + link are safest; full host requires GFDL compliance. |
| **Completeness** | **Best primary write-up of undocumented behaviour**: undoc opcodes, flag bits 3/5 (Y/X), MEMPTR/WZ, block-I/O flag quirks, etc. Complements (does not replace) Zilog. |
| **TI relevance** | High for advanced/optimized calc asm and emulator accuracy; everyday apps may ignore most undocs. |
| **Structure** | Academic-style PDF prose + tables. |
| **Lean** | **Link-out** + offline archive of PDF. Curated site notes may **summarize** TI-relevant undocs with citation rather than republish chapters. |

### 4. WikiTI — Z80 Instruction Set

| Field | Detail |
| --- | --- |
| **URL** | [https://wikiti.brandonw.net/index.php?title=Z80_Instruction_Set](https://wikiti.brandonw.net/index.php?title=Z80_Instruction_Set) |
| **License / reuse** | **No clear content license.** [WikiTI:Copyrights](https://wikiti.brandonw.net/index.php?title=WikiTI:Copyrights) only requires citing published sources and forbids OS disassemblies. MediaWiki software is GPL; **page text is not labeled CC/GFDL**. Treat as **community source → offline archive first; publish only via curated rewrite** per project policy. Credits: tables CoBB; English explanations Taricorp. |
| **Completeness** | Excellent dense tables: bit patterns, T-states, **documented + undoc flags (X/Y)**, effects, half-index `J`, indexed forms. Also short English “what does this do” section. |
| **TI relevance** | Highest among pure ISA pages for this audience (same wiki as ports, hooks, hardware). Still generic Z80, not a calc tutorial. |
| **Structure** | One giant MediaWiki page: legend + alpha instruction tables + prose. |
| **Lean** | **Link-out** for deep ISA lookup. Offline archive useful. **Do not wholesale copy tables into `content/`** without license clarity or full rewrite. |

### 5. z80 Heaven (Wikidot)

| Field | Detail |
| --- | --- |
| **URL** | Site: [http://z80-heaven.wikidot.com/](http://z80-heaven.wikidot.com/) · Instructions index: [instructions-set](http://z80-heaven.wikidot.com/instructions-set) |
| **License / reuse** | Footer: **GNU Free Documentation License** unless otherwise stated (Wikidot default for the site). |
| **Completeness** | Per-mnemonic pages (ADC…XOR) including SLL/SL1. Tutorial/appendix oriented; not a full hex opcode matrix. Last substantial activity ~2016 — **stale risk**. |
| **TI relevance** | Built for **TI calculator Z80** learners (inspired by ASMin28Days). Good pedagogy; not the best accuracy authority vs WikiTI/Sean Young/Zilog. |
| **Structure** | Multi-page prose reference + tutorials/appendices. |
| **Lean** | **Link-out** for beginners. Optional archive. Prefer **curated rewrite** of teaching angles rather than GFDL dump into VitePress. |

### 6. ClrHome Z80 Opcode Table (+ JSON)

| Field | Detail |
| --- | --- |
| **URLs** | Live: [https://clrhome.org/table/](https://clrhome.org/table/) · Source: [https://github.com/deeptoaster/opcode-table](https://github.com/deeptoaster/opcode-table) · Data license file: `opcode-table.json.LICENSE.txt` |
| **License / reuse** | **`opcode-table.json` is MIT** (Copyright Deep Toaster / ClrHome). Strongest **clean reuse** signal for machine-readable opcode data among surveyed sources. UI/code in repo separate; respect MIT notice. |
| **Completeness** | Hex grids for main/CB/ED/DD/FD/DDCB/FDCB; marks **undocumented** and **Z180-only**. Per-cell: bytes, cycles, flags, short description. |
| **TI relevance** | High: author from TI community; table used in TI learning materials (e.g. Cemetech “28 days” discussion). Includes undocs useful on calcs; ignore Z180 cells. |
| **Structure** | Interactive **tables** (best “cheat sheet” UX). JSON enables generating static MD tables if desired. |
| **Lean** | **Link-out** for interactive use. **Best data source if hosting** generated tables or a local viewer — prefer MIT JSON + own presentation over scraping HTML. Still: full interactive rehost is optional; curated subset may be enough. |

### 7. MSX Assembly Page — Z80/R800 instruction set

| Field | Detail |
| --- | --- |
| **URL** | [https://map.grauw.nl/resources/z80instr.php](https://map.grauw.nl/resources/z80instr.php) |
| **License / reuse** | Site copyright © MSX Assembly Page; no blanket open license found on the page. Treat as **link-out**. Points to Zilog PDF + Sean Young. |
| **Completeness** | Documented + undoc Z80 + **R800** mul ops. Timing columns: Z80, Z80+M1 (MSX), R800. |
| **TI relevance** | ISA/opcodes transferable; **M1 wait and R800 columns are not TI**. Use plain “Z80” T-state column only. |
| **Structure** | Filterable mnemonic tables. |
| **Lean** | **Link-out** secondary. Do not copy MSX wait columns into TI docs without labeling. |

### 8. RGBDS / Game Boy `gbz80` (and related GB opcode tables)

| Field | Detail |
| --- | --- |
| **URLs** | [https://rgbds.gbdev.io/docs/master/gbz80.7](https://rgbds.gbdev.io/docs/master/gbz80.7) · RGBDS license: MIT ([gbdev/rgbds](https://github.com/gbdev/rgbds)) · Opcode encoding tables: [gbdev.io/gb-opcodes](https://gbdev.io/gb-opcodes/optables/) |
| **License / reuse** | MIT for RGBDS docs/code — legally easy, **technically wrong CPU** for this site’s primary target. |
| **Completeness** | Complete for **Sharp SM83 / LR35902** (Game Boy), not Z80. |
| **CPU subset differences (critical)** | No **IX/IY** (or half-index); no **EXX** / shadow registers as on Z80; no full **ED** block (LDIR etc. differ or absent); **no IN/OUT** (I/O is memory-mapped); different **CB** set (e.g. SWAP); different cycle model; some opcodes remapped vs Z80/8080. Binary/object **not** Z80-compatible. |
| **TI relevance** | **Near zero** for monochrome TI-83+/84+ asm. Would actively mislead learners. |
| **Structure** | Excellent man-page style prose per instruction — good *pattern* for how to write refs, bad *content* to reuse. |
| **Lean** | **Do not integrate.** At most a one-line “GB is not Z80” pointer if readers confuse sources. |

### 9. Other TI-community / classic materials

| Source | URL | License signals | Completeness | TI lean | Structure | Lean |
| --- | --- | --- | --- | --- | --- | --- |
| **ticalc.org Z80 docs archive** | [https://www.ticalc.org/pub/text/z80/](https://www.ticalc.org/pub/text/z80/) | Per-upload; mostly freeware text; rights murky for republication | Mixed: opcodes TXT, optim guides, tutorials | High historical | Files, not a site section | **Link-out / archive individual classics**; don’t bulk republish |
| **Learn TI-83+ ASM in 28 Days** (Sean McLaughlin) | ticalc `83pa28d.zip`; mirror e.g. [ASMin28Days Z80 IS](http://t.eeems.ca/ASMin28Days/ref/z80is.html) | Author tutorial; not clearly OSI-licensed | Teaching + opcode summary; aged | Very high | Lessons + ref appendix | **Link-out**; pedagogical inspiration for curated pages |
| **J.G. Harston full opcode list** | [http://www.z80.info/z80oplist.txt](http://www.z80.info/z80oplist.txt) | Classic free text table (1997); no formal modern license | Documented + undoc encodings (incl. BBC MOS names in ED column — ignore) | Generic | Dense hex TXT | **Link-out**; offline archive ok |
| **Wikipedia Z80 instruction set** | [https://en.wikipedia.org/wiki/Z80_instruction_set](https://en.wikipedia.org/wiki/Z80_instruction_set) | CC BY-SA | Survey-level; cites Zilog | Medium | Prose + tables | **Link-out** only; CC-BY-SA share-alike if large reuse |
| **World of Spectrum Z80 reference** | [https://worldofspectrum.org/faq/reference/z80reference.htm](https://worldofspectrum.org/faq/reference/z80reference.htm) | Site/content mixed | Opcode groups + undoc pointers | Generic Spectrum bias | HTML sections | Secondary **link-out** |

---

## Integrate vs link-out trade-offs

| Approach | Pros | Cons | Fits this site when… |
| --- | --- | --- | --- |
| **Full local host** of complete opcode encyclopedia | Offline UX; one-stop site | License risk (Zilog/WikiTI); maintenance; duplicates ClrHome/WikiTI; large editorial surface | Almost never for *full* set |
| **Curated TI subset** (publish) | High unique value; controlled voice; can add IY/`B_CALL`/clock notes; smaller legal surface if rewritten | Not complete; must link out for rare ops/undocs | **Default publish path** |
| **Data-driven tables from MIT JSON** | Clear license; regenerate; can strip Z180 | Still need prose/TI notes; verify against Zilog/Sean Young | If you want hex grids on-site without inventing encodings |
| **Link-out only** | Zero license friction; always “latest” upstream | Broken links; no offline; weak teaching flow | Acceptable interim; weak as sole answer long-term |
| **Offline archive + selective publish** | Matches project identity (archive first) | Storage; agents must not confuse archive with nav content | **Default for WikiTI/z80-heaven/Zilog PDF** |

**Integrate-vs-link matrix (recommendation):**

| Material | Offline archive | Publish on site |
| --- | --- | --- |
| Zilog UM0080 PDF | Optional (verify) | No (link) |
| Sean Young undoc PDF | Yes | No full text; short cited notes OK |
| WikiTI Z80 page | Yes (w/ provenance) | No dump; rewrite if needed |
| z80-heaven | Optional | No dump; link / rewrite ideas |
| ClrHome JSON | Yes | Optional derived tables (MIT) |
| RGBDS gbz80 | No need | No |
| Site-authored TI cheat sheet | N/A (ours) | **Yes** |

---

## Suggested external “shortlist” for readers (when publishing)

1. **Official semantics:** Zilog [UM0080 PDF](https://www.zilog.com/docs/z80/um0080.pdf)  
2. **Hex opcode grid:** [ClrHome table](https://clrhome.org/table/)  
3. **Flags + undoc detail:** [WikiTI Z80 Instruction Set](https://wikiti.brandonw.net/index.php?title=Z80_Instruction_Set)  
4. **Undocumented deep dive:** [Sean Young PDF](http://www.z80.info/zip/z80-documented.pdf)  
5. **Hub / more tables:** [z80.info instruction-set section](http://www.z80.info/)  
6. **TI learning path (not pure opcode bible):** [z80 Heaven](http://z80-heaven.wikidot.com/) · [ticalc Z80 docs](https://www.ticalc.org/pub/text/z80/)

Always note: **Game Boy / RGBDS refs are a different CPU.**

---

## Gaps / open points for ticket 12 (grilling)

- Exact **page shape** of curated subset (one page vs per-mnemonic vs generated from JSON).  
- Whether MIT JSON rehost of **full** grids is worth the maintenance vs link-only ClrHome.  
- GFDL friction if any large Sean Young excerpts are desired.  
- WikiTI license still unresolved → reinforces rewrite/link, not mirror.  
- How deeply to document **wait states / LCD timing** vs pure ISA (may belong under hardware, not opcode ref).

---

## Sources consulted (primary / near-primary)

- [Zilog Z80 CPU User Manual (um0080.pdf)](https://www.zilog.com/docs/z80/um0080.pdf)  
- [z80.info](http://www.z80.info/) and [Zilog-related notice (zopy.htm)](http://www.z80.info/zopy.htm)  
- [Sean Young, The Undocumented Z80 Documented (via z80.info mirror)](http://www.z80.info/zip/z80-documented.pdf)  
- [WikiTI: Z80 Instruction Set](https://wikiti.brandonw.net/index.php?title=Z80_Instruction_Set) · [WikiTI:Copyrights](https://wikiti.brandonw.net/index.php?title=WikiTI:Copyrights) · [83Plus hardware history](https://wikiti.brandonw.net/index.php?title=83Plus:History_of_TI-8x_hardware)  
- [z80 Heaven instructions-set](http://z80-heaven.wikidot.com/instructions-set)  
- [ClrHome opcode table](https://clrhome.org/table/) · [deeptoaster/opcode-table (MIT JSON)](https://github.com/deeptoaster/opcode-table)  
- [MAP Z80/R800 instruction set](https://map.grauw.nl/resources/z80instr.php)  
- [RGBDS gbz80(7)](https://rgbds.gbdev.io/docs/master/gbz80.7)  
- [ticalc.org Z80 documentation archive](https://www.ticalc.org/pub/text/z80/)  
- [Harston full opcode list](http://www.z80.info/z80oplist.txt)  
- [Wikipedia: Z80 instruction set](https://en.wikipedia.org/wiki/Z80_instruction_set) (secondary survey)  
- [CE toolchain hardware overview](https://ce-programming.github.io/toolchain/v10.1/static/hardware.html) (platform comparison)

Research date: 2026-08-12.
