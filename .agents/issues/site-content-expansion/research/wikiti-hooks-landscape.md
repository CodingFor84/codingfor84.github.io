# WikiTI OS-hooks & undocumented system landscape (TI-83+/84+ monochrome)

Research for [issues/04-wikiti-hooks-landscape.md](../issues/04-wikiti-hooks-landscape.md).  
Scope: high-value **OS hooks** and adjacent community-discovered system material on [WikiTI](https://wikiti.brandonw.net/) for **monochrome TI-83+/84+ (Z80)**. CE noted only when it appears.  
Not in scope: implementing site pages (see grilling tickets 11 / 13).

**Access confidence:** Live pages opened successfully via site HTML (2026-08-12). No Anubis/JS block encountered on these URLs during this pass.

---

## Executive recommendation

| Lean | What |
| --- | --- |
| **Highest unique value** | Complete **83Plus Hooks** set (~24 hooks) + [OS:Hooks](https://wikiti.brandonw.net/index.php?title=83Plus:OS:Hooks) primer — **almost absent from official PDFs** in this repo (`sdk83pguide` / `83psysroutines` dumps have effectively **zero** “hook” documentation) |
| **Strong adjacent value** | [Interrupts](https://wikiti.brandonw.net/index.php?title=83Plus:Interrupts) (IM2; OS has no interrupt hook), hook-related **flags** (`sysHookFlg*`), **ports** for IRQ mask/ack, **VersionDifferences**, community-expanded **ti83plus.inc**, undocumented / sparse **BCALLs** beyond official sysroutines |
| **Publish posture** | Same as other WikiTI work: **offline archive first**; **curated rewrite** only (no wiki dump). No clear content license. |
| **Do not treat as CE source** | CE hook docs on WikiTI are a **tiny stub set** (2 pages); label any CE material separately |

**Prioritized shortlist (content-stream candidates)** — see §6.

---

## 1. How WikiTI is organized (83+ family)

Hub: [Calculator Documentation](https://wikiti.brandonw.net/index.php?title=Calculator_Documentation) → **TI-83 Plus Family**.

| Axis | Category / entry | Approx. volume | Role vs hooks |
| --- | --- | --- | --- |
| **Hooks** | [Category:83Plus:Hooks](https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks) → [By Name](https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks:By_Name) (26) / [By Address](https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks:By_Address) (24) | **24** address pages + overview + Catalog combo | **Primary** undocumented app-extension surface |
| **Hook BCALLs** | [BCALLs:By Name:Hook](https://wikiti.brandonw.net/index.php?title=Category:83Plus:BCALLs:By_Name:Hook) | **37** pages | Enable/Disable/Call/Adjust/Reset helpers |
| **All BCALLs** | [By Name](https://wikiti.brandonw.net/index.php?title=Category:83Plus:BCALLs:By_Name) | **~454** pages | Mix of official + community; includes hook installers |
| **Flags** | [By Name](https://wikiti.brandonw.net/index.php?title=Category:83Plus:Flags:By_Name) | **19** flag-byte pages | `sysHookFlg` / `sysHookFlg1` / `sysHookFlg2` = active bits |
| **RAM** | [By Name](https://wikiti.brandonw.net/index.php?title=Category:83Plus:RAM:By_Name) | **62** pages | Hook pointer blocks live in RAM (many redlinks from hook pages) |
| **Ports** | [By Address](https://wikiti.brandonw.net/index.php?title=Category:83Plus:Ports:By_Address) | **80** pages | IRQ mask/ack, USB, timers — needed for interrupt work |
| **OS prose** | [OS Information](https://wikiti.brandonw.net/index.php?title=Category:83Plus:OS_Information) | **28** pages | Hooks primer, memory layout, version diffs, USB, edit buffers, etc. |
| **Interrupts** | [83Plus:Interrupts](https://wikiti.brandonw.net/index.php?title=83Plus:Interrupts) | 1 long page | Explicitly: **OS provides no hooks for interrupts** → IM2 patterns |

### Naming convention (critical)

[Contributing](https://wikiti.brandonw.net/index.php?title=Contributing): document by **family:category:hex address**, not by popular name — because **hooks were historically misnamed** until behaviour was reverse-engineered.

- Page IDs: `83Plus:Hooks:9BAC` (not `ParserHook` alone)
- Same pattern for BCALLs, Flags, Ports, RAM
- Human names are secondary titles / category aliases

Templates: [Hooks Template](https://wikiti.brandonw.net/index.php?title=Hooks_Template) (synopsis block: pointer, enable/disable/call BCALLs, active flag).

### Monochrome hook inventory (complete set on wiki)

From [By Address](https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks:By_Address) (24):

| Addr | Community name | Typical use class |
| --- | --- | --- |
| 9B78 | Link Activity | Link / IRQ-adjacent |
| 9B7C | Cursor | UI / editor |
| 9B80 | Library | App↔BASIC OpenLib/ExecLib (84+) |
| 9B84 | Raw Key | Input (GetKey-level) |
| 9B88 | GetCSC (officially misnamed GetKey) | Input (scan codes) |
| 9B8C | Homescreen | Homescreen / entry |
| 9B90 | Window | Graph window |
| 9B94 | Graph | Graph context |
| 9B98 | Y= | Y= editor |
| 9B9C | Font | Character bitmaps |
| 9BA0 | Regraph | Regraph events |
| 9BA4 | Graphics | Graphics drawing path |
| 9BA8 | Trace | Trace mode |
| 9BAC | Parser | TI-BASIC parser / tokens |
| 9BB0 | App Change (Context Switch) | App/context transitions |
| 9BB4 | Catalog 1 | Catalog UI |
| 9BB8 | Help (once wrongly “Mode”) | Help / limited raw-key |
| 9BBC | cxRedisp | Redisplay / context |
| 9BC0 | Menu | System menus |
| 9BC4 | Catalog 2 | Catalog UI |
| 9BC8 | Token | Token display strings |
| 9BCC | Localize | Localization / fonts / menus |
| 9BD0 | Silent Link | Silent link protocol |
| 9BD4 | USB Activity | USB (OS **2.30+** only) |

Plus [Combined Catalog Hooks](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:Catalog) and [OS:Hooks](https://wikiti.brandonw.net/index.php?title=83Plus:OS:Hooks) how-to.

### CE note (not primary)

- [83PCE:Hooks:By Name](https://wikiti.brandonw.net/index.php?title=Category:83PCE:Hooks:By_Name): **2** pages (Menu, Token) — sparse vs monochrome completeness.
- 84+CSE Hooks category is effectively **empty** (redlink from Calculator Documentation).
- Label any CE material clearly; monochrome hooks remain the high-value set.

---

## 2. Entry points (community vs official)

### A. Hooks (community-primary)

| Entry | URL | What you get |
| --- | --- | --- |
| Primer | https://wikiti.brandonw.net/index.php?title=83Plus:OS:Hooks | What hooks are; install; `.db $83` marker; save/restore vs chain; RAM placement warnings |
| Index by name | https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks:By_Name | Friendly names → address pages |
| Index by address | https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks:By_Address | Canonical list |
| Per-hook pages | `83Plus:Hooks:9Bxx` | Events in `A`, return Z/NZ conventions, flags, BCALLs, examples |

**Official PDF gap (this repo):** searches over `source-material/83psysroutines.txt`, `tios-system-raw/*`, and sdk83pguide text/md dumps found **no real hook documentation** (only unrelated “enable interrupts / EnableApd” hits). Site `content/tios-system/` likewise has no hook pages. Hooks were designed for **official Flash apps** but behavioural detail is overwhelmingly **community-discovered** on WikiTI.

### B. Interrupts (community-primary; orthogonal to hooks)

| Entry | URL | Notes |
| --- | --- | --- |
| Interrupts | https://wikiti.brandonw.net/index.php?title=83Plus:Interrupts | IM0/1/2; TI OS uses IM1; **no OS interrupt hooks**; IM2 “semibroken” ASIC (257-byte table pattern); ports 2/3/4; crystal timers / USB kill recipes |
| Ports 02–04 etc. | https://wikiti.brandonw.net/index.php?title=Category:83Plus:Ports:By_Address | Interrupt mask/ack/id |

### C. BCALLs (mixed official + community)

| Entry | URL | Notes |
| --- | --- | --- |
| All BCALLs | https://wikiti.brandonw.net/index.php?title=Category:83Plus:BCALLs:By_Name | ~454; overlaps heavily with official `83psysroutines` **names/addresses** for documented subset |
| Hook helpers | https://wikiti.brandonw.net/index.php?title=Category:83Plus:BCALLs:By_Name:Hook | Enable*/Disable*/Run*/AdjustAllHooks/GetHookByte/… |
| Page-0 / boot | OS Information pages | Extra community depth (crypto, certificate, USB) |

Many **Disable\*** hook BCALL pages are **redlinks** (enable documented more often than disable) — quality uneven.

### D. Flags (mixed; hook-active bits community-mapped)

| Entry | URL | Notes |
| --- | --- | --- |
| Flag bytes | https://wikiti.brandonw.net/index.php?title=Category:83Plus:Flags:By_Name | 19 pages |
| sysHookFlg | https://wikiti.brandonw.net/index.php?title=83Plus:Flags:34 | Bits 0–7 → which hooks active (some bits still unknown) |
| sysHookFlg1 / 2 | Flags:35, Flags:36 | More hook-active bits |

### E. Related OS / system prose (community-heavy)

High-adjacency pages under [OS Information](https://wikiti.brandonw.net/index.php?title=Category:83Plus:OS_Information):

- [VersionDifferences](https://wikiti.brandonw.net/index.php?title=83Plus:OS:VersionDifferences) — Silent Link hook added; token-hook calling convention changes by OS rev; USB hook era
- [ti83plus.inc](https://wikiti.brandonw.net/index.php?title=83Plus:OS:ti83plus.inc) — community-expanded include (more complete than TI’s)
- Memory layout, edit buffers, USB information, How BCALLs work, RST routines, certificate/headers

---

## 3. Approximate volume & quality

### Volume (monochrome 83+ family on WikiTI)

| Bucket | Count (order of magnitude) | Notes |
| --- | --- | --- |
| Hook pages | **24** + primer + Catalog combo | Finite, complete set — tractable content stream |
| Hook BCALLs | **~37** | Overlap with enable/disable pairs |
| All BCALLs | **~450+** | Huge; only subset is “undocumented vs official” |
| Flags | **~19** bytes (multi-bit each) | Small |
| RAM areas | **~62** | Sparse; many hook pointer pages missing |
| Ports | **~80** | Hardware-heavy; high value for games/IM2/USB |
| OS Information | **~28** | Prose tutorials / system behaviour |

### Quality bands (hooks sampled 2026-08-12)

| Band | Examples | Traits |
| --- | --- | --- |
| **Detailed / high value** | [Parser 9BAC](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BAC), [Font 9B9C](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9B9C), [Menu 9BC0](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BC0), [Catalog combo](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:Catalog), [Localize 9BCC](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BCC), [Regraph 9BA0](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BA0), [GetCSC 9B88](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9B88), [Raw Key 9B84](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9B84), [Homescreen 9B8C](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9B8C) | Event codes, Z/NZ return rules, code examples, cross-links, sometimes credits |
| **Medium** | Graph, Token, Library, App Change, USB, Help | Synopsis + partial events; fewer examples; some unknown call BCALLs |
| **Thin / stub-leaning** | Silent Link, Link Activity; many Disable BCALL redlinks | Synopsis + short “using”; incomplete related pages |
| **Primer quality** | [OS:Hooks](https://wikiti.brandonw.net/index.php?title=83Plus:OS:Hooks), [Interrupts](https://wikiti.brandonw.net/index.php?title=83Plus:Interrupts) | Good conceptual prose; install/chain guidance; hardware caveats |

**Overall:** Hook set is **small and mostly usable** — not a sea of stubs. Weakest edges are peripheral hooks + missing disable BCALL pages + redlinked RAM pointer pages. BCALL corpus is **large and mixed** (official-overlap + undoc + stub).

---

## 4. License / reuse / attribution

| Signal | Detail | Implication for this site |
| --- | --- | --- |
| **Content license** | [WikiTI:Copyrights](https://wikiti.brandonw.net/index.php?title=WikiTI:Copyrights) does **not** grant CC/GFDL/MIT. Only: cite published sources; self-research may be posted with/without self-credit; **no OS disassemblies** | Same conclusion as Z80 research: **no wholesale republication**. Offline archive OK under project policy; **publish via curated rewrite** |
| **Software ≠ content** | MediaWiki is GPL; does not license page text | Do not assume free-to-copy wiki text |
| **Attribution norms** | Many pages have **Credits and Contributions** (e.g. Brandon Sterner, Michael Vincent, 84plusfreak / Sernin van de Krol on USB hook) | Preserve discoverer credit in rewrites; multi-author history is hard — archive full history if offline-mirroring |
| **Original research OK** | Contributing explicitly allows original research (unlike Wikipedia) | Community facts often have no “paper” source — verify on hardware/emulator when possible |
| **TI IP** | OS still copyrighted; wiki forbids disassembly dumps | Site must not host ROM disassemblies either; document *behaviour/interfaces* only |

Aligns with map decision: community sources → **archive offline first**, publish only when justified, **case-by-case curated rewrite**.

---

## 5. Overlap vs contradiction risk vs official conversion

| Area | Overlap with `sdk83pguide` / `83psysroutines` | Contradiction risk | Notes |
| --- | --- | --- | --- |
| **Hooks (behaviour)** | **Very low / near-zero** in repo dumps | Low collision; WikiTI is *primary* | Official conversion stream does **not** replace this |
| **Hook equates / names** | TI `ti83plus.inc` equates exist in wild | **Medium** — naming | WikiTI notes e.g. GetKeyHook vs GetCSC; Help once called Mode; address-based IDs are safer |
| **Enable/Disable BCALL addresses** | May appear in includes; rarely explained in sysroutines text | Low if address-keyed | Prefer address + verified name |
| **Documented BCALLs** | **High overlap** with 83psysroutines (~hundreds) | Medium on edge cases / OS revs | Prefer official prose for documented calls; use WikiTI for undoc/extra remarks |
| **Undocumented BCALLs** | Official lists incomplete | Low official contradiction | WikiTI fills gaps; quality varies |
| **Flags / RAM symbols** | High symbol overlap with official equates | Medium on bit meanings | Official may name flags without full bit docs |
| **Interrupts / ports** | Official SDK light on hardware | Low | WikiTI + community is deeper; hardware revision notes (83+BE mirrors, SE crystal timers, USB) |
| **OS version behaviour** | Official docs version-freeze | **Medium–high** if ignored | e.g. USB Activity hook **OS 2.30+**; token hook convention changes ([VersionDifferences](https://wikiti.brandonw.net/index.php?title=83Plus:OS:VersionDifferences)) |

**Practical rule for later integration:** treat WikiTI hooks/interrupts/ports as a **parallel community stream**, not a gap-fill inside `tios-system` official BCALL pages — unless a specific routine is only documented on the wiki. When both exist, **address + OS version** beat popular name.

---

## 6. Prioritized shortlist (hook topics worth planning as a content stream)

Order = teaching / product value for monochrome asm/app authors, not wiki page order.

1. **Hooks primer** — install, `.db $83`, pointer+page, active flags, save/restore vs chain, AppBackUpScreen warning  
2. **Input stack** — Raw Key, GetCSC (name caveat), Homescreen, Cursor  
3. **Parser + Token** — BASIC extension / shell classics  
4. **UI chrome** — Menu, Font, Catalog 1+2 (use combined Catalog page)  
5. **Graph family** — Graph, Regraph, Y=, Window, Trace, Graphics  
6. **Link & USB** — Link Activity, Silent Link, USB Activity (+ OS version gate)  
7. **App / context / i18n** — App Change, Library/OpenLib/ExecLib, Localize, Help, cxRedisp  
8. **Supporting reference (non-hook but same stream)** — Interrupts/IM2, `sysHookFlg*`, hook BCALL table, VersionDifferences, ports 2–4  

**Defer / lower:** full ~450 BCALL mirror of WikiTI; CE hooks; full USB port encyclopedia (unless a later hardware section).

---

## 7. Suggested future site section names only

*(Names only — no IA decision. For grilling ticket 13 / integration 11.)*

- OS Hooks  
- Hook Primer  
- Input Hooks  
- Parser Hooks  
- UI Hooks  
- Graph Hooks  
- Link and USB Hooks  
- Interrupts (IM2)  
- System Flags  
- Community BCALLs (or Undocumented System Calls)  
- Hardware Ports  
- OS Version Differences  
- Expanded Include Equates  

---

## 8. Citations (primary URLs)

- https://wikiti.brandonw.net/index.php?title=Calculator_Documentation  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks:By_Name  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:Hooks:By_Address  
- https://wikiti.brandonw.net/index.php?title=83Plus:OS:Hooks  
- https://wikiti.brandonw.net/index.php?title=83Plus:Interrupts  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:BCALLs:By_Name  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:BCALLs:By_Name:Hook  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:Flags:By_Name  
- https://wikiti.brandonw.net/index.php?title=83Plus:Flags:34  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:RAM:By_Name  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:Ports:By_Address  
- https://wikiti.brandonw.net/index.php?title=Category:83Plus:OS_Information  
- https://wikiti.brandonw.net/index.php?title=83Plus:OS:VersionDifferences  
- https://wikiti.brandonw.net/index.php?title=83Plus:OS:ti83plus.inc  
- https://wikiti.brandonw.net/index.php?title=Contributing  
- https://wikiti.brandonw.net/index.php?title=WikiTI:Copyrights  
- Example detailed hooks: `83Plus:Hooks:9BAC`, `9B88`, `9B9C`, `9BC0`, `9BCC`  
- CE stub index: https://wikiti.brandonw.net/index.php?title=Category:83PCE:Hooks:By_Name  

**Local negative finding:** official conversion inputs under `source-material/` (83psysroutines + sdk83pguide extracts) do not document the hook system — strengthens WikiTI’s unique value for this topic.

---

## 9. Confidence & gaps

| Item | Confidence |
| --- | --- |
| Hook count/organization | **High** — category pages enumerated |
| Quality bands | **Medium–high** — sampled majority of important hooks, not every BCALL stub |
| Official PDF “no hooks” | **High for this repo’s extracts**; full original PDFs might have sparse app notes not extracted — still safe to treat WikiTI as practical primary |
| License | **High** that no free content license is stated |
| CE coverage | **High** that monochrome >> CE on WikiTI |

**Not done here:** full offline archive; per-page quality scoring of all 454 BCALLs; legal review of reuse beyond project policy.
