# Overseer State — codingfor84.github.io

- **Budget mode**: `plenty` *(set 2026-12-29: everything in `ample` + up to 2 rollback-safe proactive bonus steps)*
- **Budget telemetry command**: `none`
- **Last updated**: `2026-12-29`

## Current Strategic Focus & Active Tracks

- **Focus (2026-12-29)**: Reach **First Major Milestone** — an AI agent autonomously writes, assembles, runs in a Linux TI-84+ emulator, inspects output/RAM/registers, and verifies a basic Z80 assembly program end to end.
- **Active tracks** *(run `list-issues --format md` for live ticket statuses — do not duplicate statuses here)*:
  - `agent-z80-toolchain` (`.agents/tracks/agent-z80-toolchain/map.md`): Toolchain, headless emulator CLI (`tools/ti84emu/`), core agent reference docs (`content/AGENT-INDEX.md`, `ram-vs-flash.md`, `ram-map-quick-ref.md`), and Milestone 1 spec (`milestone-1-spec.md`) all complete, independently verified, and merged on `main` (Tickets 28–32 resolved). Ready to run Milestone 1 against a TI-84+ OS v2.55MP `.rom` image (or BootFree + `.8xu`) once supplied.
  - `general`: Tickets 26 and 27 resolved (GitHub Pages workflow fixed; 886 `tios-system` dead links repaired; strict VitePress dead-link checks re-enabled).
  - `dev-guide` & `site-content-expansion`: secondary while driving the agent Z80 coding milestone.

## Active Request Queue

- `#1 [Task]` `[x]` Research Linux TI-84+ emulators & headless agent harness incl. hardware button simulation (Ticket 28) — completed `2026-12-29` (`research/linux-ti84-emulators.md`).
- `#2 [Task]` `[x]` Fix 886 dead links in `content/tios-system/` & re-enable strict VitePress dead-link checks (Ticket 27) — verified `PASS`, merged to `main`, and pushed `2026-12-29`.
- `#3 [Task]` `[x]` Research Linux Z80 assembly toolchain & canonical `ti83plus.inc` (Ticket 29) — completed `2026-12-29` (`research/linux-z80-toolchain.md`).
- `#4 [Task]` `[x]` Install & smoke-test `spasm-ng` + `rabbitsign` on Linux VM with Hello World `.8xp` (Ticket 30) — verified `PASS` (`c_990437019c507dc8`), merged to `main` `2026-12-29`.
- `#5 [Task]` `[x]` Build headless Linux C CLI MVP (`tools/ti84emu/`) around TilEm2 `libtilemcore` with synthetic Z80 ROM tests (Ticket 31) — verified `PASS` (`c_56b8fe5d5f71c767`), merged to `main` `2026-12-29`.
- `#6 [Task]` `[x]` Author core agent Z80 reference docs (`AGENT-INDEX.md`, RAM map, RAM vs. Flash guide), fix `AGENTS.md` `sidebar.js` path, and draft Milestone 1 spec (Ticket 32) — verified `PASS` (`c_f914229f344317af`), merged to `main` `2026-12-29`.
- `#7 [Task]` `[x]` Adaptive retro — captured wave friction + CEO `/deep-reasoning` enforcement nudge in `friction.md` and `Suggested skill updates` footer `2026-12-29`.

## Pending CEO Decisions / Awaiting Review

- **TI-84+ OS v2.55MP ROM supply**: Needed to run Milestone 1 (`COUNTER.8xp`) end to end against real TI-OS v2.55MP (either a `.rom` dump, or a `.8xu` update paired with BootFree).
- **Next wave choice**: (a) Run Milestone 1 end-to-end once ROM is available, (b) add monochrome TI-84+ hardware I/O ports & system hooks quick-reference docs + update `AGENT-INDEX.md` now that `tools/` is live, or (c) start C toolchain (`z88dk` / `sdcc`) research.

## Deferred Cleanup Queue

- `git worktree remove /home/spark/work/codingfor84.github.io-t27-230145 && git branch -d agent/fix-tios-system-dead-links` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t30-231539 && git branch -d agent/t30-z80-toolchain` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t31-231539 && git branch -d agent/t31-ti84emu-cli` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t32-231539 && git branch -d agent/t32-agent-ref-docs` *(merged into `main` on `2026-12-29`)*

## Rolling Handoff Note

- **2026-12-29**: Completed, independently verified (`PASS`), merged (`--no-ff`), and pushed Tickets 30 (`spasm-ng` + `rabbitsign` + `tools/z80-toolchain/`), 31 (`tools/ti84emu/` headless C CLI with pure-C `.8xp`/`.8xk` parsers, 0 warnings, 8/8 tests passing, installed at `$HOME/.local/bin/ti84emu`), and 32 (`content/AGENT-INDEX.md`, `ram-vs-flash.md`, `ram-map-quick-ref.md`, `AGENTS.md` `sidebar.js` fix, `milestone-1-spec.md`). Post-merge `npm run build`, `smoke-test.sh`, and `make -C tools/ti84emu test` all green.
