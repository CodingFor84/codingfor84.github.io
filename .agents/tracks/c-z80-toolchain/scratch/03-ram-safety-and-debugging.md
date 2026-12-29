# Ticket 60: RAM Management, Safe C Crash Prevention & `ti84emu` Debugging (Monochrome TI-84+ Z80)

## Executive Summary + Action Steps

**Bottom line:** On monochrome TI-84+ (OS `2.55MP`) with `z88dk` `+ti83p`, you have **~340 bytes of safe hardware stack** at `main()` entry, **~316–329 B** of binary overhead to add `malloc()`/`free()`, and **three silent safe-RAM traps** discovered empirically during live `ti84emu` testing:

1. **`statVars` (`$8A3A`–`$8C4C`, 531 B) is NOT free in `z88dk` `+ti83p`.** `int83p.asm` places the IM2 interrupt vector table at **`$8B00`–`$8C00`** and `JP IntProcStart` at **`$8A8A`–`$8A8C`**; `intwrap83p.asm` places `intcount` at **`$8A8D`**. Writing a buffer or heap over `statVars` crashes on the next interrupt.
2. **`saveSScreen` (`$86EC`–`$89EB`, 768 B) is clobbered by TI-OS 2.55MP on exit.** After an `Asm(prgm...)` program returns, TI-OS writes `...........Done.` into `$86EC`–`$86FB`. Use `appBackUpScreen` (`$9872`–`$9B71`, 768 B) for post-exit inspection (in RAM `.8xp` programs only).
3. **In Flash Apps (`ti83papp_crt0.asm`), `z88dk` places BSS directly inside `appBackUpScreen` (`$9872`).** Do **not** treat `$9872` as free scratch RAM in `+ti83p -subtype=app_one_page` builds.

**Recommended Action Steps for TI-84+ C Developers:**
1. **Default to `static` locals and fixed-size pools** (`static MyStruct pool[N];`) — **0 B** allocator overhead, **4–6 B** stack overhead per call vs **66–70 B** for a 64 B `auto` array.
2. **If you need `malloc()`/`free()`**, declare `long heap;` at global scope, call `mallinit(); sbrk((void*)0x9872, 768);` (RAM `.8xp` only), and **avoid** `CLIB_MALLOC_HEAP_SIZE` (which bloats the `.8xp` against the **~8,811 B** RAM execution limit).
3. **Prefer `zsdcc` with `-SO3 --opt-code-size -Cs--reserve-regs-iy`** for tighter stack frames and smaller `.8xp` payloads while guarding `IY` (`$89F0`) under heavy register pressure.
4. **Use the RAM Debug Log Buffer recipe** in `appBackUpScreen` (`$9872`) with `"DBGLOG:"` magic header and extract it cleanly via `ti84emu --search "DBGLOG:" --mem 0x9872:0x40 --json`.
5. **Remember `--mem <addr>:<len>` parses `<len>` as hexadecimal** (e.g., `:32` dumps `0x32` = **50 bytes**, `:0x20` dumps 32 bytes).

---

## Reference Environment & Verified TI-84+ RAM Map

- **Host test workspace (isolated outside repo):** `$HOME/work/c-exp-t60/`
- **Toolchain:** `z88dk` (`zcc +ti83p -subtype=asm`), `SDCC 4.6.0 #16639 (Linux)`, `ti84emu 0.2.0`
- **ROM:** `$HOME/.local/share/ti84emu/ti84plus.rom` (TI-84+ OS `2.55MP`, 1,048,576 B)
- **RAM map cross-checked against:** `content/ti-84-asm/ram-map-quick-ref.md` and `content/ti-84-asm/ram-vs-flash.md`

| Region | Address Range | Size | `z88dk` `+ti83p` Status (Empirically Verified) |
| --- | --- | --- | --- |
| `textShadow` | `$8508`–`$8587` | 128 B | Homescreen text buffer (8×16). Clobbered by normal-font TI-OS text when `appTextSave` is set. |
| `saveSScreen` | `$86EC`–`$89EB` | 768 B | Safe *during* execution (if APD disabled). **Clobbered on exit** by TI-OS `2.55MP` (`...........Done.` at `$86EC`–`$86FB`). |
| `flags` (`IY`) | `$89F0` | — | Must stay `$89F0` for TI-OS `B_CALL`s. Restored by `intwrap83p.asm` ISR and `ti83p_crt0.asm` `__Exit`. |
| `statVars` | `$8A3A`–`$8C4C` | 531 B | **OCCUPIED by `z88dk` IM2!** `JP IntProcStart` at `$8A8A`–`$8A8C`, `intcount` at `$8A8D`, IV table at `$8B00`–`$8C00`. |
| `plotSScreen` | `$9340`–`$963F` | 768 B | `z88dk` default graphics buffer (`base_graphics = plotSScreen`, used by `cpygraph`). |
| `appBackUpScreen` | `$9872`–`$9B71` | 768 B | **Best scratch/heap/log RAM for `.8xp` programs** (survives TI-OS exit). **NOT free for Flash Apps** (`__crt_org_bss = $9872` in `ti83papp_crt0.asm`). |
| `userMem` | `$9D95`+ | dynamic | Program execution start (after `BB 6D` token at `$9D93`–`$9D94`). **~8,811 B** stock `Asm(` execution limit. |
| Hardware Stack (`SP`) | `~$FE66`–`$FFFF` | ~400 B | Grows down. No overflow guard. TI-OS idle `SP = $FFE5`; `main()` entry `SP = $FFBF`–`$FFC1`. |

---

## 1. Stack Inspection & Limits (`01_stack`)

### `z88dk` `+ti83p` CRT Findings
Inspected `$HOME/.local/z88dk/lib/target/ti83p/classic/ti83p_crt0.asm`, `ti83papp_crt0.asm`, `crt/classic/crt_init_sp.inc`, `intwrap83p.asm`, and `int83p.asm`:

- **`TAR__register_sp = -1`:** By default, `crt_init_sp.inc` does **not** move `SP`; the program runs directly on the TI-OS hardware stack (`$FE66`–`$FFFF`).
- **Exit restoration:** `ti83p_crt0.asm` saves `SP` at `(__restore_sp_onexit+1)` on entry, restores `IY = _IY_TABLE` (`$89F0`), sets `im 1`, restores `SP`, executes `ei`, and returns with `ret`.
- **Subtle finding — `I` register not restored:** After exit, `I` remains **`$8B`** (set by `int83p.asm`). This is harmless in `IM 1` (which ignores `I` and vectors to `$0038`), but shows up in `ti84emu --regs`.
- **Flash App CRT (`ti83papp_crt0.asm`):** Sets `defc __crt_org_bss = $9872` (`appBackUpScreen`), exits via `B_JUMP JForceCmdNoChar` (`$4027`), and leaves `(__restore_sp_onexit+1)` commented out.

### Live `ti84emu` Stack Measurements (`01_stack.c`)
Test program writes a `StackLog` struct (`magic = "STK1"`) to `appBackUpScreen` (`$9872`) while capturing `SP` at `main()`, across two nested calls with 64-byte `auto` arrays, and across two nested calls with 64-byte `static` arrays:

| Metric | `sccz80` (`-O2`) | `zsdcc` (`-SO3 --opt-code-size`) |
| --- | --- | --- |
| Raw payload / `.8xp` size | 875 B / 953 B | 751 B / 829 B |
| `magic` @ `$9872` | `"STK1"` (`53 54 4B 31`) | `"STK1"` (`53 54 4B 31`) |
| `SP` at homescreen idle | `$FFE5` (27 B used by TI-OS) | `$FFE5` (27 B used by TI-OS) |
| `SP` at `main()` entry | **`$FFBF`** (65 B below `$FFFF`) | **`$FFC1`** (63 B below `$FFFF`) |
| `SP` in `depth1_auto` (64 B `auto` buf) | **`$FF79`** (Δ = **70 B**: 64 + 2 ret + 4 frame) | **`$FF7F`** (Δ = **66 B**: 64 + 2 ret) |
| `SP` in `depth2_auto` (64 B `auto` buf) | **`$FF35`** (Δ = **68 B**: 64 + 2 ret + 2 frame) | **`$FF3B`** (Δ = **68 B**: 64 + 2 ret + 2 frame) |
| `SP` in `depth1_stat` (64 B `static` buf) | **`$FFB9`** (Δ = **6 B** vs `main`) | **`$FFBD`** (Δ = **4 B** vs `main`) |
| `SP` in `depth2_stat` (64 B `static` buf) | **`$FFB5`** (Δ = **4 B** vs `d1_stat`) | **`$FFB9`** (Δ = **4 B** vs `d1_stat`) |
| `IY` at `main()` entry | **`$89F0`** | **`$89F0`** |
| `sum_check` | `$0112` (274, exact match) | `$0112` (274, exact match) |
| Return state (`SP` / `IY` / `IM` / `I` / `PC`) | `$FFE5` / `$89F0` / `IM=1` / `I=8B` / `$03A4` | `$FFE5` / `$89F0` / `IM=1` / `I=8B` / `$03A4` |

**Raw `ti84emu --mem 0x9872:0x20` dumps:**
- `sccz80`: `53 54 4B 31 BF FF 79 FF 35 FF B9 FF B5 FF F0 89 12 01`
- `zsdcc`:  `53 54 4B 31 C1 FF 7F FF 3B FF BD FF B9 FF F0 89 12 01`

**Stack safety takeaway:**
- On TI-84+, `SP` starts at `$FFBF`–`$FFC1` inside `main()`. Against the ~400 B TI-OS hardware stack (`~$FE66`–`$FFFF`), **only ~335–345 B remain** — and IM2 interrupts (`intwrap83p.asm`) push `AF`, `HL`, `DE`, `BC`, `IY`, plus return address (**12+ B** of interrupt overhead at any time, plus TI-OS `RST $38` stack usage).
- Keep call depth shallow and **never** put large arrays (>32 B) or structs as `auto` locals. Use `static` locals (or a safe-RAM buffer) instead.
- If you truly need a larger stack (>300 B), relocate `SP` via `#pragma output REGISTER_SP = 0x9B72` (top of `appBackUpScreen`, RAM `.8xp` only); `ti83p_crt0.asm` automatically saves and restores TI-OS's original `SP` on `__Exit`.

---

## 2. Heap (`malloc`/`free`) Placement & Safe RAM Strategies (`02_heap`)

### Key `z88dk` Gotcha Found
Calling `mallinit()` + `sbrk((void*)0x9872, 768)` without declaring `long heap;` fails to link:
```
classic/alloc/malloc-classic/free.asm:25: error: undefined symbol: _heap
classic/alloc/malloc-classic/mallinit.asm:17: error: undefined symbol: _heap
classic/alloc/malloc-classic/malloc.asm:27: error: undefined symbol: _heap
classic/alloc/malloc-classic/sbrk_callee.asm:24: error: undefined symbol: _heap
```
**Fix:** Declare `long heap;` at global scope when initializing manually with `mallinit()` + `sbrk()`.

### Live `ti84emu` Verification (`appBackUpScreen` `$9872`, 768 B)
In `02_heap.c`, `HLOG` occupied `$9872`–`$9881` (16 B) and `sbrk((void*)0x9892, 736)` backed `malloc()`/`free()` with the remaining 736 B of `appBackUpScreen`:
1. Allocated `p1 = malloc(32)` (filled `0xA1`), `p2 = malloc(48)` (filled `0xB2`), `p3 = malloc(24)` (filled `0xC3`).
2. Called `free(p2)`.
3. Allocated `p4 = malloc(40)` (filled `0xD4`).

**Verified live dump (`zsdcc`, `ti84emu --mem 0x9872:0x20 --mem 0x9AE0:0x90`):**
```
9872: 48 45 50 31 52 9B 20 9B 06 9B DC 9A 00 01 00 00  |HEP1R. .........|
```
- `p1 = $9B52` (2-byte size header `20 00` at `$9B50`; 32× `0xA1` intact at `$9B52`–`$9B71`).
- `p2 = $9B20` (size header `30 00` at `$9B1E`; **`free(p2)` wrote `next = 0x0000` at `$9B20`–`$9B21`**, leaving `0xB2` in bytes 2..47).
- `p3 = $9B06` (size header `18 00` at `$9B04`; 24× `0xC3` intact at `$9B06`–`$9B1D`).
- `p4 = $9ADC` (40× `0xD4` intact at `$9ADC`–`$9B03`).
- `reused = 0`, `ok = 1`.
- **Empirical allocator behavior:** `z88dk`'s classic `malloc` allocates **top-down** inside the `sbrk()` region, puts a **2-byte size header** before each allocated block (using the first 2 bytes of payload as `next` when freed), and carved `p4` from the large main block rather than splitting the freed 48 B `p2` node.
- Clean return to TI-OS (`SP=FFE5`, `IY=89F0`, `IM=1`, `PC=03A4`).

### Exact Binary Size Overhead Comparison

Measured on raw executable payload (add **78 B** for `.8xp` container/header):

| Build Variant | `sccz80` (`-O2`) | Delta vs Empty | `zsdcc` (`-SO3 --opt-code-size`) | Delta vs Empty |
| --- | --- | --- | --- | --- |
| Empty `main()` (`sz_base.c`) | **395 B** (473 B `.8xp`) | — | **400 B** (478 B `.8xp`) | — |
| `static Entity pool[16];` (96 B pool, `sz_static.c`) | **499 B** (577 B `.8xp`) | **+104 B** | **502 B** (580 B `.8xp`) | **+102 B** |
| `mallinit()` + `sbrk((void*)0x9872, 768)` + `malloc` + `free` (`sz_sbrk.c`) | **724 B** (802 B `.8xp`) | **+329 B** | **716 B** (794 B `.8xp`) | **+316 B** |
| `#pragma define CLIB_MALLOC_HEAP_SIZE = 256` + `malloc` + `free` (`sz_bssheap.c`) | **937 B** (1,015 B `.8xp`) | **+542 B** | **929 B** (1,007 B `.8xp`) | **+529 B** |

**Recommendation:**
- **Best overall:** Fixed `static` object pool (`0 B` allocator overhead) or direct safe-RAM pointer (`#define SCRATCH ((uint8_t*)0x9872)`).
- **If dynamic sizing is needed (≤768 B):** Back `malloc`/`free` with `appBackUpScreen` (`$9872`, 768 B) via `sbrk()` — costs only **+316–329 B** of code instead of eating into the ~8,811 B `.8xp` limit with `CLIB_MALLOC_HEAP_SIZE`.
- **Advanced pattern (>768 B dynamic RAM):** Use TI-OS `B_CALL _CreateAppVar` / `_InsertMem` / `_DelMem` (in asm stubs) to allocate temporary User RAM blocks or resize an AppVar. Remember: always call `_DelMem` or clean up temporary AppVars before exiting, and never use `tempSwapArea` (`$82A5`) while archiving variables.

---

## 3. Crash-Safety Verification (`03_safety`)

### Empirical `IY` Register Check (`03_iy_stress.c`)
Compiled a register-pressured C stress test (`Actor` struct pointer arithmetic, 16-bit & 32-bit math, nested loops) with `-S` and grepped generated Z80 assembly for `\biy\b`:

| Compiler & Flags | Lines of `.asm` | `\biy\b` Instructions | Notes |
| --- | --- | --- | --- |
| `sccz80 -O2` | 525 | **0** | Does not use `IY`. |
| `zsdcc -SO3 --opt-code-size` (default) | 641 | **0** | Uses `IX` as frame pointer. |
| `zsdcc -SO3 --opt-code-size -Cs--reserve-regs-iy` | 637 | **0** | **Notice 4-line codegen diff!** (`ld hl, -10` vs `-14` frame in `_step_actor`.) |

**Takeaway:** `z88dk`'s `+ti83p` `ti83p.cfg` does **not** pass `--reserve-regs-iy` by default (unlike `rc2014.cfg`/`zx.cfg`/`cpm.cfg`). Although `zsdcc` 4.6.0 emitted **0** `iy` references in our stress test, passing **`-Cs--reserve-regs-iy`** is a cheap safety belt if you compile very register-heavy functions on `+ti83p`. (Note: use `-Cs--reserve-regs-iy`, **not** `-Cc--reserve-regs-iy`, to reach `zsdcc`.)

### Concrete Safe-C Checklist for Monochrome TI-84+
1. **Never touch `IY` or leave interrupts misconfigured:** Keep `IY = $89F0` before any TI-OS `B_CALL`. `z88dk`'s `intwrap83p.asm` automatically saves/restores `IY` and shadow registers (`AF'`, `BC'`, `DE'`, `HL'`) across TI-OS IM2 ticks.
2. **Never use `statVars` (`$8A3A`–`$8C4C`) in `z88dk` `+ti83p`:** The IM2 vector table (`$8B00`–`$8C00`), `JP IntProcStart` (`$8A8A`–`$8A8C`), and `intcount` (`$8A8D`) live there.
3. **Expect `saveSScreen` (`$86EC`) to be wiped on exit** by TI-OS `2.55MP` (`...........Done.`). Do not expect data written to `$86EC` to survive returning to the homescreen.
4. **Never use `appBackUpScreen` (`$9872`) as raw scratch inside a Flash App (`.8xk`):** `ti83papp_crt0.asm` maps BSS there (`__crt_org_bss = $9872`).
5. **Know which regions `B_CALL`s clobber:** `OP1`–`OP6` (`$8478`–`$84B9`) are overwritten by nearly all TI-OS routines; `textShadow` (`$8508`–`$8587`) is overwritten by homescreen text when `appTextSave` is set; `plotSScreen` (`$9340`–`$963F`) is overwritten by graph routines and `cpygraph`.
6. **Avoid recursion and large `auto` locals:** ~335–345 B of safe TI-OS hardware stack remain at `main()` entry (minus IM2 ISR pushes).
7. **Respect the ~8,811-byte RAM code limit** for stock `Asm(prgm...)` execution (move mutable pools/heaps to safe RAM or AppVars, or switch to a Flash App `.8xk` / shell).
8. **Exit cleanly:** Return from `main()` (or call `exit(0)`) so `ti83p_crt0.asm` restores `IY = $89F0`, `IM 1`, `SP`, and `EI`.

---

## 4. `ti84emu` Troubleshooting & Logging Recipes (`04_debug_log`)

### Verified Boot & `Asm(` Launch Sequence (TI-84+ OS `2.55MP`)
Fresh ROM boots require waking the calculator with `ON` before saving a reusable `.sav` snapshot:
```bash
# 1. Boot once and save reusable idle homescreen state
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" --quiet \
  --run-ms 500 --key ON --run-ms 4000 --key CLEAR --wait-idle 2000 \
  --save-state booted.sav --regs --screen-ocr

# 2. Load via --load-mode link and execute via CATALOG -> Asm(prgm...)
# NOTE: Use "2ND,0" (sequential), NOT "2ND+0" (chord). Asm( is 6 DOWNs from start of CATALOG.
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" --sav booted.sav --quiet --auto-wait \
  --load-mode link --load prog.8xp \
  --keys "2ND,0,DOWN,DOWN,DOWN,DOWN,DOWN,DOWN,ENTER,PRGM,ENTER,ENTER" \
  --regs --screen-ocr
```

### Working C RAM Debug Log Buffer (`04_debug_log.c`)
Writes ASCII log lines with `"DBGLOG:\n"` magic header and NUL terminator into `appBackUpScreen` (`$9872`, survives exit to homescreen):

```c
#include <stdint.h>
#define DBGLOG_ADDR ((char*)0x9872) /* appBackUpScreen: survives TI-OS "Done" on exit */
#define DBGLOG_MAX  760
static uint16_t dbg_pos = 0;

static void dbg_init(void) {
    static const char hdr[] = "DBGLOG:\n";
    for (uint8_t i = 0; hdr[i]; i++) DBGLOG_ADDR[dbg_pos++] = hdr[i];
    DBGLOG_ADDR[dbg_pos] = '\0';
}
static void dbg_log(const char *s) {
    while (*s && dbg_pos < DBGLOG_MAX) DBGLOG_ADDR[dbg_pos++] = *s++;
    if (dbg_pos < DBGLOG_MAX) DBGLOG_ADDR[dbg_pos++] = '\n';
    DBGLOG_ADDR[dbg_pos] = '\0';
}
static void dbg_hex16(uint16_t v) {
    static const char hex[] = "0123456789ABCDEF";
    if (dbg_pos + 7 >= DBGLOG_MAX) return;
    DBGLOG_ADDR[dbg_pos++] = '0'; DBGLOG_ADDR[dbg_pos++] = 'x';
    DBGLOG_ADDR[dbg_pos++] = hex[(v >> 12) & 0xF];
    DBGLOG_ADDR[dbg_pos++] = hex[(v >> 8)  & 0xF];
    DBGLOG_ADDR[dbg_pos++] = hex[(v >> 4)  & 0xF];
    DBGLOG_ADDR[dbg_pos++] = hex[ v        & 0xF];
    DBGLOG_ADDR[dbg_pos++] = '\n';
    DBGLOG_ADDR[dbg_pos]   = '\0';
}
```
*(Tip: If you want to log into `saveSScreen` `$86EC` instead, attach a `--break <addr>` before `main()` returns so TI-OS doesn't overwrite `$86EC` with `...........Done.`.)*

### Tested Extraction & Inspection Commands

1. **Extract RAM log to host `.log` file via `--search` + `--mem` + `--json`:**
   ```bash
   ti84emu --rom "$ROM" --sav booted.sav --quiet --auto-wait \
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
   Verified output written to `debug_run.log` (33 B):
   ```
   DBGLOG:
   INIT
   VAL=
   0xBEEF
   EXIT_OK
   ```
   *(Note: `--search "DBGLOG:"` returns **4** matches — the live log buffer at `$9872`, the string literal inside `userMem` at `$A0CC`, and stored/temp copies at `$A407` and `$FC07`. Filter by logical address `9872`.)*

2. **Quick CLI flag cheatsheet (all verified live):**
   - `--regs` — inspect `AF`, `BC`, `DE`, `HL`, shadow regs, `IX`, `IY` (must be `89F0` at OS idle), `SP` (`FFE5` at idle), `PC`, `I`, `IM`, `HALT`, and memory bank `Pages`.
   - `--mem <addr>:<len>` — hex + ASCII dump. **Gotcha:** `<len>` is parsed as **hex** (`0x9872:32` dumps **50 bytes**, `0x9872:0x20` dumps **32 bytes**).
   - `--search "<str>"` / `--search-hex <bytes>` — scan all Flash ROM and RAM pages, returning `kind`, `page`, `offset`, `phys`, and `logical` addresses.
   - `--screen-ocr` — decode 96×64 LCD to 16×8 ASCII grid + highlighted spans (best for menus, `ERR:SYNTAX`, `CATALOG`).
   - `--screen-text` — dump `textShadow` (`$8508`–`$8587`, 16×8).
   - `--screen-png <path>` — save 96×64 monochrome PNG screenshot (verified: `screen.png`, 224 B).
   - `--json` — emit structured JSON (`{"model":..., "results":[...]}`) for scripted CI/test assertions.

---

UNVERIFIED / GAPS:
- Physical TI-84+ hardware test not run (tested in `ti84emu 0.2.0` on OS `2.55MP` ROM).
- `_InsertMem` / `_DelMem` AppVar dynamic allocation was documented as a pattern only and not executed live in `ti84emu` in this ticket.
- `REGISTER_SP` custom stack relocation (`#pragma output REGISTER_SP = 0x9B72`) was verified in `crt_init_sp.inc` / `ti83p_crt0.asm` source only, not live-executed.
- `saveSScreen` (`$86EC`) breakpoint-before-exit capture was not separately executed (post-exit overwrite by `...........Done.` was verified live).
