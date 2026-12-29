# Overseer State — codingfor84.github.io

- **Budget mode**: `plenty` *(set 2026-12-29: everything in `ample` + up to 2 rollback-safe proactive bonus steps)*
- **Budget telemetry command**: `none`
- **Last updated**: `2026-12-29`

## Current Strategic Focus & Active Tracks

- **Focus (2026-12-29)**: **100% of `content/public/pdf/z80_cpu_user_manual.pdf` (PDF 15–330 / printed 1–316)** is now converted to verbatim Markdown under `source-material/verbatim-extracts/z80_cpu_user_manual/`, independently verified (`PASS`), merged, and consolidated (front-half chapters + Tables 1–23 + Figures 1–41 + all **150 instruction cards** across all 11 Z80 instruction groups + 17 instruction diagrams). Ready to move to publishing & cross-linking into `content/` (Ticket 47), newcomer register-table explanations (Ticket 57), or TI-84+ assembly guides (Tickets 52–53).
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
- `#11 [Task]` `[x]` Convert `z80_cpu_user_manual.pdf` to Markdown pilot — Ticket 34 resolved & merged to `main` with CEO's 2 pilot adjustments (`Pin Description` moved into `pin-functions.md`; `[SIGNAL]{.overline}` spans) `2026-12-29`.
- `#12 [Task]` `[x]` Record mandatory `vitepress-docs` skill rule in `./AGENTS.md` + `.agents/overseer/rules.md`, update global `vitepress-docs` (`1f1c293`) and `pdf-to-markdown-high-quality` (`41bbe81`), and wire `markdown-it-bracketed-spans` + `.overline` CSS in VitePress `2026-12-29`.
- `#13 [Task]` `[x]` Convert Z80 CPU User Manual larger chunk (PDF 21–52, 32 pages, Figures 4–31, Tables 1–3) — Tickets 35 & 36 both verified `PASS` & merged `2026-12-29`.
- `#14 [Task]` `[x]` Add VitePress `features:` cards to `content/index.md` linking to key site sections (`npm run build` green) `2026-12-29`.
- `#15 [Task]` `[x]` Convert Z80 CPU User Manual Op Codes & Notation (PDF 53–78, Tables 4–20, Figures 32–41) split cleanly into 4 table-focused tickets (Tickets 37–40) — all 4 verified `PASS` & merged `2026-12-29`.
- `#16 [Task]` `[x]` Add GitHub navbar link (`socialLinks`) and `Edit this page on GitHub` (`editLink`) to `content/.vitepress/config.ts` (`npm run build` green) `2026-12-29`.
- `#17 [Q/Plan]` `[x]` Confirmed Z80 Instruction Set layout (PDF 85–329): 1 Markdown file per instruction (139 files in `instructions/`) + grouped index page, with 8-bit opcode bit-boxes converted to compact Markdown tables `2026-12-29`.
- `#18 [Task]` `[x]` Convert Z80 CPU User Manual Assembly Language & Status Indicator Flags (PDF 79–84, Tables 21–23, Ticket 41) — verified `PASS` & merged `2026-12-29`.
- `#19 [Task]` `[x]` Convert first 7 Z80 instruction pages (PDF 85–96, `LD r, r'` through `LD (IX+d), r` + `instructions/index.md`, Ticket 42) — verified `PASS`, merged, and pushed for CEO inspection `2026-12-29`.
- `#20 [Task]` `[x]` Build `scripts/check_instruction_cards.py` validator, log Ticket 47 (post-conversion cross-links & clarity sweep), and complete Wave 1 (Tickets 43–46: 65 instruction cards, PDF 97–185) — all 4 verified `PASS`, merged, consolidated into `instructions/index.md` & `settings.md`, and pushed `2026-12-29`.
- `#21 [Task]` `[x]` Convert Z80 Manual Wave 2 (Tickets 48–51, PDF 186–274: 48 cards + 13 bit-flow SVGs + 3 raster PNGs) — all 4 verified `PASS` (Ticket 50 fixed 4 leaked timing lines in Pass 1 and passed Pass 2 `c_a5531c2f3f2cec3d`), merged `--no-ff`, and consolidated `2026-12-29`.
- `#22 [Task]` `[x]` Log deferred content tickets requested by CEO: Ticket 52 (Getting Started with TI-84+ Assembly guide) and Ticket 53 (Incorporate & modernize *Learn TI-83 Plus Assembly In 28 Days*, checking v3.0 license first) `2026-12-29`.
- `#23 [Task]` `[x]` Convert Z80 Manual Wave 3 (Tickets 54–56, PDF 275–330: final 30 cards + `reti-daisy-chain.svg`) — all 3 verified `PASS`, merged `--no-ff`, consolidated into `instructions/index.md` (150 total cards, 0 errors) and `settings.md`, completing 100% of PDF 15–330 `2026-12-29`.
- `#24 [Task]` `[x]` Log deferred UX Ticket 57 (`57-z80-register-table-newcomer-explanations.md`) for newcomer-friendly Z80 register/opcode table explanations (`<!--@include: ...-->` `::: details` box and/or short link to explainer article) `2026-12-29`.

## Pending CEO Decisions / Awaiting Review

- *(none — Z80 CPU User Manual 100% converted, verified, merged, and pushed; ready for CEO to pick next priority: Ticket 47 publish/cross-links sweep, Ticket 57 register-table newcomer explanations, or Tickets 52–53)*

## Deferred Cleanup Queue

- `git worktree remove /home/spark/work/codingfor84.github.io-t27-230145 && git branch -d agent/fix-tios-system-dead-links` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t30-231539 && git branch -d agent/t30-z80-toolchain` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t31-231539 && git branch -d agent/t31-ti84emu-cli` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t32-231539 && git branch -d agent/t32-agent-ref-docs` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t33-235323 && git branch -d agent/t33-milestone-1` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t34-002142 && git branch -d agent/t34-z80-manual-pilot` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t36-004941 && git branch -d agent/t36-z80-hw-sw-addressing` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t35-004941 && git branch -d agent/t35-z80-timing-interrupts` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t38-010459 && git branch -d agent/t38-z80-opcodes-block-arithmetic` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t40-010459 && git branch -d agent/t40-z80-opcodes-jump-io-control` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t41-011907 && git branch -d agent/t41-z80-status-flags` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t37-010459 && git branch -d agent/t37-z80-opcodes-load-exchange` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t39-010459 && git branch -d agent/t39-z80-opcodes-rotate-bit` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t42-013914 && git branch -d agent/t42-z80-instructions-batch1` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t43-020053 && git branch -d agent/t43-z80-8bit-load-batch2` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t44-020053 && git branch -d agent/t44-z80-16bit-load` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t45-020053 && git branch -d agent/t45-z80-exchange-block` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t46-020053 && git branch -d agent/t46-z80-8bit-arithmetic` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t48-021024 && git branch -d agent/t48-z80-general-cpu-control` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t49-021024 && git branch -d agent/t49-z80-16bit-arithmetic` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t50-021024 && git branch -d agent/t50-z80-rotate-shift` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t51-021024 && git branch -d agent/t51-z80-bit-ops` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t54-022202 && git branch -d agent/t54-z80-jump` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t55-022202 && git branch -d agent/t55-z80-call-return` *(merged into `main` on `2026-12-29`)*
- `git worktree remove /home/spark/work/codingfor84.github.io-t56-022202 && git branch -d agent/t56-z80-io` *(merged into `main` on `2026-12-29`)*

## Rolling Handoff Note

- **2026-12-29**: **100% of `z80_cpu_user_manual.pdf` (PDF 15–330 / printed 1–316)** is now converted, independently verified (`PASS`), merged `--no-ff` onto `main`, consolidated (`instructions/index.md` = 150 cards across all 11 groups, `check_instruction_cards.py --check-index` = 0 errors), and pushed. Deferred Ticket 57 (newcomer register-table explanations) committed and pushed alongside Tickets 52–53 and Ticket 47.
