# Overseer Friction & Efficiency Backlog — codingfor84.github.io

*Updated: 2026-12-29*

## Tooling / Scripts / MCPs

- **2026-12-29**: *(Resolved in Ticket 26)* `.github/workflows/static.yml` updated to build VitePress on `main` with `paths:` filtering and vendored `simon-vitepress.scss`.
- **2026-12-29**: *(Resolved in Ticket 27)* All 886 pre-existing dead links in `content/tios-system/*.md` repaired and strict VitePress dead-link checking re-enabled.
- **2026-12-29**: `npm run build` emits pre-existing Dart Sass `legacy-js-api` deprecation warnings (×6) and a Rollup `>500 kB` chunk warning (non-blocking; low-priority cleanup).

## Skills / Docs / `AGENTS.md`

- **2026-12-29** (`codingfor84.github.io@5c55666`): `AGENTS.md` still instructs agents to add sidebar rows in `content/.vitepress/config.ts`, whereas commit `5771cf0` moved the sidebar into `content/.vitepress/sidebar.js`. Update that path in `AGENTS.md` on the next doc/maintenance pass.
- **2026-12-29**: VitePress dead-link error logs prefix relative targets with `./` (e.g. `./OP1toOP2`) even when source Markdown omits `./` (`[OP1toOP2](OP1toOP2)`).

## Codebase Refactors

- *(none logged yet)*
