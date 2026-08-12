# tibasicdev archive method and first publish slice

Type: grilling
Status: open
Blocked by: 03, 07, 15

## Question

How do we take a **full offline archive** of the **original** tibasicdev Wikidot site into `source-material/archives/tibasicdev/`, and what is the **first publish** slice (if any) after archive?

### Already leaning (human — do not re-litigate unless blocked)

- Live site still up but unmaintained; **full original-site archive** is the goal.
- GitHub mirror is **secondary** (clunky); not preferred primary source.
- Prefer completing/fixing the existing **wget2** scrape (see ticket 15) over “just clone GitHub.”

Decide:

1. Final archive pipeline (wget2 flags/tweaks, rate limits, ToS-aware re-runs, optional GitHub/Wayback gap-fill)
2. What “full” means (every page + binary assets + which metadata)
3. First VitePress section(s) to curate for publish — or “archive only until further notice”
4. Per-source rewrite bar for tibasicdev specifically (case-by-case policy applies here)

Depends on archive-surface research, wget2 verify (15), and the licensing playbook (07).
