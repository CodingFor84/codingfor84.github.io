# Ticket 58: Install & Verify `z88dk` Toolchain + Survey C Ecosystem & Libraries

- **Status:** `resolved`
- **Type:** `research`
- **Review:** `auto`
- **Track:** `c-z80-toolchain`

## Goal

1. Install `z88dk` (with both `sccz80` and `zsdcc` compiler backends) into `$HOME/.local/z88dk` on the Linux VM and verify compiling and running minimal monochrome TI-84+ `.8xp` (and `.8xk` if supported out of the box) test binaries live in `ti84emu` against TI-84+ OS `2.55MP`.
2. Survey `z88dk`'s `sccz80` vs `zsdcc` architecture/options, alternative C compilers for Z80 / TI-84+, and existing TI-84+-specific C libraries.
3. Dump all raw findings into `.agents/tracks/c-z80-toolchain/scratch/01a-z88dk-install-smoketest.md` and `01b-ecosystem-survey.md`.

## Acceptance Criteria

- [x] `zcc`, `z88dk-z80asm`, `zsdcc`, and `z88dk-appmake` installed and runnable from `$HOME/.local/z88dk/bin` (persisted in `$HOME`).
- [x] Minimal C program compiled with both `sccz80` and `zsdcc` into `.8xp` and verified executing cleanly in `ti84emu` on live OS `2.55MP`.
- [x] Ecosystem survey covers `sccz80` vs `zsdcc`, standalone `SDCC`, `Small-C`/`TISCC`, `CEdev` contrast, and existing TI-84+ C libraries with verified source URLs.
- [x] Scratch docs include an **Executive Summary + Action Steps** section.

## Completion checklist (do not skip)

- [x] All acceptance criteria verified.
- [x] Scratch docs written and reviewed (`01a-z88dk-install-smoketest.md`, `01b-ecosystem-survey.md`).
- [x] Status updated.
