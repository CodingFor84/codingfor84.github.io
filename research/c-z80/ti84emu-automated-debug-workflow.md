# `ti84emu` Automated Test & Debug Workflow

## Executive Summary & Action Steps

- **Purpose:** Reliable headless CLI recipes for booting TI-84+ OS `2.55MP` in `ti84emu 0.2.0`, running `.8xp` RAM programs and injected `.8xk` Flash Apps, and extracting RAM debug logs as structured JSON.
- **Action steps:**
  1. Create one reusable cold-boot snapshot (`home.sav`) with `ON` + `CLEAR` before running batch tests.
  2. Launch `.8xp` programs with sequential `2ND,0` (never chord `2ND+0`) and 6 `DOWN` presses to select `Asm(`.
  3. Launch `.8xk` Flash Apps using `MATRIX` (not `APPS` — `ti84emu` maps the `APPS` key to `MATRIX` `0x27`).
  4. Always specify `--mem` lengths in **hex** (`0x20` for 32 bytes, never `32` which dumps `0x32` = 50 bytes).

---

## 1. Cold-Boot Snapshot Creation (`home.sav`)

A fresh ROM boot requires waking the calculator with `ON` and clearing to the homescreen (`PC=03A4`, `SP=FFE5`, `IY=89F0`, `HALT=1`):

```bash
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" --quiet \
  --run-ms 500 --key ON --wait-idle 3000 \
  --key CLEAR --wait-idle 2000 \
  --key CLEAR --wait-idle 2000 \
  --screen-ocr \
  --save-state "$HOME/work/z88dk-smoke/home.sav"
```

---

## 2. Running `.8xp` Programs via `CATALOG` → `Asm(`

```bash
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" \
  --sav "$HOME/work/z88dk-smoke/home.sav" --quiet --auto-wait \
  --load-mode link --load MYPROG.8xp \
  --keys 2ND,0,DOWN,DOWN,DOWN,DOWN,DOWN,DOWN,ENTER,PRGM,ENTER,ENTER \
  --wait-idle 3000 --screen-ocr --screen-text --regs
```

Key gotchas:
- **`2ND` is sequential (`2ND,0`), not a chord (`2ND+0`).**
- **`Asm(` is 6 `DOWN` presses** from the top of `CATALOG` on OS `2.55MP`.
- **No underscores in `.8xp` var names:** `spasm -E` names containing `_` cause `ERR:SYNTAX` in `Asm(prgm...)`. Use uppercase letters only (≤8 chars) to avoid `z88dk-appmake` digit warnings.
- **Expected clean exit registers:** `PC=03A4`, `SP=FFE5`, `IY=89F0`, `IM=1`, `HALT=1`, `Pages: [0000]=00 [4000]=06 [8000]=41 [C000]=40` (note: `z88dk` leaves `I=8B`, harmless in `IM 1`).
- **`--screen-ocr` quirk:** Cursor/exit glyphs after `z88dk` output can decode as `?` or `????`; use `--screen-png <path>` when pixel-accurate verification is needed.

---

## 3. Running `.8xk` Flash Apps

`ti84emu` v0.2.0 maps the calculator's `APPS` key to **`MATRIX`** (`0x27`). After injecting `.8xk` pages into a scratch copy of `ti84plus.rom` (see [VM `z88dk` Setup & `.8xk` Workaround](./vm-z88dk-setup-and-workflow.md)):
1. Boot the scratch ROM with `ON` + `CLEAR`.
2. Press `MATRIX` to open the `APPLICATIONS` menu (`1:Finance…`, `2:MYAPP`).
3. Select the app (`2` or `DOWN,ENTER`), inspect `--screen-ocr` / `--screen-png`, then send `--key ENTER` to verify clean exit (`IM=1`, `IY=89F0`, `SP=FFE5`, `PC=03A4`).

---

## 4. RAM Debug Log Extraction (`--search` + `--mem` + `--json`)

Because `saveSScreen` (`$86EC`) is overwritten by TI-OS `2.55MP` (`...........Done.`) when a `.8xp` exits, write debug logs into `appBackUpScreen` (`$9872`) with a `"DBGLOG:\n"` header and extract via JSON:

```bash
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" \
  --sav "$HOME/work/z88dk-smoke/home.sav" --quiet --auto-wait \
  --load-mode link --load dbglog.8xp \
  --keys "2ND,0,DOWN,DOWN,DOWN,DOWN,DOWN,DOWN,ENTER,PRGM,ENTER,ENTER" \
  --search "DBGLOG:" --mem 0x9872:0x40 --json > debug_run.json

python3 -c '
import json, pathlib
data = json.loads(pathlib.Path("debug_run.json").read_text())
for r in data["results"]:
    if r["type"] == "mem" and r["addr"] == "9872":
        text = bytes.fromhex(r["hex"]).split(b"\x00", 1)[0].decode("ascii", "replace")
        pathlib.Path("debug_run.log").write_text(text)
        print(text)
'
```

### Verified Extraction Gotchas
- **`--mem <addr>:<len>` parses `<len>` as hexadecimal:** `0x9872:32` dumps `0x32` (**50 bytes**), whereas `0x9872:0x20` dumps **32 bytes**.
- **Filter `--search` matches by logical address `9872`:** `--search "DBGLOG:"` returns 4 matches (the live log buffer at `$9872`, the string literal inside `userMem` at `$A0CC`, plus stored/temp copies at `$A407` and `$FC07`).
- **Flag reference:** `--regs`, `--mem <addr>:<hex_len>`, `--search "<str>"`, `--search-hex <bytes>`, `--screen-ocr`, `--screen-text`, `--screen-png <path>`, `--json`.
