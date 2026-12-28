# 32 - Core agent Z80 reference docs, AGENT-INDEX, AGENTS.md sidebar fix, and Milestone 1 spec

Status: resolved
Type: task
Review: auto
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Fill the immediate documentation gaps blocking AI agents from coding safely in monochrome TI-84+ Z80 assembly, fix the stale `sidebar.js` pointer in `AGENTS.md`, and define the first end-to-end Z80 assembly coding milestone task.
- **Action Steps**:
  1. Create `content/AGENT-INDEX.md` — a concise, grep-friendly index for AI agents mapping the 10 monochrome TI-84+ reference pillars to exact repo file paths (`content/ti-84-asm/`, `content/tios-system/`, `tools/z80-toolchain/`, `tools/ti84emu/`, `content/public/pdf/`) and noting what is covered vs. planned.
  2. Create `content/ti-84-asm/ram-vs-flash.md` — clear, verified reference comparing monochrome TI-84+ RAM assembly programs (`.8xp`, `$9D95` origin, `BB 6D` token, ~8,811-byte execution limit, write-back / self-modifying code, exit via `ret`) vs. Flash Applications (`.8xk`, `$4000` origin, 16 KB pages, read-only code, app header & signing with `rabbitsign`, exit via `bjump(_JForceCmdNoChar)`), plus a short eZ80/CE difference callout. Ground addresses and limits in existing repo SDK guide docs (`content/ti-84-asm/dev-guide/`).
  3. Create `content/ti-84-asm/ram-map-quick-ref.md` — grep-friendly monochrome TI-84+ RAM & safe-RAM quick-reference table grounded in `content/ti-84-asm/dev-guide/safe-ram-locations.md`, `content/ti-84-asm/dev-guide/z80-ram-structure.md`, and `content/ti-84-asm/dev-guide/system-flags.md` (covering `textShadow` `$8508`–`$8587`, `cmdShadow`, `plotSScreen`, `saveSScreen`, `appBackUpScreen`, `statVars`, `OP1`–`OP6`, `userMem` `$9D95`, and safe-use caveats).
  4. Wire the new `content/ti-84-asm/` pages into `content/.vitepress/sidebar.js` (and `content/AGENT-INDEX.md` cleanly — verify VitePress build has 0 dead links).
  5. Fix the stale sidebar file path in `AGENTS.md` (currently mentions `content/.vitepress/config.ts` for sidebar rows; update to `content/.vitepress/sidebar.js`).
  6. Draft `.agents/tracks/agent-z80-toolchain/milestone-1-spec.md` defining the first basic Z80 assembly coding task for an agent to complete, assemble, execute in `ti84emu`, and verify end to end once the TI-84+ OS v2.55MP ROM is supplied.

## Acceptance Criteria

- [x] `content/AGENT-INDEX.md` exists and links cleanly to real repo paths with 0 dead links.
- [x] `content/ti-84-asm/ram-vs-flash.md` and `content/ti-84-asm/ram-map-quick-ref.md` exist, follow repo writing style (`.agents/writing-style.md` — clear, simple, factual, grounded in existing SDK docs, no hallucinated addresses), and are added to `content/.vitepress/sidebar.js`.
- [x] `AGENTS.md` accurately points sidebar row edits to `content/.vitepress/sidebar.js`.
- [x] `.agents/tracks/agent-z80-toolchain/milestone-1-spec.md` defines a concrete, self-contained, testable basic Z80 assembly task (inputs, expected 16×8 screen output + key press interaction + register/RAM checks + pass criteria).
- [x] `npm run build` succeeds with exit code `0` and `0` dead links.

## Steps to verify

1. Run `export PATH="$HOME/.local/node22/bin:$HOME/.local/bin:$PATH" && npm run build` and confirm exit code `0` with `0` dead links.
2. Verify all addresses cited in `ram-map-quick-ref.md` and `ram-vs-flash.md` match `content/ti-84-asm/dev-guide/` or `content/tios-system/`.
3. Check `AGENTS.md` to confirm `content/.vitepress/sidebar.js` is referenced for sidebar updates.

## Changes made 2026-12-29

- **Model:** unknown
- **Why:** Provide grounded, grep-friendly monochrome TI-84+ Z80 reference docs (`AGENT-INDEX.md`, `ram-vs-flash.md`, `ram-map-quick-ref.md`), fix the stale sidebar file pointer in `AGENTS.md`, and define the concrete Milestone 1 end-to-end Z80 assembly task.
- **Special things to note:**
  - `textShadow` is documented at **`$8508`–`$8587`** (128 bytes = 16×8), explicitly correcting the `$86E8` mistake.
  - `ram-map-quick-ref.md` clearly distinguishes addresses verified directly in `content/ti-84-asm/dev-guide/` (`safe-ram-locations`, `z80-ram-structure`, `op1-through-op6-ram-registers`, `system-flags`) from standard `ti83plus.inc` numeric equates (`curRow`/`curCol`, `OP1` base `$8478`, `textShadow` `$8508`, `flags` `$89F0`, `plotSScreen` `$9340`, `cmdShadow` `$966E`, `userMem` `$9D95`).
  - Added a top-level `'/ti-84-asm/'` entry to `content/.vitepress/sidebar.js`; VitePress longest-prefix matching preserves the existing `'/ti-84-asm/dev-guide/'` sidebar untouched.
  - Non-VitePress paths (`tools/`, `.agents/`, `content/public/pdf/`) are formatted as inline code in `AGENT-INDEX.md` rather than Markdown links so VitePress strict dead-link checks pass with 0 dead links.
- **Change outline:**
  - Added `content/AGENT-INDEX.md` (10-pillar reference index mapping Available vs. Planned repo paths)
  - Added `content/ti-84-asm/ram-vs-flash.md` (`.8xp` vs. `.8xk` comparison + eZ80/CE callout)
  - Added `content/ti-84-asm/ram-map-quick-ref.md` (RAM/safe-RAM table, partition order, key `IY` flags)
  - Updated `content/.vitepress/sidebar.js` (added `'/ti-84-asm/'` Quick References + Full References sidebar)
  - Updated `AGENTS.md` (fixed stale `content/.vitepress/config.ts` sidebar-row reference to `content/.vitepress/sidebar.js`)
  - Added `.agents/tracks/agent-z80-toolchain/milestone-1-spec.md` (interactive `COUNTER` `.8xp` Milestone 1 spec)
- **Developer check:** `export PATH="$HOME/.local/node22/bin:$HOME/.local/bin:$PATH" && npm run build` exited `0` (`build complete in 29.18s.`, `0` dead links).

## Verification brake

- **2026-12-29 — Fresh `/verify-simon` Subagent ID `c_f914229f344317af` (`Model: unknown`) — Verdict: `PASS`**
  - Audited `1d2c4cbc574993183ff783e98c835633ad399fdf..0682069`.
  - Verified all TI-84+ hex addresses and byte counts (`textShadow` `$8508`–`$8587`, `userMem` `$9D95`, safe RAM areas, `IY` system flags, Flash App exit sequence), `AGENTS.md` `sidebar.js` fix, `sidebar.js` longest-prefix routing, `milestone-1-spec.md`, and clean `npm run build` (`26.12s`, `0` dead links).

## Code improvement opportunities

- Direct monochrome TI-84+ hardware I/O port quick-reference page (keypad port `$01`, LCD ports `$10`/`$11`, memory banking ports `$06`/`$07`, interrupt ports) is not yet written under `content/ti-84-asm/`; consider a follow-up ticket once `ti84emu` + Milestone 1 are running.
- `content/.vitepress/config.ts` nav bar currently only links to `/ti-84-asm/dev-guide/introduction/` and `/tios-system/`; consider adding a link to the Quick References / Agent Index when ready for human visitors.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
