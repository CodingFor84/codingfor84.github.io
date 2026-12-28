# Overseer Friction & Efficiency Backlog — codingfor84.github.io

*Updated: 2026-12-29 (pinned to `codingfor84.github.io@8fc1ac0`)*

## Tooling / Scripts / MCPs

- **2026-12-29**: *(Resolved in Ticket 26)* `.github/workflows/static.yml` updated to build VitePress on `main` with `paths:` filtering and vendored `simon-vitepress.scss`.
- **2026-12-29**: 886 pre-existing dead links inside `content/tios-system/*.md` required temporary `ignoreDeadLinks: true` in `content/.vitepress/config.ts` — tracked in Ticket 27 (`.agents/tracks/general/27-fix-tios-system-dead-links.md`).

## Skills / Docs / `AGENTS.md`

- **2026-12-29** (`codingfor84.github.io@5c55666`): `AGENTS.md` still instructs agents to add sidebar rows in `content/.vitepress/config.ts`, whereas commit `5771cf0` moved the sidebar into `content/.vitepress/sidebar.js`. Update that path in `AGENTS.md` on the next doc/maintenance pass.

## Codebase Refactors

- *(none logged yet)*
