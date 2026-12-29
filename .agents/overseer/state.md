# Overseer State — codingfor84.github.io

- **Budget mode**: `plenty` *(set 2026-12-29: everything in `ample` + up to 2 rollback-safe proactive bonus steps)*
- **Budget telemetry command**: `none`
- **Last updated**: `2026-12-29`

## Current Strategic Focus & Active Tracks

- **Focus (2026-12-29)**: **First Major Milestone ACHIEVED** (Ticket 33 merged & verified on live TI-84+ OS `2.55MP`). Next: align on VitePress site architecture + verbatim-vs-living-docs policy, and expand monochrome TI-84+ quick references (hardware I/O ports, system hooks) and C-to-Z80 toolchain research.
- **Active tracks** *(run `list-issues --format md` for live ticket statuses — do not duplicate statuses here)*:
  - `agent-z80-toolchain` (`.agents/tracks/agent-z80-toolchain/map.md`): Milestone 1 (`COUNTER.8xp` assembled with `spasm`, transferred via Silent Link into live TI-84+ OS `2.55MP` in `ti84emu`, driven with hardware keys, verified across 4 checkpoints) complete, independently verified (`PASS`), and merged on `main` (Tickets 28–33 resolved).
  - `general`: Tickets 26 and 27 resolved (GitHub Pages workflow fixed; 886 `tios-system` dead links repaired; strict VitePress dead-link checks re-enabled).
  - `dev-guide` & `site-content-expansion`: secondary while driving the agent Z80 coding milestone.

## Active Request Queue

- `#1 [Task]` `[x]` Research Linux TI-84+ emulators & headless agent harness incl. hardware button simulation (Ticket 28) — completed `2026-12-29` (`research/linux-ti84-emulators.md`).
- `#2 [Task]` `[x]` Fix 886 dead links in `content/tios-system/` & re-enable strict VitePress dead-link checks (Ticket 27) — verified `PASS`, merged to `main`, and pushed `2026-12-29`.
- `#3 [Task]` `[x]` Research Linux Z80 assembly toolchain & canonical `ti83plus.inc` (Ticket 29) — completed `2026-12-29` (`research/linux-z80-toolchain.md`).
- `#4 [Task]` `[x]` Install & smoke-test `spasm-ng` + `rabbitsign` on Linux VM with Hello World `.8xp` (Ticket 30) — verified `PASS` (`c_990437019c507dc8`), merged to `main` `2026-12-29`.
- `#5 [Task]` `[x]` Build headless Linux C CLI MVP (`tools/ti84emu/`) around TilEm2 `libtilemcore` with synthetic Z80 ROM tests (Ticket 31) — verified `PASS` (`c_56b8fe5d5f71c767`), merged to `main` `2026-12-29`.
- `#6 [Task]` `[x]` Author core agent Z80 reference docs (`AGENT-INDEX.md`, RAM map, RAM vs. Flash guide), fix `AGENTS.md` `sidebar.js` path, and draft Milestone 1 spec (Ticket 32) — verified `PASS` (`c_f914229f344317af`), merged to `main` `2026-12-29`.
- `#7 [Task]` `[x]` Adaptive retro — applied `/deep-reasoning` enforcement to `overseer`, updated `github-repos`, created `.agents/overseer/rules.md` `2026-12-29`.
- `#8 [Task]` `[x]` Run Milestone 1 end-to-end (`COUNTER.8xp` on live TI-84+ OS `2.55MP` via Silent Link, Ticket 33) — verified `PASS` (`c_5e31753283199e27`), merged to `main` `2026-12-29`.
- `#9 [Task]` `[x]` Link new Markdown explainer docs (`ram-vs-flash`, `ram-map-quick-ref`, `AGENT-INDEX`) into VitePress top nav, homepage, and `/AGENT-INDEX` sidebar `2026-12-29`.
- `#10 [Q/Plan]` `[x]` Aligned with CEO on site architecture (let `content/` evolve freely with clean menus + cross-links + gradual `/perfect-docs-simon`; keep verbatim extracts preserved in `source-material/verbatim-extracts/`) and repo separation (coding projects separate from reference site; tools possibly a sibling repo later) `2026-12-29`.
- `#11 [Task]` `[/]` Convert `z80_cpu_user_manual.pdf` to Markdown — Ticket 34: Document Map (`settings.md`) + first 2 pilot sections (`architectural-overview.md`, `pin-functions.md`) for CEO review.

## Pending CEO Decisions / Awaiting Review

- **Verbatim TI extracts vs. living curated docs**: Decide whether to keep verbatim extracts preserved under `source-material/verbatim-extracts/` (or a separate read-only archive) while evolving `content/` freely as a curated, `/perfect-docs-simon`-aligned site, OR keep `content/ti-84-asm/dev-guide/` + `content/tios-system/` verbatim and place new curated guides alongside them.
- **Next wave choice**: (a) Plan site architecture + `/perfect-docs-simon` alignment, (b) add monochrome TI-84+ hardware I/O ports & system hooks quick-reference docs, (c) start C toolchain (`z88dk` / `sdcc`) research, or (d) back up `ti84plus.rom` to Google Drive.

## Deferred Cleanup Queue

- `git worktree remove /home/spark/work/codingfor84.github.io-t27-230145 && git branch -d agent/fix-tios-system-dead-links` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t30-231539 && git branch -d agent/t30-z80-toolchain` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t31-231539 && git branch -d agent/t31-ti84emu-cli` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t32-231539 && git branch -d agent/t32-agent-ref-docs` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t33-235323 && git branch -d agent/t33-milestone-1` *(merged into `main` on `2026-12-29`)*

## Rolling Handoff Note

- **2026-12-29**: **Milestone 1 ACHIEVED & merged** (Ticket 33, verified `PASS` by `c_5e31753283199e27`): Silent-Link `.8xp` transfer in `tools/ti84emu/src/ti8xp.c`, `tools/z80-toolchain/examples/counter.asm`, and `tools/z80-toolchain/verify-milestone-1.sh` all pass against live TI-84+ OS `2.55MP` (`$HOME/.local/share/ti84emu/ti84plus.rom`). Wired `Quick References` (`ram-vs-flash`, `ram-map-quick-ref`, `AGENT-INDEX`) into VitePress top nav, homepage, and `/AGENT-INDEX` sidebar; `npm run build` green. Next: align with CEO on site architecture + verbatim-vs-living-docs policy and next wave.
