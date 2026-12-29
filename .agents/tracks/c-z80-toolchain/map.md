# Track: C Programming for Monochrome TI-84+ (`c-z80-toolchain`)

**Goal:** Empirically investigate, benchmark, and document C programming for the monochrome TI-84+ (Z80) — covering both `.8xp` RAM programs and single/multi-page `.8xk` Flash apps — then publish polished public guides on `codingfor84.github.io` alongside private Gemini+VM research docs linked from a central internal C-programming index.

## Tickets

| ID | File | Scope | Status | Review |
| --- | --- | --- | --- | --- |
| 58 | `58-toolchain-and-ecosystem.md` | Install & verify `z88dk` (`sccz80` + `zsdcc`) on VM; survey alternative C compilers & TI-84+ C libraries | `claimed` | `auto` |
| 59 | `59-compilers-bloat-and-hybrid.md` | Empirical benchmarks: `sccz80` vs `zsdcc` vs raw `spasm` ASM (bloat, `printf` vs `bcall`, basic constructs, hybrid C+ASM) | `open` | `auto` |
| 60 | `60-ram-safety-and-debugging.md` | Stack & heap RAM management on TI-84+, crash-safety guidelines, and `ti84emu` debugging/logging workflows | `open` | `auto` |
| 61 | `61-flash-apps-and-multipage.md` | Single-page & multi-page `.8xk` Flash/ROM apps in C (`z88dk` + `rabbitsign`), banking/trampolines, live verification | `open` | `auto` |
| 62 | `62-publish-c-docs-and-index.md` | Polish via `/perfect-docs-simon`, `/docs-craft-simon`, `/vitepress-docs`; publish public site articles + private research docs + central Gemini C index | `open` | `gate` |

## Scratch Output Directory

Raw empirical notes, compiler logs, disassembly snippets, and benchmark tables are collected in `.agents/tracks/c-z80-toolchain/scratch/` during Tickets 58–61 and synthesized in Ticket 62.
