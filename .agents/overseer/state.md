# Overseer State — codingfor84.github.io

- **Budget mode**: `plenty` *(set 2026-12-29: everything in `ample` + up to 2 rollback-safe proactive bonus steps)*
- **Budget telemetry command**: `none`
- **Last updated**: `2026-12-29`

## Current Strategic Focus & Active Tracks

- **Focus (2026-12-29)**: Reach **First Major Milestone** — an AI agent autonomously writes, assembles, runs in a Linux TI-84+ emulator, inspects output/RAM/registers, and verifies a basic Z80 assembly program end to end.
- **Active tracks** *(run `list-issues --format md` for live ticket statuses — do not duplicate statuses here)*:
  - `agent-z80-toolchain` (`.agents/tracks/agent-z80-toolchain/map.md`): Phase 2 research complete — Tickets 28 (Linux TI-84+ emulators) and 29 (Linux Z80 assembly toolchain) resolved with full reports. Ready for CEO sign-off on emulator build path (`libtilemcore` CLI wrapper) + TI-84+ OS v2.55MP ROM supply.
  - `general`: Tickets 26 and 27 resolved (GitHub Pages workflow fixed; 886 `tios-system` dead links repaired; strict VitePress dead-link checks re-enabled).
  - `dev-guide` & `site-content-expansion`: secondary while driving the agent Z80 coding milestone.

## Active Request Queue

- `#1 [Task]` `[x]` Research Linux TI-84+ emulators & headless agent harness incl. hardware button simulation (Ticket 28) — completed `2026-12-29` (`research/linux-ti84-emulators.md`).
- `#2 [Task]` `[x]` Fix 886 dead links in `content/tios-system/` & re-enable strict VitePress dead-link checks (Ticket 27) — verified `PASS`, merged to `main`, and pushed `2026-12-29`.
- `#3 [Task]` `[x]` Research Linux Z80 assembly toolchain & canonical `ti83plus.inc` (Ticket 29) — completed `2026-12-29` (`research/linux-z80-toolchain.md`).

## Pending CEO Decisions / Awaiting Review

- **Emulator build direction (Ticket 28)**: Confirm whether to proceed with building the thin headless Linux C CLI wrapper around **TilEm2's `libtilemcore`** (recommended) vs. WabbitEmu's C core, and whether you have a full TI-84+ `.rom` dump or a `.8xu` v2.55MP OS file (which needs BootFree).
- **Next autonomous wave**: Confirm green-light to install/verify `spasm-ng` + `rabbitsign` on the VM, prototype the `libtilemcore` headless CLI, and draft the first end-to-end Z80 assembly milestone task + missing core agent reference docs (RAM map, RAM vs. Flash guide, agent index).

## Deferred Cleanup Queue

- `git worktree remove /home/spark/work/codingfor84.github.io-t27-230145 && git branch -d agent/fix-tios-system-dead-links` *(merged into `main` on `2026-12-29`)*

## Rolling Handoff Note

- **2026-12-29**: Completed Tickets 27 (886 dead links fixed, `npm run build` green with strict checks), 28 (Linux TI-84+ emulator research — recommends `libtilemcore` headless CLI wrapper), and 29 (Linux Z80 toolchain research — recommends `spasm-ng` + `rabbitsign`). All merged and pushed to `main`. Ready to start building the headless emulator CLI + `spasm-ng` pipeline and first Z80 coding milestone once CEO confirms.
