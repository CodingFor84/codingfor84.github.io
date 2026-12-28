# 32 - Core agent Z80 reference docs, AGENT-INDEX, AGENTS.md sidebar fix, and Milestone 1 spec

Status: ready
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

- [ ] `content/AGENT-INDEX.md` exists and links cleanly to real repo paths with 0 dead links.
- [ ] `content/ti-84-asm/ram-vs-flash.md` and `content/ti-84-asm/ram-map-quick-ref.md` exist, follow repo writing style (`.agents/writing-style.md` — clear, simple, factual, grounded in existing SDK docs, no hallucinated addresses), and are added to `content/.vitepress/sidebar.js`.
- [ ] `AGENTS.md` accurately points sidebar row edits to `content/.vitepress/sidebar.js`.
- [ ] `.agents/tracks/agent-z80-toolchain/milestone-1-spec.md` defines a concrete, self-contained, testable basic Z80 assembly task (inputs, expected 16×8 screen output + key press interaction + register/RAM checks + pass criteria).
- [ ] `npm run build` succeeds with exit code `0` and `0` dead links.

## Steps to verify

1. Run `export PATH="$HOME/.local/node22/bin:$HOME/.local/bin:$PATH" && npm run build` and confirm exit code `0` with `0` dead links.
2. Verify all addresses cited in `ram-map-quick-ref.md` and `ram-vs-flash.md` match `content/ti-84-asm/dev-guide/` or `content/tios-system/`.
3. Check `AGENTS.md` to confirm `content/.vitepress/sidebar.js` is referenced for sidebar updates.

## Changes made

- *(to be filled during implementation)*

## Verification brake

- *(to be filled by fresh `/verify-simon` subagent)*

## Code improvement opportunities

- *(to be filled if applicable)*

## Completion checklist (do not skip)

- [ ] All Acceptance Criteria verified and checked off individually
- [ ] Fresh `/verify-simon` subagent returned `PASS`
- [ ] Ticket status updated and committed
