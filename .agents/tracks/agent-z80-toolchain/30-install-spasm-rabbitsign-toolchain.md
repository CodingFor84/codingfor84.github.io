# 30 - Install and smoke-test Linux Z80 assembly toolchain (spasm-ng + rabbitsign)

Status: resolved
Type: task
Review: auto
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Install `spasm-ng` (Z80 assembler with native `.8xp`/`.8xk` output) into `$HOME/.local/bin/spasm`, verify `rabbitsign` (TI Flash app signer), and add a reproducible smoke-test script and minimal Hello World `.8xp` example under `tools/z80-toolchain/`.
- **Action Steps**:
  1. Clone and build `spasm-ng` (`https://github.com/alberthdev/spasm-ng`, `make NO_APPSIGN=1`) in a scratch directory under `$HOME/work/` (not `/tmp`), install the resulting `spasm` binary to `$HOME/.local/bin/spasm`, and verify `spasm` and `rabbitsign` both run cleanly.
  2. Create `tools/z80-toolchain/examples/hello.asm` using minimal numeric equates (do **not** commit TI-copyrighted `ti83plus.inc`) that outputs a short text string to the monochrome TI-84+ homescreen and exits cleanly.
  3. Create `tools/z80-toolchain/smoke-test.sh` (validated with `shellcheck`) that assembles `hello.asm` into a `.8xp` file and verifies the TI-83+/84+ `**TI83F*` header, `BB 6D` assembly token, and valid checksum.
  4. Write `tools/z80-toolchain/README.md` documenting fresh-VM install steps, external `ti83plus.inc` fetch guidance (referencing Ticket 29 licensing notes), and usage commands.

## Acceptance Criteria

- [x] `$HOME/.local/bin/spasm` exists, is executable, and assembles Z80 `.asm` into `.8xp` on this Linux VM.
- [x] `rabbitsign` is installed and verified (`rabbitsign --version` succeeds).
- [x] `tools/z80-toolchain/examples/hello.asm` assembles cleanly with `spasm` without requiring any vendored TI-copyrighted include file.
- [x] `tools/z80-toolchain/smoke-test.sh` passes `shellcheck` and exits `0`, validating the generated `.8xp` magic bytes (`**TI83F*`), `BB 6D` asm prefix, and 16-bit checksum.
- [x] `tools/z80-toolchain/README.md` documents installation, `ti83plus.inc` licensing/fetch instructions, and smoke-test usage clearly.
- [x] No build artifacts (`.8xp` outputs) or TI-copyrighted files are committed to the repo (add `.gitignore` rules if needed).

## Steps to verify

1. Run `export PATH="$HOME/.local/node22/bin:$HOME/.local/bin:$PATH" && bash tools/z80-toolchain/smoke-test.sh` and confirm exit code `0` with header/checksum verification output.
2. Run `shellcheck tools/z80-toolchain/smoke-test.sh` and confirm `0` warnings/errors.
3. Run `rabbitsign --version` and confirm clean output.

## Changes made [2026-12-29]

- **Model**: `unknown`
- **Why**: Install a working Linux Z80 assembler (`spasm-ng`), verify `rabbitsign`, and add a reproducible `.8xp` build and validation smoke test without committing TI-copyrighted include files or build artifacts.
- **Special things to note**:
  - `spasm-ng` was cloned to `$HOME/work/build-spasm-ng`, built with `make NO_APPSIGN=1 -j"$(nproc)"` (avoiding OpenSSL/GMP deps), and installed to `$HOME/.local/bin/spasm` (`Version v0.5-beta.3`, stripped 241 KB binary).
  - `make version` failed with `/bin/bash: ./version.sh: No such file or directory` (harmless; `version.h` is already committed in `spasm-ng`).
  - `smoke-test.sh` parses the TI-83+/84+ 2-byte program body size word (`0x0021`) preceding the `BB 6D` asm token header, verifying `**TI83F*`, `1a0a00`, data length, variable type (`0x06`), `BB 6D`, and 16-bit LE checksum (`0x0EA4`).
  - No `ti83plus.inc` or `.8xp` artifacts are committed; `.gitignore` ignores generated outputs under `tools/z80-toolchain/`.
- **Change outline**:
  - `tools/z80-toolchain/examples/hello.asm` — minimal TI-84+ homescreen Hello World using numeric equates only (`_ClrLCDFull`, `_HomeUp`, `_PutS`, `_NewLine`, `userMem = $9D95`, `.org userMem - 2`, `.db $BB, $6D`).
  - `tools/z80-toolchain/smoke-test.sh` — executable Bash script (`shellcheck`-clean) that runs `rabbitsign --version`, assembles `hello.asm` via `spasm -N -T`, and validates the `.8xp` binary layout and checksum.
  - `tools/z80-toolchain/README.md` — fresh-VM install steps, external `ti83plus.inc` licensing/fetch guidance (referencing Ticket 29), and usage commands for `spasm` and `rabbitsign`.
  - `.gitignore` — ignore `tools/z80-toolchain/**/*.{8xp,8xv,8xk,lst}` and `tools/z80-toolchain/inc/ti83plus.inc`.

## Verification brake

- **2026-12-29 — Fresh `/verify-simon` Subagent ID `c_990437019c507dc8` (`Model: unknown`) — Verdict: `PASS`**
  - Audited `1d2c4cbc574993183ff783e98c835633ad399fdf..409cd93d20b35dac98a08c7c04cf0f7e808f1710`.
  - Verified `$HOME/.local/bin/spasm -H` (`v0.5-beta.3`), `rabbitsign --version` (`RabbitSign 2.1`), `shellcheck` (`0` warnings/errors), `smoke-test.sh` (`exit 0`, `109` bytes, `BB6D`, checksum `0x0EA4`), byte-for-byte assembled Z80 payload, and zero tracked `.8xp`/TI-copyrighted files.

## Code improvement opportunities

- Once Ticket 31 (`ti84emu` CLI) lands, consider adding an optional emulator execution step to `smoke-test.sh` that loads the assembled `hello.8xp` and verifies `"Hello, TI-84+!"` renders on the homescreen.
- Consider adding a `spasm -T` listing assertion in `smoke-test.sh` checking that `message:` resolves to `$9DA5` (catching `.org userMem` vs `.org userMem - 2` regressions automatically).
- Optionally assert `dup_var_data_len == var_data_len` and `entry_hdr_len in (0x000B, 0x000D)` in `smoke-test.sh` (non-blocking note from `/verify-simon`).

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
