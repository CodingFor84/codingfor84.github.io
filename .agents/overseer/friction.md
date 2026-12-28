# Overseer Friction & Efficiency Backlog — codingfor84.github.io

*Updated: 2026-12-29*

## Tooling / Scripts / MCPs

- **2026-12-29**: *(Resolved in Ticket 26)* `.github/workflows/static.yml` updated to build VitePress on `main` with `paths:` filtering and vendored `simon-vitepress.scss`.
- **2026-12-29**: *(Resolved in Ticket 27)* All 886 pre-existing dead links in `content/tios-system/*.md` repaired and strict VitePress dead-link checking re-enabled.
- **2026-12-29**: `BASH_ENV=/home/spark/.bashrc` executes `cd /working_dir` on non-interactive Bash subshells, which breaks relative script invocations like `bash tools/.../smoke-test.sh` or `./tests/run-tests.sh` inside `make`. Workaround: use `env -u BASH_ENV` in Makefiles/scripts or pass `"$PWD/..."`.
- **2026-12-29**: Debian's `libtifiles2` 1.1.8 has an internal double-free/heap-corruption bug on missing or malformed `.8xp`/`.8xk` files; resolved in Ticket 31 by replacing `libtifiles2` with bounds-checked pure-C TI-83F / TIFL parsers (`tools/ti84emu/src/ti8xp.c`).
- **2026-12-29**: `spasm-ng` uses `spasm -H` (not `--version`) to print version info (`v0.5-beta.3`).
- **2026-12-29**: `npm run build` emits pre-existing Dart Sass `legacy-js-api` deprecation warnings (×6) and a Rollup `>500 kB` chunk warning (non-blocking; low-priority cleanup).

## Skills / Docs / `AGENTS.md`

- **2026-12-29**: *(Resolved in Ticket 32)* Updated `AGENTS.md` sidebar-row pointer from `content/.vitepress/config.ts` to `content/.vitepress/sidebar.js`.
- **2026-12-29**: CEO nudge — since Gemini Task mode subagents run on the lighter Helium model, enforce passing `../.agents/skills/deep-reasoning/SKILL.md` (and verifying the subagent followed it) on complex coding/planning/architecture delegations, or keep hard planning in the parent. Proposed for `overseer` skill via `/adaptive-skill`.
- **2026-12-29**: `content/AGENT-INDEX.md` still lists `tools/z80-toolchain/` and `tools/ti84emu/` as `Planned` (written in parallel during Ticket 32 before Tickets 30–31 merged); flip both rows to `Available` on the next doc pass.
- **2026-12-29**: VitePress dead-link error logs prefix relative targets with `./` (e.g. `./OP1toOP2`) even when source Markdown omits `./` (`[OP1toOP2](OP1toOP2)`).

## Codebase Refactors

- *(none logged yet)*
