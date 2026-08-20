# Licensing and attribution playbook

Type: grilling
Status: resolved
Blocked by:

## Question

What standing rules govern **offline archive** vs **publish** for third-party content on this project?

Policy already leaning: preserve offline first; publish only what we can justify; official PDFs faithful; community rewrite bar case-by-case per source.

Lock a playbook covering:

1. Minimum attribution block for published community pages
2. When archive-without-publish is mandatory (no clear license, active author, etc.)
3. How we treat TI official PDF text (copyright posture for the site)
4. Take-down / correction process
5. What agents must record when scraping (robots, provenance, date)

Invoke `/grilling`. Output should be short enough to paste into the roadmap (perhaps with a short pointer in an `AGENTS.md` later) — but the decision lives on this ticket.

## Comments

### Round 1 (2026-08-16)

- **TI official PDFs:** Keep faithful conversion on the site. Keep hosting the PDF we already put at `/pdf/83psysroutines.pdf`. Credit TI. Take pages down if TI asks.
- **Public git:** An archive may be committed only if the license lets us copy it. No-share dumps stay local / gitignored. The live site is a separate, stricter bar.
- **Money:** This site stays non-commercial. No ads, no paid product on this text.
- **No clear license:** Technical facts may be copied as researched data. Prose must be rephrased or summarised. Always keep the original URL.
- **Downloads:** We may archive anything we can reach, for our own use. Be gentle on rate. Personal reference copy — not an excuse to put it on the public site or public git.

### Round 2 (2026-08-16)

- **Public git vs site:** Files we chose to put on the live site (converted pages + the hosted TI PDF) may live in the public site repo. Dumps we are not publishing stay local or gitignored.
- **No-license fact vs prose:** Facts = data cells (names, hex, sizes, flags, tokens, opcodes). Prose = sentences, tutorials, narrative — rewrite. Rebuild tables in our own layout; do not paste wiki markup. Always keep the source URL.
- **Clear reuse license:** This playbook is the legal floor only. How close the wording stays is a later per-source ticket.
- **Living authors:** Ask before publishing their words or a tutorial that is clearly theirs. Facts that appear in many places do not wait. If they say no, that source stays archive-only.
- **Programs and pictures:** We may host them if we credit the author. (Looser than the recommended “no mystery binaries.”)
- **Take-down:** Review first. Take down only if we agree they have a case.
- **Scrape notes:** Date and URL only.

### Round 3 (2026-08-16)

- **Programs:** Do not host third-party software on the site for now. Details later. Exception for thinking only: tibasicdev uploads may be **archived** (they already published them there). A take-down page can come later.
- **Take-down details:** How we judge a case and how fast — decide later. Standing rule from round 2 still holds: review first.
- **Scrape notes:** Date, URL, license we saw, and local-only vs ok-to-commit.
- **Credit block:** Three short templates (official / licensed community / no-license rewrite). Always keep the original URL.
- **Extra terms** (share-alike, “ask before more than one article”): a brick wall unless we meet them.

### Draft (2026-08-16)

Playbook written below. Human will review before this ticket is closed. Do not paste into `AGENTS.md` or the roadmap until then.

### Round 4 (2026-08-20)

- **Pictures:** Same rule as the page. Licensed page → we may host the picture with credit and URL. No license → do not copy their image; redraw, skip, or use a photo we took.
- **TI PDFs:** Host both official sources on the live site (`/pdf/83psysroutines.pdf` and `sdk83pguide.pdf`), with the same TI credit.
- **Bots / ToS / robots.txt:** Not a brick wall. We may scrape anyway. **Commit** is allowed when the **content license** allows it (tibasicdev CC BY-NC 2.5 can be ok-to-commit). Publish is still a separate, stricter bar.
- **Rest of the draft:** locked (TI credit wording, facts vs prose, living authors, no third-party programs on the site, take-down after review, scrape note = URL / date / license / local-only-or-ok-to-commit).

### Round 5 (2026-08-20)

- **Mixed licenses in one dump:** If the site default license is clear, wiki pages and ordinary images may be **ok-to-commit**. A file that states its own stricter license (for example “all rights reserved” on a program page) is **local-only**: archive it, do not put it in public git, do not **publish** it. Write it on a `flagged.md` beside that dump (URL, license we saw, why it was flagged) for later review.
- **Publish** in the glossary: anything a visitor can get from the live site, including hosted files like `/pdf/*.pdf`.
- Human confirmed: lock the playbook and close this ticket. Do not paste into `AGENTS.md` or the roadmap in this session.

## Answer

Standing rules for **offline archive** vs **publish**. Short enough to paste into the roadmap and `AGENTS.md` later.

This is the **legal floor**. How close community wording stays is decided per source ([tibasicdev archive method and first publish slice](./10-tibasicdev-archive-and-publish-plan.md), [WikiTI hooks integration approach](./11-wikiti-hooks-integration.md), [Z80 reference: integrate vs link-out](./12-z80-reference-integrate-or-link.md)).

The site stays **non-commercial**. No ads. No paid product built on this text.

### Two places, two bars

- **Publish** means a visitor can get it from the live site: VitePress pages and files we host (for example `/pdf/*.pdf`). Those files may also sit in a public git repo.
- **Offline archive** means a dump under `source-material/archives/<source>/` (or another local path). It is for our own use. It is not on the site.
- A dump may be committed to public git only if the license lets us copy it. Mark it **ok-to-commit**. Everything else is **local-only** (gitignored or never added).
- Putting a file on the site is a separate, stricter choice. Local archive ≠ publish.

### TI official PDFs

`sdk83pguide.pdf` and `83psysroutines.pdf` are © Texas Instruments. They have no reuse license.

- Keep **faithful conversion** on the site.
- Host both PDFs on the live site (`/pdf/83psysroutines.pdf` and `/pdf/sdk83pguide.pdf`).
- Do not pretend TI licensed this.
- Never host ROM or OS disassembly.

Credit on every official page:

> © Texas Instruments. From the *[document name]*. We are not affiliated with TI.

### When we may publish community material

- **Clear reuse license** (for example tibasicdev, **CC BY-NC 2.5**): we may publish if we meet the terms (credit + non-commercial). Wording closeness is a later ticket.
- **No clear license** (WikiTI, many tutorials): we may publish **facts as data**. We must rewrite **prose**. Always keep the original URL.
  - Facts: names, hex addresses, sizes, flag bits, tokens, opcodes, register lists, one-line “this hook runs when X”.
  - Prose: explanations, tutorials, narrative, note sentences. Rephrase or summarise.
  - Rebuild tables in our own layout. Do not paste wiki markup. Data cells may match.
- **Living author**, unique words or a tutorial that is clearly theirs: ask before we publish that wording. Facts that appear in many places do not wait. If they say no, that source stays archive-only.
- **Extra terms** (share-alike / GFDL, or “ask before you copy more than one article”): do not paste large chunks unless we meet the term. A rewrite of facts is still allowed. A later ticket can comply or skip that source.

### When archive-without-publish is mandatory

Do not put it on the site when:

- We would be pasting someone else’s **prose** and they gave no license
- The author said **no**
- Extra terms exist and we will not meet them (close copy of share-alike or “ask first” text)
- It is a commercial book or other publisher work (for example Manning)
- It is **third-party software** — we are not hosting `.8xp` / ZIP downloads on the site for now
- It is a ROM or OS **disassembly**

We may still **archive** those (see downloads). tibasicdev program uploads may be archived because they were already published there. Hosting them as site downloads is **not** decided yet.

### Pictures

Same rule as the page the picture came from. Credit the author and keep the source URL.

- Page has a reuse license: we may **publish** the picture with credit and URL.
- Page has no license: do not copy their image. Redraw it, skip it, or use a photo we took.
- Program files are not pictures.

### Credit blocks

Always keep the original URL.

**Official**

> © Texas Instruments. From the *[document name]*. We are not affiliated with TI.

**Community, has a reuse license**

> Based on *[title](url)* by *[authors or “contributors”]*. *[License name](license link)*.

**Community, no license (our rewrite)**

> Facts from *[page](url)*. Wording is ours.

### Take-down

Review the claim before taking a page down. Take it down only if we agree they have a case.

Who counts, how fast we answer, and the public request page: **decide later** ([Per-page comment section](./19-page-comments.md) / [Per-page corrections / updates submission](./20-page-corrections-submission.md)). Do not invent a process here.

### Downloads (scrapes)

We may download anything we can reach, for our own archive. Host ToS and `robots.txt` that ban bots are **not** a brick wall. Be gentle on rate. Do not log in. Do not break a CAPTCHA or paywall.

A download is not permission to **publish**. **Commit** is allowed when the **content license** allows it.

Next to every dump, write four facts (a one-line note is enough):

1. **URL**
2. **Date**
3. **License we saw** (or “none”)
4. **local-only** or **ok-to-commit**

If the site default license is clear, pages and ordinary images under that license may be **ok-to-commit**. If a file (often a program attachment) states its own stricter license, that file is **local-only**. List it in a `flagged.md` beside that dump: URL, license we saw, why it was flagged. Review those later; this ticket does not.

### Parked

- Hosting tibasicdev (or other) program files on the site
- Take-down judgement rules, timing, and the request page
- Exact gitignore paths for **local-only** dumps
- Review of `flagged.md` lists
