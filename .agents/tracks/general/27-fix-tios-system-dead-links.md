# 27 — Fix 886 pre-existing dead links in `content/tios-system/` and re-enable strict VitePress dead-link checking

Type: task
Status: open
Review: auto
Blocked by:

## Executive Summary + Action Steps

- **Summary**: During Ticket 26 (`26-fix-github-pages-workflow.md`), running `npm run build` revealed 886 pre-existing dead links, all inside `content/tios-system/*.md` (zero dead links in `dev-guide/` or elsewhere). Most are case-mismatch relative links (e.g., `./OP1toOP2` instead of `./OP1ToOP2`), reversed register-swap names (`./OP2ExOP1`), or symbol/type names that do not have routine pages (`./RealObj`, `./CplxObj`, `./ListObj`, `./ProgObj`, etc.).
- **Action Steps**:
  1. Audit and repair the broken links across `content/tios-system/*.md` (fixing case/target mismatches to real pages and converting non-page type tokens like `RealObj` from broken links into inline code).
  2. Remove `ignoreDeadLinks: true` from `content/.vitepress/config.ts`.
  3. Confirm `npm run build` passes cleanly with strict dead-link checking enabled.
