# Overseer State — codingfor84.github.io

- **Budget mode**: `plenty` *(set 2026-12-29: everything in `ample` + up to 2 rollback-safe proactive bonus steps)*
- **Budget telemetry command**: `none`
- **Last updated**: `2026-12-29`

## Current Strategic Focus & Active Tracks

- **Focus (2026-12-29)**: Reach **First Major Milestone** — an AI agent autonomously writes, assembles, runs in a Linux TI-84+ emulator, inspects output/RAM/registers, and verifies a basic Z80 assembly program end to end.
- **Active tracks** *(run `list-issues --format md` for live ticket statuses — do not duplicate statuses here)*:
  - `agent-z80-toolchain` (`.agents/tracks/agent-z80-toolchain/map.md`): CEO approved `libtilemcore` headless Linux CLI wrapper (keeping BootFree/WabbitEmu/N84 as reference links) + `spasm-ng`/`rabbitsign` install + missing core agent reference docs & Milestone 1 spec (Tickets 30, 31, 32 in progress).
  - `general`: Tickets 26 and 27 resolved (GitHub Pages workflow fixed; 886 `tios-system` dead links repaired; strict VitePress dead-link checks re-enabled).
  - `dev-guide` & `site-content-expansion`: secondary while driving the agent Z80 coding milestone.

## Active Request Queue

- `#1 [Task]` `[x]` Research Linux TI-84+ emulators & headless agent harness incl. hardware button simulation (Ticket 28) — completed `2026-12-29` (`research/linux-ti84-emulators.md`).
- `#2 [Task]` `[x]` Fix 886 dead links in `content/tios-system/` & re-enable strict VitePress dead-link checks (Ticket 27) — verified `PASS`, merged to `main`, and pushed `2026-12-29`.
- `#3 [Task]` `[x]` Research Linux Z80 assembly toolchain & canonical `ti83plus.inc` (Ticket 29) — completed `2026-12-29` (`research/linux-z80-toolchain.md`).
- `#4 [Task]` `[/]` Install & smoke-test `spasm-ng` + `rabbitsign` on Linux VM with Hello World `.8xp` (Ticket 30) — subagent dispatched `2026-12-29`.
- `#5 [Task]` `[/]` Build headless Linux C CLI MVP (`tools/ti84emu/`) around TilEm2 `libtilemcore` with synthetic Z80 ROM tests (Ticket 31) — subagent dispatched `2026-12-29`.
- `#6 [Task]` `[/]` Author core agent Z80 reference docs (`AGENT-INDEX.md`, RAM map, RAM vs. Flash guide), fix `AGENTS.md` `sidebar.js` path, and draft Milestone 1 spec (Ticket 32) — subagent dispatched `2026-12-29`.
- `#7 [Task]` `[ ]` Adaptive retro — review wave friction and update skills/memories if needed.

## Pending CEO Decisions / Awaiting Review

- **TI-84+ OS v2.55MP ROM supply**: CEO noted they think they have a `.rom` file and will check later — not blocking Tickets 30–32 (which test against synthetic Z80 ROMs), needed only when running Milestone 1 against real TI-OS v2.55MP.

## Deferred Cleanup Queue

- `git worktree remove /home/spark/work/codingfor84.github.io-t27-230145 && git branch -d agent/fix-tios-system-dead-links` *(merged into `main` on `2026-12-29`)*

## Rolling Handoff Note

- **2026-12-29**: CEO approved Option 1 (`libtilemcore` headless Linux CLI wrapper, keeping BootFree/WabbitEmu/N84 as references) and green-lit Tickets 30, 31, and 32. Installed `rabbitsign`, `libglib2.0-dev`, `libpng-dev`, `libticalcs-dev`, `libtifiles-dev` on VM and dispatched 3 parallel isolated-worktree implementer subagents for Tickets 30, 31, and 32.
