# Overseer State — codingfor84.github.io

- **Budget mode**: `plenty` *(set 2026-12-29: everything in `ample` + up to 2 rollback-safe proactive bonus steps)*
- **Budget telemetry command**: `none`
- **Last updated**: `2026-12-29`

## Current Strategic Focus & Active Tracks

- **Focus (2026-12-29)**: **Monochrome TI-84+ C Programming guides (Tickets 58–62) are live on `main`!** All 6 public VitePress guides (`content/ti-84-c/`), 3 private Gemini+VM research docs (`research/c-z80/`), and the central agent C index (`research/c-z80/AGENT-C-INDEX.md`) merged `--no-ff` into `main` after CEO approval. Sibling repo `CodingFor84/ti84-tools` also merged & pushed `ti84emu` hardware-exception + TI-OS `"RAM cleared"` crash detection (`9a874b1`, 14/14 CTest green).
- **Active tracks** *(run `list-issues --format md` for live ticket statuses — do not duplicate statuses here)*:
  - `c-z80-toolchain` (`.agents/tracks/c-z80-toolchain/map.md`): Complete (Tickets 58–62 resolved on `main`; living docs to be refined as real TI-84+ C projects progress).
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
- `#25 [Task]` `[x]` Run `/codebase-cleanup` — removed all 25 merged worktrees & local `agent/*` branches cleanly (`5fd65d0`) `2026-12-29`.
- `#26 [Task]` `[x]` Implement, verify (`PASS`, Pass 2 `c_e1905fbf1ea263dc`), apply CEO polish (stripped all internal notes, dropped `Group` suffixes, listed statements, rebuilt instruction index), and merge Tickets 47 & 57 + 3 Rotate/Shift PNG→SVG replacements into `main` `2026-12-29`.
- `#27 [Q]` `[x]` Diagnosed `https://codingfor84.github.io/` 404; CEO switched GitHub Pages Source to **GitHub Actions** `2026-12-29`.
- `#28 [Task]` `[x]` Updated `vitepress-docs` and `perfect-docs-simon` in `SimonEast/.agents` (`3082126`) plus repo `./AGENTS.md`, `.agents/writing-style.md`, and `.agents/overseer/rules.md` to ban internal notes on published site pages `2026-12-29`.
- `#29 [Task]` `[x]` Split `tools/` into sibling repo `CodingFor84/ti84-tools`, ported `ti84emu` to zero-dependency cross-platform CMake + Ninja + CTest (`926eb74`, verified `PASS`, Linux/macOS/Windows CI green), tagged `v0.1.0`, and removed `tools/` from `codingfor84.github.io` `2026-12-29`.
- `#30 [Task]` `[x]` Empirical TI-84+ C programming investigation (`z88dk` `sccz80` vs `zsdcc` vs `spasm`, RAM/stack/heap safety, hybrid C+ASM, single & 2-page `.8xk` Flash apps — Tickets 58–61 resolved on `main` `26697af`) `2026-12-29`.
- `#31 [Task]` `[x]` Publish 6 public VitePress C guides (`content/ti-84-c/`), 3 private research docs (`research/c-z80/`), and central agent index (`research/c-z80/AGENT-C-INDEX.md`) — Ticket 62 verified `PASS`, polished with `ti84emu` link + ASM library wrapping note, approved by CEO, and merged `--no-ff` into `main` `2026-12-29`.
- `#32 [Task]` `[x]` Implement hardware exception + TI-OS `"RAM cleared"` crash detection in `CodingFor84/ti84-tools` (`9a874b1`) — independently verified `PASS` (14/14 CTest + live TI-OS `2.55MP`), merged to `main`, installed to `$HOME/.local/bin/ti84emu`, and pushed `2026-12-29`.
- `#33 [Task]` `[x]` Audited PDF-converted docs for obsolete PC tools/workflows and added monochrome TI-84+ / TI-84+ SE hardware/OS difference notes across 16 doc pages (`97e2a66`) `2026-12-29`.
- `#34 [Task]` `[x]` Added superseded notices across 16 full pages and 3 partial pages in `content/ti-84-asm/dev-guide/`, and modernized 6 minor-mention pages with current replacements while preserving TI-83+ notes (`870b718`) `2026-12-30`.
- `#35 [Task]` `[x]` Created TI-83/TI-84 model comparison & TI-84 Plus CE (eZ80) orientation page (`content/models-and-ce.md`), wired into nav/sidebar/homepage, and linked from 6 key site pages (`1594089`) `2026-12-30`.
- `#36 [Task]` `[x]` Added clear 1–2 line summaries of what each instruction does and when to use it for all 150 Z80 instructions in `content/ti-84-asm/z80-manual/instructions/index.md` (plus command-family overviews under all 11 category headings) `2026-12-30`.
- `#37 [Task]` `[x]` Updated `content/.vitepress/config.ts` `markdown.config` `replacements` rule to disable `(C)`/`(R)`/`(TM)` symbol auto-replacement while preserving curly quotes, en/em-dashes, ellipses, and `±` (`npm run build` green, 0 stray `©`/`®` in Z80 manual HTML) `2026-12-30`.

## Pending CEO Decisions / Awaiting Review

- *(none)*

## Deferred Cleanup Queue

- Worktree `/home/spark/work/codingfor84.github.io-t47-t57-025019` + local/remote branch `agent/t47-t57-publish-z80-manual` (merged cleanly into `main` on `2026-12-29`).
- Worktree `/home/spark/work/codingfor84.github.io-t62-085212` + local/remote branch `agent/t62-publish-c-docs-and-index` (merged cleanly into `main` on `2026-12-29`).
- Worktree `/home/spark/work/ti84-tools-crash-detect-090239` + local branch `agent/ti84emu-crash-reset-detection` in `CodingFor84/ti84-tools` (merged cleanly into `main` on `2026-12-29`).

## Rolling Handoff Note

- **2026-12-30**: Updated `content/.vitepress/config.ts` to keep `typographer: true` (curly quotes, `--`/`---` dashes, `...`, `+-`) while disabling `(C)`/`(R)`/`(TM)` → `©`/`®`/`™` auto-replacements so Z80 register/flag notation renders literally (`npm run build` green).
