# 33 - Milestone 1: End-to-end Z80 assembly COUNTER.8xp on live TI-84+ OS 2.55MP

Status: resolved
Type: feature
Review: auto
Blocked by: none
Track: agent-z80-toolchain

## Executive Summary + Action Steps

- **Goal**: Achieve the **First Major Milestone** — an AI agent autonomously writes, assembles (`spasm`), transfers over virtual Silent Link to live TI-84+ OS `2.55MP` (`ti84emu`), launches via hardware keys (`Asm(prgmCOUNTER)`), drives with `UP`/`DOWN`/`CLEAR` buttons, inspects 16×8 `textShadow` (`$8508`), 96×64 monochrome LCD image, RAM (`$9872`), and Z80 registers, and verifies clean `ret` exit end to end.
- **Action Steps**:
  1. Upgrade `--load-mode link` in `tools/ti84emu/src/ti8xp.c` to implement the real TI-83+/84+ **Silent-Link** variable transfer protocol (`0x23` machine ID: `RTS 0xC9` -> `ACK 0x56`/`CTS 0x09` -> `ACK 0x56` + `DATA 0x15` -> `ACK 0x56` -> `EOT 0x92` -> `ACK 0x56`) using TilEm2's `tilem_linkport_graylink_send_byte` / `tilem_linkport_graylink_get_byte` so any `.8xp` sent while TI-OS is idle on the homescreen is natively installed into the TI-OS VAT. Keep `--load-mode ram` and all 8 existing tests passing.
  2. Write `tools/z80-toolchain/examples/counter.asm` matching `.agents/tracks/agent-z80-toolchain/milestone-1-spec.md` (using `tools/z80-toolchain/inc/ti83plus.inc`, `.org userMem - 2`, `.db $BB, $6D`, counter byte at `appBackUpScreen` `$9872`, `set appTextSave, (iy+appFlags)`, `_ClrLCDFull` + `_ClrTxtShd`, `HI TI-84+` / `COUNT: N` / `UP/DN CLEAR`, `UP`/`DOWN` increment/decrement with wrap `0..9`, `CLEAR`/`ENTER` clean `ret` with balanced `SP` and untouched `IY`).
  3. Write `tools/z80-toolchain/verify-milestone-1.sh` (`shellcheck`-clean) that:
     - Assembles `counter.asm` with `spasm -I tools/z80-toolchain/inc -T` and validates `.8xp` header, `BB 6D` prefix, checksum, and `$9D95` entry point.
     - Boots `$TI84_ROM` (default `$HOME/.local/share/ti84emu/ti84plus.rom`), sends `counter.8xp` via `--load-mode link`, launches `Asm(prgmCOUNTER)` via hardware keys, and asserts all 4 checkpoints from `milestone-1-spec.md` (initial `COUNT: 0` + `$9872 == 0x00` + non-blank 96×64 PNG; `UP`, `UP` -> `COUNT: 2` + `$9872 == 0x02`; `DOWN` -> `COUNT: 1` + `$9872 == 0x01`; `CLEAR` -> clean return to TI-OS homescreen with no `ERR:`).
  4. Rebuild & install `$HOME/.local/bin/ti84emu`, verify `make -C tools/ti84emu test` (0 compiler warnings, all 8 tests pass), verify `tools/z80-toolchain/smoke-test.sh` and `tools/z80-toolchain/verify-milestone-1.sh` both pass cleanly on live TI-OS `2.55MP`, and update `milestone-1-spec.md` status from `draft` to `verified`.

## Acceptance Criteria

- [x] `tools/ti84emu` builds with 0 warnings, passes all 8 existing synthetic-ROM/malformed-input tests, and `--load-mode link` successfully installs `.8xp` programs into live TI-84+ OS `2.55MP` VAT via Silent Link.
- [x] `tools/z80-toolchain/examples/counter.asm` assembles cleanly with `spasm -I tools/z80-toolchain/inc -T` with first instruction at `$9D95` and `BB 6D` prefix.
- [x] `tools/z80-toolchain/verify-milestone-1.sh` passes `shellcheck` (0 warnings/errors) and exits `0` against `$HOME/.local/share/ti84emu/ti84plus.rom`, verifying all 4 Milestone 1 checkpoints (`COUNT: 0` / `$9872=0x00` + 96×64 PNG; `UP, UP` -> `COUNT: 2` / `$9872=0x02`; `DOWN` -> `COUNT: 1` / `$9872=0x01`; `CLEAR` -> clean `ret` to TI-OS with no `ERR:`).
- [x] No `.rom`, `.8xp`, `.lst`, `.pbm`, or `.png` artifacts are committed to Git.

## Steps to verify

1. Run `env -u BASH_ENV make -C tools/ti84emu clean && env -u BASH_ENV make -C tools/ti84emu && env -u BASH_ENV make -C tools/ti84emu install && env -u BASH_ENV make -C tools/ti84emu test`.
2. Run `shellcheck tools/z80-toolchain/verify-milestone-1.sh`.
3. Run `export PATH="$HOME/.local/node22/bin:$HOME/.local/bin:$PATH" && bash "$PWD/tools/z80-toolchain/verify-milestone-1.sh"` and confirm all 4 live TI-OS `2.55MP` checkpoints pass.

## Changes made 2026-12-29

- **Model:** unknown
- **Why:** Achieve Milestone 1 by transferring `COUNTER.8xp` over real TI-83+/84+ Silent Link into live TI-84+ OS `2.55MP`, launching via hardware keys (`Asm(prgmCOUNTER)`), verifying screen/RAM/key interaction, and exiting cleanly back to TI-OS.
- **Special things to note:**
  - TI-84+ OS `2.55MP` sends `CTS` (`0x09`) with an echoed length (`0x000D`) in bytes 2–3 and **no trailing payload or checksum**, and exits its Silent-Link receive loop immediately upon receiving `EOT` (`0x92`) without sending a trailing `ACK` (`0x56`). Both quirks are handled cleanly in `link_recv_packet` and `link_send_8xp`.
  - Cold-booting TI-84+ OS `2.55MP` requires `--run-ms 1000 --key ON --run-ms 2500 --key CLEAR --run-ms 1000` so `IY=89F0` and TI-OS homescreen are fully initialized before Silent-Link transfer.
  - `counter.asm` uses `tools/z80-toolchain/inc/ti83plus.inc` (`tasmCmp` lowercase `a` as defined in the include file) per Ticket 33; `milestone-1-spec.md` was updated to reflect this and marked `Status: verified`.
- **Change outline:**
  - `tools/ti84emu/src/ti8xp.c`: Added `Ti83fEntry`, `link_send_byte`, `link_recv_byte`, `link_send_bytes`, `link_send_packet`, `link_recv_packet`, `link_expect_ack`, and `link_send_8xp` for TI-83+/84+ Silent-Link `.8xp` transfer (`--load-mode link`). Kept `--load-mode ram` and `.8xk` path intact.
  - `tools/z80-toolchain/examples/counter.asm`: Interactive 16×8 homescreen counter (`$9D93` `BB 6D`, `$9D95` entry, `appBackUpScreen` `$9872` counter, `UP`/`DOWN` wrap `0..9`, `CLEAR`/`ENTER` clean `ret`).
  - `tools/z80-toolchain/verify-milestone-1.sh`: End-to-end verification script (`spasm` assembly + header/checksum/listing checks + all 4 live TI-OS `2.55MP` checkpoints via JSON output and non-blank 96×64 PNG check).
  - `.agents/tracks/agent-z80-toolchain/milestone-1-spec.md`: Updated status from `draft` to `verified` with date and `ti83plus.inc` note.

## Verification brake

- **2026-12-29 — PASS** (Fresh `/verify-simon` Subagent ID: `c_5e31753283199e27`, Model: `unknown`, audited `46a120e..00431b3`):
  - `make -C tools/ti84emu clean && make && test`: 0 warnings/errors, `ALL 8 TESTS PASSED!`.
  - `shellcheck tools/z80-toolchain/verify-milestone-1.sh`: 0 warnings/errors.
  - `smoke-test.sh`: `HELLO.8xp` (`109` bytes, `BB6D`, checksum `0x0EA4`) `PASSED`.
  - `verify-milestone-1.sh`: `COUNTER.8xp` (`212` bytes, `type=0x06`, `payload=136B`, `csum=0x321A`, `entry=$9D95`); all 4 live TI-84+ OS `2.55MP` checkpoints `PASS` (`[1/4]` `COUNT: 0`, `$9872=0x00`, `PNG=96x64` non-blank; `[2/4]` `UP x2` -> `COUNT: 2`, `$9872=0x02`; `[3/4]` `DOWN x1` -> `COUNT: 1`, `$9872=0x01`; `[4/4]` `CLEAR` -> `PC=03A4 SP=FFE5 IY=89F0`, no `ERR:`).
  - Zero debug prints in `ti8xp.c`; bounds/timeout checks verified; clean `git status`.
  - Non-blocking doc polish noted (`milestone-1-spec.md` Pass Criteria checkboxes) — updated during closeout.

## Code improvement opportunities

- `tools/ti84emu/src/ti8xp.c`: Remove the now-unused `queue_graylink_bytes` helper for `.8xp` once `.8xk` flash app Silent-Link transfer is implemented.
- `tools/z80-toolchain/verify-milestone-1.sh`: Optionally add a wrap-around test (`9 -> 0`, `0 -> 9`) and `ENTER` exit check in a future Milestone 2 / regression script.

## Completion checklist (do not skip)

- [x] All Acceptance Criteria verified and checked off individually
- [x] Fresh `/verify-simon` subagent returned `PASS`
- [x] Ticket status updated and committed
