# 26 — Fix obsolete GitHub Pages workflow and make VitePress build self-contained

Type: task
Status: resolved
Review: auto
Blocked by:

## Executive Summary + Action Steps

- **Summary**: `.github/workflows/static.yml` was obsolete (targeted `master`, skipped `npm ci`/`npm run build`, uploaded non-existent `website/content/.vitepress/dist`, and lacked `paths:` filtering). Testing `npm run build` uncovered three build blockers: (1) retired `content/temp/index.md` referencing a missing `.svg`, (2) `content/.vitepress/theme/custom.scss` importing `../../../../MY LIBS/css/simon-vitepress.scss` outside the repo, and (3) 886 pre-existing dead links inside `content/tios-system/*.md`.
- **Action Steps**:
  - Updated `.github/workflows/static.yml` (Node 22, `npm ci`, `npm run build`, deploy `content/.vitepress/dist` on `main`, `paths:` filter for site/build files only + `workflow_dispatch`).
  - Vendored `simon-vitepress.scss` into `content/.vitepress/theme/simon-vitepress.scss` (CEO-approved) and updated `custom.scss` to `@use './simon-vitepress.scss';`.
  - Added `srcExclude: ['temp/**']` and temporary `ignoreDeadLinks: true` in `content/.vitepress/config.ts` (tracking the 886 `tios-system` dead links in follow-up Ticket 27).
  - Verified `npm run build` passes cleanly and fresh `/verify-simon` audit returned `PASS`.

## Acceptance Criteria

- [x] `.github/workflows/static.yml` triggers on pushes to `main` (plus `workflow_dispatch`), NOT `master`.
- [x] Workflow uses `paths:` filtering so commits touching only `.agents/`, `source-material/`, `TODO.md`, `AGENTS.md`, or `content/temp/**` do NOT trigger a build/deploy, while changes to `content/**` (excluding `content/temp/**`), `package.json`, `package-lock.json`, `patches/**`, or `.github/workflows/static.yml` DO trigger it.
- [x] Workflow installs Node 22, runs `npm ci` (applying `patch-package`), runs `npm run build`, and uploads `content/.vitepress/dist` to GitHub Pages.
- [x] `simon-vitepress.scss` is vendored inside `content/.vitepress/theme/` so CI builds without external relative paths.
- [x] `npm run build` completes cleanly locally with exit code 0 and outputs `content/.vitepress/dist/index.html`.
- [x] Retired `content/temp/` files are excluded from VitePress builds without destructive deletion, and pre-existing `tios-system` dead links are tracked in Ticket 27.

## Changes made

- `.github/workflows/static.yml`: Rewrote workflow to build VitePress (`npm ci` + `npm run build`) on Node 22, deploy `content/.vitepress/dist` on `main`, and filter triggers to site/build paths only.
- `content/.vitepress/theme/simon-vitepress.scss`: Vendored from `GDrive/Dev2/MY LIBS/css/simon-vitepress.scss` (CEO-approved).
- `content/.vitepress/theme/custom.scss`: Updated `@use` import to `./simon-vitepress.scss`.
- `content/.vitepress/config.ts`: Added `srcExclude: ['temp/**']` and temporary `ignoreDeadLinks: true` (pointing to Ticket 27).
- `.agents/tracks/general/27-fix-tios-system-dead-links.md`: Logged follow-up ticket for the 886 pre-existing dead links in `content/tios-system/`.

## Steps to verify

1. Run `npm run build` and confirm exit code `0` with `content/.vitepress/dist/index.html` generated and `content/.vitepress/dist/temp` absent.
2. Push to `main` and confirm the `Deploy VitePress site to Pages` workflow runs cleanly on GitHub Actions and deploys `codingfor84.github.io`.
3. Confirm a subsequent commit touching only `.agents/` does not trigger the workflow.

## Verification brake

- **2026-12-29 — PASS** (Fresh `/verify-simon` subagent, `Model: unknown`, audited `8fc1ac0` + working tree): YAML parsed cleanly, path filters and least-privilege permissions verified, zero external relative SCSS imports remain, `npm run build` exited `0` (`build complete in 28.31s`, `content/.vitepress/dist/index.html` 73,521 bytes, `temp/` excluded). Unverified locally: remote GitHub Actions execution (triggers on push to `main`).

## Code improvement opportunities

- `fetch-depth: 0` in `actions/checkout@v4` is unnecessary while `lastUpdated: true` is commented out in `content/.vitepress/config.ts`; consider adding `timeout-minutes` on both jobs.
- `simon-vitepress.scss:48` targets `.image-container[data-v-72cc4481]`, which depends on VitePress's compiled SFC scope hash and could stop matching after a VitePress upgrade.
- Build emits pre-existing Dart Sass `legacy-js-api` deprecation warnings and a Rollup >500 kB chunk warning (non-blocking).

## Completion checklist (do not skip)

- [x] All acceptance criteria checked and verified individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] `.agents/overseer/friction.md` updated (resolved workflow item pruned)
- [x] Committed and pushed to remote
