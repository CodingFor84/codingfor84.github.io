# 27 — Fix 886 pre-existing dead links in `content/tios-system/` and re-enable strict VitePress dead-link checking

Type: task
Status: resolved
Review: auto
Blocked by:

## Executive Summary + Action Steps

- **Summary**: During Ticket 26 (`26-fix-github-pages-workflow.md`), running `npm run build` revealed 886 pre-existing dead links, all inside `content/tios-system/*.md` (zero dead links in `dev-guide/` or elsewhere). Most are case-mismatch relative links (e.g., `./OP1toOP2` instead of `./OP1ToOP2`), reversed register-swap names (`./OP2ExOP1`), or symbol/type names that do not have routine pages (`./RealObj`, `./CplxObj`, `./ListObj`, `./ProgObj`, etc.).
- **Action Steps**:
  1. Audit and repair the broken links across `content/tios-system/*.md` (fixing case/target mismatches to real pages and converting non-page type tokens like `RealObj` from broken links into inline code).
  2. Remove `ignoreDeadLinks: true` from `content/.vitepress/config.ts`.
  3. Confirm `npm run build` passes cleanly with strict dead-link checking enabled.

## Changes made [2026-12-29]

Model: unknown

**Why**: Re-enable strict VitePress dead-link checking in CI/production builds by fixing all 886 pre-existing dead links in `content/tios-system/*.md`.

**Special things to note**:
- Zero dead links existed outside `content/tios-system/`.
- No `source-material/` files were modified.
- Original line endings (including CRLF in `content/.vitepress/config.ts`) were preserved.
- Status remains `claimed` pending fresh-context `/verify-simon` run by the parent Overseer (no subagent spawning tool is available in this environment).

**Change outline**:
- `content/.vitepress/config.ts`: Removed temporary `ignoreDeadLinks: true` and its comment.
- `content/tios-system/*.md` (61 files modified, 886 total link fixes):
  - **729 case-mismatched `OPxtoOPy` links** (27 targets × 27 files): Fixed `[OPxtoOPy](OPxtoOPy)` → `[OPxToOPy](OPxToOPy)` to match existing `.md` filenames (`OP1ToOP2`–`OP6ToOP5`).
  - **81 reversed `OPyExOPx` links** (9 targets × 9 files): Fixed symmetric table entries (`OP2ExOP1` → `OP1ExOP2`, `OP3ExOP1` → `OP1ExOP3`, `OP4ExOP1` → `OP1ExOP4`, `OP4ExOP2` → `OP2ExOP4`, `OP5ExOP1` → `OP1ExOP5`, `OP5ExOP2` → `OP2ExOP5`, `OP6ExOP1` → `OP1ExOP6`, `OP6ExOP2` → `OP2ExOP6`, `OP6ExOP5` → `OP5ExOP6`) to match existing routine pages.
  - **6 typo'd complex FPS stack link targets** (`PopOP1.md`, `PopOP3.md`, `PopOP5.md`, `PushOP1.md`, `PushOP3.md`, `PushOP5.md`): Fixed `[PopMCplxO1](PopCplxO1)` → `[PopMCplxO1](PopMCplxO1)` (×3) and `[PushMCplxO1](PushCplxO1)` → `[PushMCplxO1](PushMCplxO1)` (×3).
  - **70 non-page TI object type constants** (13 targets): Converted broken links to inline code (`` `CplxObj` `` 22, `` `RealObj` `` 18, `` `ListObj` `` 6, `` `CListObj` `` 5, `` `EquObj` `` 4, `` `NewEquObj` `` 4, `` `ProgObj` `` 3, `` `ProtProgObj` `` 2, `` `TempProgObj` `` 2, `` `AppObj` `` 1, `` `GDBObj` `` 1, `` `GroupObj` `` 1, `` `PictObj` `` 1).

## Steps to verify

1. Confirm `ignoreDeadLinks` is absent from `content/.vitepress/config.ts`.
2. Run `npm run build` (with Node 22 on `PATH`) and confirm exit code `0`, zero dead-link warnings/errors, and `content/.vitepress/dist/index.html` generated.
3. Inspect `git diff` on representative files from each category (`content/tios-system/OP1ToOP2.md`, `OP1ExOP2.md`, `PopOP1.md`, `PushOP1.md`, `StoOther.md`) and verify no `source-material/` files were modified.

## Verification brake

- **2026-12-29 — PASS** (Fresh `/verify-simon` subagent, `Model: unknown`, audited `f807c8f` + working tree): All 886 dead links across 61 files in `content/tios-system/*.md` verified with 0 unexpected diffs, 0 missing target pages, 0 edits to `source-material/`, `ignoreDeadLinks` removed from `content/.vitepress/config.ts` (CRLF preserved), and `npm run build` exited `0` (`build complete in 27.52s`, 0 dead links).

## Code improvement opportunities

- Consider adding a shared glossary or TI-OS variable-type reference page if readers later want clickable links for `RealObj`, `CplxObj`, `ListObj`, etc.
- Consider resolving the pre-existing Sass `legacy-js-api` deprecation warnings in VitePress build output as a separate maintenance ticket.

