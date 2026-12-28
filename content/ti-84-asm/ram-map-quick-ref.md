---
title: RAM Map Quick Reference (Monochrome TI-84+)
---

# RAM Map Quick Reference

Grep-friendly summary of key monochrome TI-84+ / TI-83+ Z80 RAM addresses (`$8000`–`$FFFF`, 32 KB total). For full explanations, follow the links into the verbatim SDK guide under `/ti-84-asm/dev-guide/`.

## Address Source Legend

- **SDK guide** — address or size verified directly in `content/ti-84-asm/dev-guide/`.
- **`ti83plus.inc`** — standard TI-83+/84+ numeric equate (not printed in the SDK guide excerpt). Verify against your external `ti83plus.inc` when assembling.

## Key RAM Locations

| Symbol | Start | End | Size | Source | Purpose & Caveats |
| --- | --- | --- | --- | --- | --- |
| `curRow` / `curCol` | `$800C` / `$800D` | — | 1 B each | `ti83plus.inc` | Current homescreen text cursor row (0–7) and column (0–15). |
| `tempSwapArea` | `$82A5` | `$83E7` | 323 B | [Safe RAM](/ti-84-asm/dev-guide/safe-ram-locations) | Used during Flash ROM loading. Safe if you do **not** archive variables while using it. |
| `OP1`–`OP6` | `$8478` | `$84B9` | 6 × 11 B (66 B) | [OP1–OP6](/ti-84-asm/dev-guide/op1-through-op6-ram-registers) (sizes), `ti83plus.inc` (base) | Floating-point and variable-name registers used heavily by TI-OS routines. Expect them to be overwritten by `B_CALL`s. |
| `textShadow` | **`$8508`** | **`$8587`** | 128 B | `ti83plus.inc`, [ClrTxtShd](/tios-system/ClrTxtShd) (128 B) | Homescreen text buffer (8 rows × 16 columns, 1 byte per cell). **Note:** `$8508`, **not** `$86E8`. Updated when `appTextSave` is set. |
| `saveSScreen` | `$86EC` | `$89EB` | 768 B | [Safe RAM](/ti-84-asm/dev-guide/safe-ram-locations) | Used by TI-OS only on Automatic Power Down (APD). Safe if APD cannot occur (or is disabled). |
| `flags` (`IY`) | `$89F0` | — | — | [System Flags](/ti-84-asm/dev-guide/system-flags) (`IY`), `ti83plus.inc` (base) | Base address kept in `IY`. Access bit flags as `(IY + offset)`. Do not change `IY` before calling TI-OS routines. |
| `statVars` | `$8A3A` | `$8C4C` | 531 B | [Safe RAM](/ti-84-asm/dev-guide/safe-ram-locations) | Statistical results buffer. Do not run stats while using it; call `B_CALL DelRes` to invalidate stats. |
| `plotSScreen` | `$9340` | `$963F` | 768 B | `ti83plus.inc`, [SaveDisp](/tios-system/SaveDisp) | Graph backup buffer (96×64 monochrome bitmap, 12 bytes/row). Used by graphing routines and `GrBufCpy`. |
| `cmdShadow` | `$966E` | `$96ED` | 128 B | `ti83plus.inc` | Command-line text shadow buffer (8 rows × 16 columns). |
| `appBackUpScreen` | `$9872` | `$9B71` | 768 B | [Safe RAM](/ti-84-asm/dev-guide/safe-ram-locations) | General-purpose scratch RAM reserved for ASM programs and Flash Apps. Same size as a 96×64 display bitmap. |
| `userMem` | `$9D95` | dynamic | up to Free RAM | `ti83plus.inc` | Start of executing RAM assembly program code (after the 2-byte `BB 6D` token at `$9D93`–`$9D94`). |
| Hardware Stack (`SP`) | `$FFFF` (top) | grows down | 400 B | [Z80 RAM Structure](/ti-84-asm/dev-guide/z80-ram-structure) | Z80 stack grows from high to low memory. No overflow guard; avoid deep recursion or large stack buffers. |

::: warning Safe RAM is temporary scratch space
As documented in [Safe RAM Locations for Application Use](/ti-84-asm/dev-guide/safe-ram-locations), `saveSScreen`, `statVars`, `appBackUpScreen`, and `tempSwapArea` are **only safe until your program exits**. TI-OS or other apps can wipe them between runs. Store persistent data in an AppVar, a program write-back block (`.8xp` only), or a user variable.
:::

## High-Level RAM Partition Order (`$8000`–`$FFFF`)

From low to high address, per [Z80 RAM Structure](/ti-84-asm/dev-guide/z80-ram-structure):

1. **System RAM** (fixed size) — flags, system variables, `OP1`–`OP6`, memory pointers, safe RAM areas, backup screens, `textShadow`.
2. **User RAM** (grows up) — user variables, programs, AppVars (each has a Symbol Table entry).
3. **Temporary RAM** (grows up) — temporary variables created during equation parsing.
4. **Floating Point Stack (FPS)** (grows up) — expression evaluation stack.
5. **Free RAM** (middle gap) — unused RAM; **never** write here directly.
6. **Operator Stack** (grows down) — internal math expression stack.
7. **Symbol Table / VAT** (grows down) — variable names, types, RAM/Flash locations.
8. **Hardware Stack** (fixed 400 B at `$FFFF`, grows down) — Z80 `SP`.

## Commonly Used `IY` System Flags

Quick grep table from [System Flags](/ti-84-asm/dev-guide/system-flags):

| Flag Name | `IY` Offset | Meaning (`1` / `0`) |
| --- | --- | --- |
| `appTextSave` | `appFlags` | `1` = copy normal-font writes into `textShadow` (`$8508`) |
| `appAutoScroll` | `appFlags` | `1` = auto-scroll homescreen past the last row |
| `textInverse` | `textFlags` | `1` = draw text in reverse video (both 5×7 and small font) |
| `textWrite` | `sGrFlags` | `1` = small font writes to `plotSScreen`; `0` = writes to display |
| `plotLoc` | `plotFlags` | `0` = graph routines write to display + `plotSScreen`; `1` = display only |
| `bufferOnly` | `plotFlag3` | `1` = graph routines write to `plotSScreen` only |
| `onInterrupt` | `onFlags` | `1` = `ON` key interrupt occurred (poll and reset yourself) |
| `indicRun` | `indicFlags` | `1` = enable busy/run indicator in top-right corner |
| `asm_Flag1_0`–`asm_Flag3_7` | `asm_Flag1`–`asm_Flag3` | 24 scratch bit flags for ASM programs (not kept after exit) |

## Related Pages

- [Agent Reference Index](/AGENT-INDEX)
- [RAM vs. Flash Programs](/ti-84-asm/ram-vs-flash)
- [Safe RAM Locations for Application Use](/ti-84-asm/dev-guide/safe-ram-locations)
- [Z80 RAM Structure](/ti-84-asm/dev-guide/z80-ram-structure)
- [System Flags](/ti-84-asm/dev-guide/system-flags)
- [OP1 through OP6 RAM Registers](/ti-84-asm/dev-guide/op1-through-op6-ram-registers)
