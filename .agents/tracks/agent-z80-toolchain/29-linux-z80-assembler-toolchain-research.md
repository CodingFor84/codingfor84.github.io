# 29 — Research Linux Z80 assembly toolchain and canonical ti83plus.inc

Type: research
Status: resolved
Review: auto
Blocked by:

## Question

What is the cleanest, most reliable Linux-native Z80 assembly build pipeline for AI agents targeting the monochrome TI-84+ (producing valid `.8xp` RAM programs and `.8xk` Flash apps)?

Specifically evaluate:
1. Linux-buildable Z80 assemblers (`spasm-ng`, `fasmg`, `z88dk-z80asm`, `sjasmplus`, `brass`, etc.) — buildability on Ubuntu Linux x64, direct `.8xp` / `.8xk` output support, macro support, and syntax compatibility with standard TI-84+ examples.
2. Canonical `ti83plus.inc` (equates for B_CALLs, RAM addresses, flags, tokens) — authoritative upstream sources, licensing, and whether we can bundle/reference it cleanly in this repo.
3. Flash app signing (`rabbitsign`) and `.8xp` packaging tools on Linux.
4. Minimal end-to-end "Hello World" `.asm` → `.8xp` recipe an agent can run to prove the build pipeline works before emulator execution.

## Report location

- `.agents/tracks/agent-z80-toolchain/research/linux-z80-toolchain.md`

## Answer

- **Recommended assembler**: **`spasm-ng`** (`alberthdev/spasm-ng`, GPL-2.0) — builds cleanly on Ubuntu Linux (`make NO_APPSIGN=1`), natively outputs `.8xp` / `.8xv` / `.8xk` files, and supports standard `ti83plus.inc`, `bcall(...)`, and `.org userMem - 2`.
- **Flash app signing**: **`rabbitsign`** (`abbrev/rabbitsign`, GPL-3.0+, available directly via `apt-get install rabbitsign` with the `0104` freeware key built in).
- **`ti83plus.inc` licensing note**: Both `spasm-ng/inc/ti83plus.inc` and WikiTI's version carry Texas Instruments copyright notices (not an open-source license), so fetch externally for builds or use minimal numeric equates for small docs examples rather than committing the full file without legal check.
- Full comparison and verified Hello World `.asm` recipe: [`research/linux-z80-toolchain.md`](./research/linux-z80-toolchain.md).
