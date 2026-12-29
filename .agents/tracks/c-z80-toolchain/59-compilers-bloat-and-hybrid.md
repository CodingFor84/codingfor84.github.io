# Ticket 59: Empirical Benchmarks — `sccz80` vs `zsdcc` vs Raw Z80 ASM, Bloat Analysis & Hybrid C+ASM

- **Status:** `resolved`
- **Type:** `research`
- **Review:** `auto`
- **Track:** `c-z80-toolchain`

## Goal

Empirically test and measure the historical "C is too bloated for TI-84+ RAM" claim by compiling and running a controlled suite of `.8xp` programs across `z88dk-sccz80`, `z88dk-zsdcc`, and raw `spasm` Z80 assembly in `ti84emu` on live OS `2.55MP`.

## Outcome

- Completed live in `ti84emu` on OS `2.55MP`; full tables, disassembly excerpts, and hybrid C+ASM templates saved in `.agents/tracks/c-z80-toolchain/scratch/02-compilers-bloat-and-hybrid.md`.
- **Key finding:** Bare CRT with `-pragma-define:CRT_ENABLE_STDIO=0` is only `280 B` (`sccz80`) / `285 B` (`zsdcc`). Default `printf("%d")` adds `+977–987 B` (`1,377–1,382 B` total), while inline-ASM `bcall(_PutS)` is `307–309 B`. On a realistic 8-entity struct/loop benchmark without `stdio`, `zsdcc -SO3` emitted `464 B` user code (`749 B` total raw) vs `sccz80 -O3` (`632 B` user, `912 B` total) vs hand-written `spasm` ASM (`223 B` raw).
