# Verify tibasicdev wget2 full archive

Type: task
Status: open
Blocked by:

## Question

Locate the existing **wget2** scrape of `tibasicdev.wikidot.com`, verify whether it completed successfully, and report gaps (missing pages, broken asset links, incomplete sitemaps, rate-limit holes). Recommend tweaks/re-run flags if needed.

### Background (human, 2026-08-12)

- Live site still up but **not actively maintained**.
- Preferred archive is a **full original-site** capture (pages + linked assets), not the clunky GitHub mirror as primary.
- A wget2 full scrape was already attempted; completeness is unknown.

### Done when

1. Path to the scrape (or “not found in workspace”) is recorded
2. Completeness report written to `.agents/issues/site-content-expansion/research/tibasicdev-wget2-verify.md` (page counts vs sitemap, asset sample, failure modes)
3. Concrete next scrape/tweak steps listed for ticket 10

Does **not** decide first publish slice (ticket 10) or licensing playbook (ticket 07).
