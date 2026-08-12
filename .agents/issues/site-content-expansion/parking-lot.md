# Parking lot — details to expand later

Raw captures from planning. **Not** the sequenced roadmap. Promote into tickets when sharp; clear items when absorbed into Decisions-so-far or `roadmap.md`.

Last updated: 2026-08-12

---

## tibasicdev archive (human correction)

- Live site **still up**, with notice that it is **no longer actively maintained** (not fully gone).
- Goal: **full archive of the original Wikidot site** (pages + linked assets), not rely on the GitHub/HTML mirror as primary — that copy is **clunky / poorly organized**.
- Existing attempt: **wget2 full scrape** (location TBD when verifying) — must check whether it completed and captured all linked assets; may need tweaks/re-run.
- Community GitHub dump remains a **secondary** reference / gap-fill, not the preferred archival source.
- Related tickets: [03](./issues/03-tibasicdev-archive-surface.md) (research; see amendment), [10](./issues/10-tibasicdev-archive-and-publish-plan.md), [15](./issues/15-tibasicdev-wget2-archive-verify.md).

---

## C programming for TI calculators

- New site section: tutorials + example code for **C on TI calculators**.
- Not previously charted as its own stream (may have been implied under community/SDK material).
- Details TBD: monochrome vs CE toolchain (SDCC, toolchain docs), scope vs ASM/BASIC, source materials.
- Ticket: [16](./issues/16-c-programming-section.md).

---

## Site chrome / discoverability

### Footer
- VitePress footer with links to other relevant resources.
- Ticket: [17](./issues/17-site-footer-and-external-resources.md) (may merge with “where to find more”).

### “Where to find additional info”
- Dedicated section for topics **not covered** on this site (external pointers).
- Complements hybrid identity: this site is curated core, not the entire internet.
- Ticket: [17](./issues/17-site-footer-and-external-resources.md).

---

## Dual audience: humans + agents

- Site must be easily usable by **both agents and humans**.
- Local checkout of the repo/docs should give agents easy access to the same material.
- Implications TBD: structure, frontmatter, llms.txt / agent indexes, stable paths, less JS-only content, etc.
- Ticket: [18](./issues/18-agent-and-human-usability.md). Standing preference also on the map Notes.

---

## Community contribution surfaces

### Per-page comments
- Each page: comment section for insights, questions, suggestions.
- Goal: foster community / collaboration around the content.
- Implementation TBD (hosted comments service, Giscus, custom backend, etc.).
- Ticket: [19](./issues/19-page-comments.md).

### Per-page corrections / updates
- Option on each page to submit corrections or updates so content stays accurate.
- Prefer **easy contribution without requiring Git/GitHub fluency**.
- Ideas so far: email form to site admin, and/or “report issue” that creates a GitHub issue; exact design open.
- Ticket: [20](./issues/20-page-corrections-submission.md).
