# Licensing and attribution playbook

Type: grilling
Status: ready-for-human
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

Invoke `/grilling`. Output should be short enough to paste into the roadmap and `AGENTS.md` later — but the decision lives on this ticket.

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

## Draft playbook

Standing rules for **offline archive** vs **publish**. Short enough to paste into the roadmap and `AGENTS.md` later.

This is the **legal floor**. How close community wording stays is decided per source (tickets 10, 11, 12).

The site stays **non-commercial**. No ads. No paid product built on this text.

### Two places, two bars

- **Publish** means a page or file on the live site (`content/`). Those files may also sit in a public git repo.
- **Offline archive** means a dump under `source-material/archives/<source>/` (or another local path). It is for our own use. It is not on the site.
- A dump may be committed to public git only if the license lets us copy it. Mark it **ok-to-commit**. Everything else is **local-only** (gitignored or never added).
- Putting a file on the site is a separate, stricter choice. Local archive ≠ publish.

### TI official PDFs

`sdk83pguide.pdf` and `83psysroutines.pdf` are © Texas Instruments. They have no reuse license.

- Keep **faithful conversion** on the site.
- Keep hosting the PDF we already put at `/pdf/83psysroutines.pdf`.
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

We may still **archive** those locally (see downloads). tibasicdev program uploads may be archived because they were already published there. Hosting them as site downloads is **not** decided yet.

### Pictures

Credit the author and keep the source URL. Prefer the same rule as the page the picture came from. (Program files are not pictures — see above.)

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

Who counts, how fast we answer, and the public request page: **decide later** (tickets 19 / 20). Do not invent a process here.

### Downloads (scrapes)

We may download anything we can reach, for our own archive. Be gentle on rate. Do not log in or bypass anything. A download is not permission to publish or to commit.

Next to every dump, write four facts (a one-line note is enough):

1. **URL**
2. **Date**
3. **License we saw** (or “none”)
4. **local-only** or **ok-to-commit**

### Parked

- Hosting tibasicdev (or other) program files on the site
- Take-down judgement rules, timing, and the request page
- Exact gitignore paths for local-only dumps
