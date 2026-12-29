# Milestone 1 Spec: Interactive Counter `.8xp` (End-to-End Agent Z80 Verification)

Status: verified (2026-12-29 — Ticket 33, live TI-84+ OS 2.55MP via Silent Link)
Track: agent-z80-toolchain
Depends on: Ticket 30 (`tools/z80-toolchain/`), Ticket 31 (`tools/ti84emu/`), Ticket 33 (`verify-milestone-1.sh`), user-supplied TI-84+ OS v2.55MP `.rom`

## Executive Summary + Action Steps

- **Goal**: Prove an AI agent can autonomously write, assemble, load, drive with hardware keys, inspect, and verify a real monochrome TI-84+ Z80 assembly RAM program (`.8xp`) end to end on Linux using `spasm` and `ti84emu`.
- **Program**: `COUNTER` (`counter.asm` -> `counter.8xp`) — a tiny interactive 16×8 homescreen counter that prints a greeting and a single-digit count (`0`–`9`), responds to key presses, updates a RAM byte, and exits cleanly with `ret`.
- **Action Steps**:
  1. Write `counter.asm` using `tools/z80-toolchain/inc/ti83plus.inc` (updated from earlier numeric-equates draft per Ticket 33) with `.org userMem - 2` (`$9D93`) and `.db t2ByteTok, tasmCmp` (`$BB, $6D`) header prefix so code starts at `$9D95`.
  2. Assemble with `spasm -I tools/z80-toolchain/inc -T counter.asm counter.8xp` and verify header (`**TI83F*`), `BB 6D` prefix, checksum, and listing address (`$9D95` for first instruction).
  3. Boot TI-84+ OS v2.55MP ROM in `ti84emu`, load `counter.8xp`, and launch `Asm(prgmCOUNTER)`.
  4. Verify initial screen (`textShadow` `$8508`–`$8587` and 96×64 LCD image), drive key presses (`UP`, `DOWN`, `CLEAR`), inspect the counter RAM byte via `--mem`, and confirm clean exit to the homescreen.

## Functional Specification

### Inputs (Hardware Keys via `B_CALL _GetKey` or `B_CALL _GetCSC`)

| Key | Expected Action |
| --- | --- |
| **`UP`** (or `+`) | Increment `counter` by `1` (wrap `9 -> 0` or clamp at `9`; document chosen behaviour in code comments). |
| **`DOWN`** (or `-`) | Decrement `counter` by `1` (wrap `0 -> 9` or clamp at `0`; match the rule above). |
| **`CLEAR`** or **`ENTER`** | Exit the loop and return cleanly to TI-OS via `ret` (with `SP` balanced and `appTextSave` intact). |
| Any other key | Ignore and keep waiting for the next key press. |

### Expected 16×8 Homescreen Output (`textShadow` `$8508`–`$8587`)

- Ensure `SET appTextSave, (IY+appFlags)` is active so OS text writes mirror to `textShadow` (`$8508`–`$8587`).
- Clear the screen with `B_CALL _ClrLCDFull` (and clear `textShadow` with `B_CALL _ClrTxtShd` or `B_CALL _ClrScrnFull`).
- **Row 0, Col 0** (`curRow = 0, curCol = 0`): `HI TI-84+` (exact uppercase ASCII string).
- **Row 1, Col 0** (`curRow = 1, curCol = 0`): `COUNT: N` where `N` is the ASCII digit `'0'`–`'9'` matching the RAM byte `counter` (`+ '0'`).
- **Row 2, Col 0** (`curRow = 2, curCol = 0`): `UP/DN CLEAR` (short hint fitting within 16 columns).

### RAM & Register Requirements

- **Runtime origin:** `$9D95` (`userMem`), with `$BB, $6D` at `$9D93`–`$9D94`.
- **Counter variable:** 1 byte stored either inside `appBackUpScreen` (`$9872`) for scratch state or at a labelled byte inside the program body (recommended: `$9872` to keep code and data clearly separated, with its address verified in the `-T` listing or equates).
- **Stack discipline:** `SP` on exit (`ret`) must equal `SP` on entry.
- **No `IY` corruption:** Keep `IY` untouched so TI-OS system flags remain valid.

## Exact Verification Checks (`spasm` + `ti84emu`)

> **Note:** Exact `ti84emu` flag names match Ticket 31's design (`tools/ti84emu/`). Adjust only if Ticket 31 finalises slightly different flag syntax.

1. **Assemble & check listing (`spasm`):**
   - Run `spasm -T counter.asm counter.8xp`.
   - Confirm exit code `0`, valid `**TI83F*` header and checksum, `BB 6D` token prefix, and first opcode at `$9D95`.
2. **Initial launch checkpoint (`ti84emu`):**
   - Load OS v2.55MP `.rom` and `counter.8xp`, run `Asm(prgmCOUNTER)` until the first `_GetKey` wait.
   - `--screen-text` (reading **`$8508`–`$8587`**) contains:
     - Row 0: `HI TI-84+`
     - Row 1: `COUNT: 0`
     - Row 2: `UP/DN CLEAR`
   - `--screen-pbm <path>` (or `--screen-png <path>`) captures a valid non-blank 96×64 monochrome image.
   - `--mem <counter_addr>:1` equals `0x00`.
3. **Key-press interaction checkpoint:**
   - Send `--key UP`, `--key UP` -> `--screen-text` Row 1 reads `COUNT: 2`, and `--mem <counter_addr>:1` equals `0x02`.
   - Send `--key DOWN` -> `--screen-text` Row 1 reads `COUNT: 1`, and `--mem <counter_addr>:1` equals `0x01`.
4. **Clean exit checkpoint:**
   - Send `--key CLEAR` (or `--key ENTER`) and run briefly so TI-OS processes `ret`.
   - `--regs` confirms execution returned to TI-OS (no crash, reset, or runaway `PC`), and `--screen-text` shows the homescreen without an `ERR:` message.

## Pass Criteria

- [x] `counter.asm` assembles cleanly using `tools/z80-toolchain/inc/ti83plus.inc` (CEO-approved with original TI copyright intact).
- [x] `spasm -I tools/z80-toolchain/inc -T counter.asm counter.8xp` exits `0` with first instruction at `$9D95`, `BB 6D` prefix, and valid checksum.
- [x] Initial `ti84emu --screen-text` (`$8508`–`$8587`) displays `HI TI-84+`, `COUNT: 0`, and `UP/DN CLEAR`.
- [x] 96×64 monochrome LCD capture is non-blank and matches the text layout.
- [x] `UP`, `UP` updates both screen (`COUNT: 2`) and RAM byte (`0x02`); `DOWN` updates both (`COUNT: 1`, `0x01`).
- [x] `CLEAR` exits cleanly via `ret` back to TI-OS with no `ERR:` message and balanced `SP`.
- [x] No proprietary TI ROM or generated `.8xp` build artifacts are committed to Git.
