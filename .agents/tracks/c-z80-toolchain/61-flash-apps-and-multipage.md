# Ticket 61: Single-Page & Multi-Page Flash/ROM Apps (`.8xk`) in C

- **Status:** `resolved`
- **Type:** `research`
- **Review:** `auto`
- **Track:** `c-z80-toolchain`

## Goal

Empirically build, sign, install, and run live in `ti84emu` on TI-84+ OS `2.55MP` both a single-page and a multi-page (2+ 16 KiB pages) `.8xk` Flash app in C via `z88dk`.

## Outcome

- Completed live in `ti84emu` on OS `2.55MP`; full verified commands, trampoline template, and live outputs saved in `.agents/tracks/c-z80-toolchain/scratch/04-flash-apps-and-multipage.md`.
- **Key findings:** `z88dk` supports `-subtype=app_one_page`, `app_first_page`, and `app_sub_page`, combined via `z88dk-appmake +ti83papp -j -p page0,page1 -o app.8xk`, and embeds the `0104` freeware Rabin signing key directly (no external `0104.key` or `rabbitsign` required). Both single-page (`sccz80` & `zsdcc`) and a 2-page `69,952 B` `.8xk` C app (Page 0 calling Page 1 via a 14-byte RAM trampoline in `saveSScreen`) ran and exited cleanly on live TI-OS `2.55MP`.
