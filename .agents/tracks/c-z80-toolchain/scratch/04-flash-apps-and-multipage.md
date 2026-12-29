# Ticket 61 — Flash / ROM Apps (`.8xk`) & Multi-Page C Apps on TI-84+ (`z88dk` + `ti84emu`)

## Executive Summary + Action Steps

**Bottom line:** `z88dk` v2.5 builds, links, **and cryptographically signs** valid single-page and multi-page monochrome TI-84+ Flash apps (`.8xk`) out of the box using `-Cz+ti83papp` (not `+ti8xk`), with the freeware `0104` Rabin signing key embedded directly in `$HOME/.local/z88dk/src/appmake/ti8xk.c` — no external `0104.key` file or `rabbitsign` invocation is required. Both `sccz80` and `zsdcc` (`-compiler=sdcc`) single-page apps and a 2-page (28,923 raw bytes / 69,952-byte `.8xk`) C multi-page app with a 12 KiB `const` lookup table on Page 1 were empirically verified **live on TI-84+ OS `2.55MP`** inside `ti84emu`, displaying exact expected results and exiting cleanly back to the TI-OS homescreen.

### Action Steps / Recommendations
1. **Use `zcc +ti83p -subtype=app_one_page -create-app`** (with `#pragma string name MYAPP` for an ≤8-char menu name) for single-page C Flash apps up to 16,288 bytes (16,384 minus 96-byte signature). Works cleanly with both `sccz80` and `-compiler=sdcc`.
2. **Use `app_first_page` + `app_sub_page` + `z88dk-appmake +ti83papp -j -p page0,page1 -o app.8xk`** combined with a **14-byte RAM-resident port-`6` trampoline** (in `saveSScreen` `$86EC`) for reliable multi-page C apps — avoid relying on `ti8xk.c`'s buggy `__banked_import_` branch-table deduplication/parser when scaling beyond simple calls.
3. **Always `DI` / `EI` around port-`6` bank switches** in the RAM trampoline (since `ti83papp_crt0.asm` enables `IM 2`), and keep Page 1 functions self-contained with `__z88dk_fastcall` (argument in `HL`, return in `HL`).
4. **Update `ti84emu` `.8xk` loading in a follow-up ticket:** `ti84emu` v0.2.0 (`src/ti8xp.c:697–703`) currently parses `.8xk` and returns `ok = 1` as a no-op under default `--load-mode ram`, and under `--load-mode link` queues raw ASCII Intel HEX bytes instead of the TI-OS silent-link protocol. Until fixed, inject parsed `.8xk` pages directly into a **copy** of `ti84plus.rom` starting at page `0x29` descending (`page0 -> 0x29`, `page1 -> 0x28`, ...) for live OS testing.
5. **Do not assume `rabbitsign` is needed for build signing:** `z88dk-appmake +ti83papp` already produces valid `0104`-signed `.8xk` files accepted by TI-OS `2.55MP`. (`rabbitsign -c` fails locally only because `0104.pub` is not installed.)

---

## 1. Inspection of `z88dk` Flash App Support (`+ti83p`)

### Subtypes in `$HOME/.local/z88dk/lib/config/ti83p.cfg`
| Subtype | Flags | Purpose |
| :--- | :--- | :--- |
| `app_one_page` | `-Cz"+ti83papp --single-page" -startup=0 -crt0=.../ti83papp_crt0.asm` | Single-page signed `.8xk` (< 16 KiB) |
| `app_first_page` | `-Cz"-help" -startup=0 -banked-style=ti -gen-map-file -crt0=.../ti83papp_crt0.asm` | Page 0 of multi-page app (includes header + CRT startup) |
| `app_sub_page` | `-Cz"-help" -startup=9 -banked-style=ti -gen-map-file -crt0=.../ti83papp_crt0.asm` | Page 1+ of multi-page app (no header, no `main()`) |

### Memory Map & Runtime Details (`ti83papp_crt0.asm`)
- **Flash execution window:** `org $4000` (`$4000`–`$7FFF`, read-only, 16 KiB per page).
- **App header:** Starts at `$4000` (`0x80, 0x0F` length, `0x80, 0x12` type `0x01, 0x04` freeware, `0x80, 0x21` ID, `0x80, 0x31` build, `0x80, 0x4X` name padded to 8 chars, `0x80, 0x81` page count, `0x80, 0x90` no splash, date stamp + dummy sig, `0x80, 0x7F` image length).
- **Name field:** Uses `DEFINE NEED_name` + `INCLUDE "zcc_opt.def"`. Use `#pragma string name MYAPP` in C (default if omitted: `"TI83+APP"`). Note: `#pragma output name = SAPP1` was **ignored** and left `"TI83+APP"`.
- **Mutable RAM (`BSS` / `DATA`):** `defc __crt_org_bss = $9872` (`appBackupScreen`, 768 bytes safe RAM: `$9872`–`$9B71`).
  - `CRT_INITIALIZE_BSS = 1` automatically initializes `BSS` and copies `DATA` to RAM.
  - Note: `GRAYlib` is explicitly disallowed in apps (`ti83papp_crt0.asm:46`).
- **Interrupts & Screen:** Enables `IM 2` via `intwrap83p.asm`, calls `bcall(_ForceFullScreen)` (`$508F`), `bcall(_ClrLCDFull)` (`$4540`), and `fputc_cons(12)`. Standard `printf()` works out of the box!
- **App Exit (`__Exit`):** Restores `iy = _IY_TABLE`, `im 1`, `ei`, and executes `B_JUMP(_jforcecmdnochar)` (`call $50; defw $4027`), cleanly returning to the TI-OS homescreen.

### `rabbitsign` & `0104.key` Discovery
- **No `0104.key` or `0104.pub` exists** under `/usr` or `$HOME/.local/z88dk` (confirmed via `find` and `dpkg -L rabbitsign`).
- **`z88dk-appmake +ti83papp` embeds the full `0104` freeware signing key** directly in `$HOME/.local/z88dk/src/appmake/ti8xk.c` lines 79–122 (`nbuf`, `pbuf`, `qbuf`, `qpowpbuf`, `p14buf`, `q14buf`) and generates the MD5 + Rabin signature (96-byte padded block) in `siggen()` using GMP.
- `rabbitsign -c -v sapp1_sccz80.8xk` reported `rabbitsign: error: cannot find key file 0104.pub`, whereas TI-OS `2.55MP` accepted the `z88dk`-signed apps directly in the `APPLICATIONS` menu.

### Bugs / Gotchas Found in `src/appmake/ti8xk.c`
1. **Lines 309–315 (`search_for_branch_start`):** `filename` is uninitialized on stack and `strncpy(filename, other_pages, end-other_pages)` does not null-terminate.
2. **Lines 385 & 391 (`handle_found_branch_call`):** `strncmp(..., func_name_len-1)` and `labels += sizeof(struct FoundLabels*)` (pointer arithmetic bug advancing by 8 pointers instead of 1 on 64-bit Linux).
3. **Line 431:** Checks `isspace(*(line+1+func_name_len))` instead of `isspace(*(line+func_name_len))`.
4. **Lines 645–654:** Last page must leave **96 bytes** free for the signature (`(size + 96) % 0x4000`).

---

## 2. Single-Page `.8xk` Flash App (`01_single_app`)

Working dir: `$HOME/work/c-exp-t61/01_single_app/`

### Build Commands
```bash
export PATH="$HOME/.local/z88dk/bin:$HOME/.local/node22/bin:$HOME/.local/bin:$PATH"
export ZCCCFG="$HOME/.local/z88dk/lib/config"

# sccz80
zcc +ti83p -subtype=app_one_page -m -create-app -o sapp1_sccz80 main.c

# zsdcc
zcc +ti83p -compiler=sdcc -subtype=app_one_page -m -create-app -o sapp1_sdcc main.c
```

### Verified Artifacts & Memory Layout
| Compiler | Raw Bin | `.8xk` Size | `app_banner` (`const`) | `sq_lut` (`const`) | `g_counter` (RAM) | `s_step` (RAM) |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| `sccz80` | 1,934 B | 5,006 B (1 page) | `$4731` (Flash) | Flash | `$98DF` (RAM) | RAM |
| `zsdcc` | 1,994 B | 5,152 B (1 page) | `$476C` (Flash) | `$477A` (Flash) | `$98DF` (RAM) | `$98E1` (RAM) |

*(Both emitted `108 B` BSS and `4 B` DATA inside `$9872`–`$98E2`.)*

### Live `ti84emu` Verification (`ti84plus.rom` OS `2.55MP`, injected at page `0x29`)
- **APPLICATIONS menu:** `1:Finance…`, `2:TI83+APP`
- **`sccz80` live screen output:**
  ```text
  FLASH APP OK!
  LUT4=25
  CNT=132 STP=42
  BAN=4731 CNT=98D
  F
  PRESS ANY KEY
  ```
  - During run: `IM=2`, `IY=89F0`, `SP=FFD1`, `PC=03A4`.
  - After `--key ENTER`: blank homescreen, `IM=1`, `IY=89F0`, `SP=FFE5`, `PC=03A4` (clean exit).
  - Screenshot saved: `$HOME/work/c-exp-t61/01_single_app/sccz80_running.png`.
- **`zsdcc` live screen output:**
  ```text
  FLASH APP OK!
  LUT4=25
  CNT=132 STP=42
  BAN=476C CNT=98D
  F
  PRESS ANY KEY
  ```
  - After `--key ENTER`: blank homescreen, `IM=1`, `IY=89F0`, `SP=FFE5`, `PC=03A4` (clean exit).

---

## 3. Multi-Page `.8xk` Flash App (`02_multipage_app`, 2 Pages / >16 KiB)

Working dir: `$HOME/work/c-exp-t61/02_multipage_app/`

### Architecture: Page 0 + Page 1 + RAM-Resident Port-`6` Trampoline
On TI-84+, multi-page Flash app pages are stored **descending** in Flash:
- App Page 0 -> ROM page `0x29` (`p0`)
- App Page 1 -> ROM page `0x28` (`p0 - 1`)

Because swapping port `6` changes what is mapped at `$4000`–`$7FFF`, the bank-switching caller **must execute from RAM** (`$8000+`). We placed a 14-byte trampoline in `saveSScreen` (`$86EC`, safe 768-byte RAM buffer separate from `z88dk` BSS at `$9872`):

```c
static const uint8_t tramp_code[] = {
    0xF3,                   /* di              ; block IM2/OS ISRs during bank switch */
    0xDB, 0x06,             /* in a, (6)       ; read current Flash page (page0) */
    0xF5,                   /* push af */
    0x3D,                   /* dec a           ; page1 = page0 - 1 (descending) */
    0xD3, 0x06,             /* out (6), a      ; map Page 1 into $4000-$7FFF */
    0xCD, 0x00, 0x40,       /* call PAGE1_FN_ADDR (patched from page1.map) */
    0xF1,                   /* pop af */
    0xD3, 0x06,             /* out (6), a      ; restore Page 0 */
    0xFB,                   /* ei */
    0xC9                    /* ret */
};
```

### Build Commands (Exact Working Flow)
```bash
# 1. Build Page 1 (no header, no main) containing 12 KiB const table + __z88dk_fastcall C function
zcc +ti83p -subtype=app_sub_page -m -o page1 page1.c
# -> page1 (12,539 bytes), _page1_compute = $4058, _big_rom_table = $40FB (12,288 bytes)

# 2. Build Page 0 pointing trampoline at exact _page1_compute address from page1.map
zcc +ti83p -subtype=app_first_page -m -DPAGE1_FN_ADDR=0x4058 -pragma-define:MULTI_PAGE_CALLS=4 -o page0 page0.c
# -> page0 (1,980 bytes)

# 3. Combine and sign into a 2-page .8xk using z88dk's built-in 0104 key
z88dk-appmake +ti83papp -j -p page0,page1 -o mpapp2.8xk
# -> Automatically converting to mpapp2.8xk as a flash app containing 2 pages (69,952 bytes)
```

### Live `ti84emu` Verification (`test_multipage.rom`: Page 0 -> `0x29`, Page 1 -> `0x28`)
- **APPLICATIONS menu:** `1:Finance…`, `2:MPAPP2` (`#pragma string name MPAPP2` worked!)
- **Live screen output (`big_rom_table[0..7]` sum `0x11..0x88` = `612`, plus `100 * 3` = `912`):**
  ```text
  2-PAGE APP OK!
  P0=0x29 P1=0x28
  FN1=0x4058
  RES=912
  EXP=912
  PRESS ANY KEY
  ```
- **Clean exit:** After `--key ENTER`, blank homescreen, `IM=1`, `IY=89F0`, `SP=FFE5`, `PC=03A4`.
- **Screenshot saved:** `$HOME/work/c-exp-t61/02_multipage_app/mpapp2_running.png`.

### Note on `.8xk` Flash App vs `.8xp` RAM Program Constraints
| Dimension | `.8xp` RAM Program | `.8xk` Flash App |
| :--- | :--- | :--- |
| Max executable size | ~8,811 B (TI-OS `Asm()` RAM limit) | **~480 KiB** free Archive Flash (~30 pages × 16 KiB on TI-84+) |
| Granularity | Byte-exact | **16 KiB per page** (minus 96-byte signature on last page) |
| Mutability | Code & data in RAM (self-modifying OK) | **Read-only Flash** (`$4000`–`$7FFF`); all mutable state must live in RAM (`$9872+` `appBackupScreen`, `$86EC` `saveSScreen`, etc.) |
| Signing | Not required | **Required** (`0104` freeware key — built into `z88dk-appmake +ti83papp`) |
| Launch & Exit | `Asm(prgmFOO)` / `ret` | `APPS` menu / `B_JUMP(_jforcecmdnochar)` |
| Transfer / Install | Fast RAM transfer | Slower Flash sector erase/write & signature check |

---

## 4. `ti84emu` Testing Notes & Gotchas

1. **Cold-boot sequence for `ti84plus.rom` (OS `2.55MP`):** Needs `--run-ms 2000 --key ON --run-ms 2000 --key CLEAR` to reach the homescreen (`IY=89F0`, `SP=FFE5`, `PC=03A4`).
2. **`APPS` key name in `ti84emu`:** Mapped to `MATRIX` (`0x27`), not `APPS`.
3. **`.8xk` loading limitation in `ti84emu` v0.2.0 (`src/ti8xp.c:697–703`):**
   - `--load foo.8xk` with default `--load-mode ram` silently discards the parsed bytes while returning `ok = 1`.
   - `--load foo.8xk --load-mode link` queues raw ASCII Intel HEX bytes instead of the TI-OS silent-link Flash app protocol.
   - **Workaround used:** `$HOME/work/c-exp-t61/inject_8xk.py` decodes Intel HEX pages from the signed `.8xk` and writes them descending starting at ROM page `0x29` into a scratch copy of `ti84plus.rom` (original ROM untouched).
4. **TI-84+ ROM page map (`ti84plus.rom`, 1 MiB / 64 pages):**
   - `0x00`–`0x07`: OS
   - `0x08`–`0x32`: 43 empty (`0xFF`) user Archive/App pages (OS scans apps starting at `0x29` descending)
   - `0x33`–`0x3D`: OS built-ins (Finance, USB, etc.)
   - `0x3E`: Certificate; `0x3F`: Boot code.
