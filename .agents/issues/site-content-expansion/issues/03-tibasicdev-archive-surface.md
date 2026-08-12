# Research tibasicdev.wikidot archive surface

Type: research
Status: resolved
Blocked by:

## Question

What is the real surface area of **TI-Basic Developer** (`tibasicdev.wikidot.com`) for a full offline mirror (HTML + images + ZIP/downloadable assets), and what constraints affect archive + later selective publish?

Capture:

1. Site structure (sections, approximate page counts, key hubs)
2. Asset types (images, `.8xp`/ZIP attachments, CSS/JS that matters for content)
3. Technical scrape constraints (Wikidot robots/ToS signals, auth, rate limits, sitemap/export options)
4. License / attribution signals on the wiki
5. Overlap with content we already plan from official PDFs (so publish can stay selective)
6. Urgency indicators (shutdown notices, backup projects already extant)

Write findings to `.agents/issues/site-content-expansion/research/tibasicdev-archive-surface.md` with citations. Resolve with size/complexity estimate and recommended archive approach sketch (decision on method still blocked for a grilling ticket).

## Answer

**Surface:** ~3.1k live sitemap URLs; Aug 2025 dump ~3.2k Wikidot sources + ~3.1k attachments (~171 MB files; repo ~125–250 MB). Z80 default ~870 pages, `sk:` ~66, `68k:` ~300, archive* ~780, plus news/members/forum scaffolding. Assets dominated by GIF/PNG + **528 ZIPs** + **~200 `.8xp`**.

**Constraints:** Default **CC BY-NC 2.5** (attribution + non-commercial); program binaries may differ. robots.txt open, but **Wikidot ToS bans automated reading**. Site closed Aug 2025 (read-only wiki; forums/archives closed). **Full backup already public:** [tibasicdev.github.io](https://tibasicdev.github.io/) / [github.com/tibasicdev/tibasicdev.github.io](https://github.com/tibasicdev/tibasicdev.github.io).

**Overlap:** Official PDFs = OS/ASM; TI\|BD = BASIC reference/techniques — **mostly complementary**; fills empty `content/ti-basic/`.

**Size/complexity:** Clone existing dump = **low**; live scrape = high + ToS conflict. Monochrome interest set ~1k text pages.

**Archive sketch (method → ticket 10):** Prefer **git clone** of community dump into `source-material/archives/tibasicdev/`; do not bulk-scrape Wikidot; gap-fill via Wayback only if needed; selective publish later under NC + attribution (exclude bulk 68k/forums/binaries until license review).

Findings: [research/tibasicdev-archive-surface.md](../research/tibasicdev-archive-surface.md)

## Amendment (human, 2026-08-12)

Research sketch above is **overridden for primary archive strategy**:

- Live site is **still up**, with notice it is **no longer actively maintained**.
- Goal remains a **full archive of the original Wikidot site** (HTML + linked assets). The public GitHub/HTML mirror is **clunky / poorly organized** → use only as secondary/gap-fill, not primary.
- An existing **wget2** full scrape should be **verified and fixed** (ticket 15) rather than defaulting to `git clone` of the GitHub dump.
- Wikidot ToS / rate-limit care still apply to any re-scrape; ticket 10 decides final method after 15 + licensing (07).

