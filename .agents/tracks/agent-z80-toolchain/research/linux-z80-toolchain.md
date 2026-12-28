# Linux Z80 Assembly Toolchain and Canonical `ti83plus.inc` (Monochrome TI-84+)

**Ticket:** [29-linux-z80-assembler-toolchain-research.md](../29-linux-z80-assembler-toolchain-research.md)
**Target:** Monochrome TI-84+ / TI-83+ family (Z80 CPU, `.8xp` RAM programs and `.8xk` Flash apps) on Ubuntu Linux x64
**Research date:** 2026-12-29

## Executive Summary + Action Steps

- **Top recommendation:** Use **`spasm-ng`** (`alberthdev/spasm-ng`) as the primary Linux Z80 assembler, paired with **`rabbitsign`** (`abbrev/rabbitsign` or Ubuntu `apt` package) for signing `.8xk` Flash apps when needed.
- **Why `spasm-ng` wins for monochrome TI-84+:** It builds cleanly from C/C++ with `make` on Ubuntu Linux, understands standard TI-84+ syntax (`#include "ti83plus.inc"`, `bcall(...)`, `.org userMem`), and exports valid `.8xp` RAM programs directly (including header, `$BB,$6D` token bytes when included in source, and checksum). It can also build with `NO_APPSIGN=1` if you want zero OpenSSL/GMP dependencies and delegate `.8xk` signing to `rabbitsign`.
- **Fallback / alternative:** For pure Z80 assembly with custom packaging, **`sjasmplus`** (`z00m128/sjasmplus`) is actively maintained and BSD-licensed, but it does **not** natively export `.8xp`/`.8xk` — you would need a separate packer (`convbin` or `binpac8x.py`). **`z88dk`** is best for C programs rather than raw TI-84+ `.asm` tutorials. **`fasmg`** is standard for the color TI-84+ CE (eZ80), not monochrome Z80. **`Brass`** should be skipped — its own author warns not to use it for new projects.
- **`ti83plus.inc` licensing warning:** The classic `ti83plus.inc` carries a Texas Instruments copyright notice (`Copyright (c) 1999, 2001 Texas Instruments`), **not** an open-source license. Because of that, do **not** assume we can freely relicense or blindly vendor TI's copyrighted file into this repo without checking legal terms; instead, document how to fetch it from `spasm-ng` or WikiTI (`83Plus:OS:ti83plus.inc`), or keep a minimal self-written equates header for small docs examples.

### Action Steps

1. **Install build prerequisites on Ubuntu x64:** `build-essential` (plus `libgmp-dev`, `libssl-dev`, `zlib1g-dev` if building `spasm-ng` with built-in app signing, or skip them with `make NO_APPSIGN=1`).
2. **Build `spasm-ng` from source** (`https://github.com/alberthdev/spasm-ng`) or test the `v0.5-beta.3` `.deb` / binary release (note: `v0.5-beta.3` is from 2017, so building from `master` is safer on modern Ubuntu 22.04/24.04).
3. **Install `rabbitsign`** via `sudo apt-get install rabbitsign` (confirmed in Ubuntu `universe` repo for `noble` and newer) for Flash app (`.8xk`) signing using the included `0104` freeware key.
4. **Test the Hello World recipe** below (`.asm` → `.8xp`) and verify the generated `.8xp` in a Linux TI-84+ emulator (from Ticket 28) once both tools are installed.
5. **Decide repo policy for `ti83plus.inc`:** Either link/fetch it externally during setup (`spasm-ng/inc/ti83plus.inc` or WikiTI `83Plus:OS:ti83plus.inc`) or commit a tiny, clean-room equates file for our own example programs.

---

## 1. Linux Z80 Assembler Comparison

| Assembler | Repo / Upstream | License | Ubuntu Linux x64 Buildability | Native `.8xp` / `.8xk` Output | TI-84+ Z80 Syntax Compatibility | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| **`spasm-ng`** | [alberthdev/spasm-ng](https://github.com/alberthdev/spasm-ng) | GPL-2.0 (Fedora notes GPLv2 and BSD) | `make` with `gcc`/`g++`. Optional deps: `libgmp-dev`, `libssl-dev`, `zlib1g-dev` (removable with `make NO_APPSIGN=1`). Prebuilt `.deb` exists for `v0.5-beta.3` (2017). | **Yes** — exports `.8xp`, `.8xv`, and signed `.8xk` (when built with app signing enabled). | **Best** — ships `inc/ti83plus.inc`, supports `bcall(...)` / `B_CALL(...)` macros, `.org userMem`, `.db t2ByteTok, tAsmCmp`. | **Primary choice** |
| **`sjasmplus`** | [z00m128/sjasmplus](https://github.com/z00m128/sjasmplus) | BSD | Very active, builds cleanly via GNU `make` or `cmake`. 512+ CI tests. | **No** — targets ZX Spectrum/Next/Amstrad CPC (`SAVESNA`, `SAVETAP`, `SAVENEX`). Needs external `.8xp` packer. | Moderate — standard Z80 opcodes, great macros/Lua, but no built-in TI `.inc` or `bcall` conventions. | Good fallback for raw binary + packer |
| **`z88dk` (`z80asm` + `appmake`)** | [z88dk/z88dk](https://github.com/z88dk/z88dk) | Artistic License 2.0 (per `z88dk/LICENSE` / license model) | Active repo, larger full C+ASM toolchain build. | Partial / shell-focused — `appmake` supports TI-83+ via `-create-app`, historically geared toward shells like Ion (known past `.8xp` 2-byte header quirk in [issue #984](https://github.com/z88dk/z88dk/issues/984)). | Low for raw TI-84+ tutorials — uses `z80asm` syntax and `z88dk` CRT startup rather than `ti83plus.inc`. | Better for C than Z80 ASM docs |
| **`fasmg`** | [tgrysztar/fasmg](https://github.com/tgrysztar/fasmg) | BSD-style permissive ([`core/license.txt`](https://github.com/tgrysztar/fasmg/blob/master/core/license.txt)) | Tiny, fast, cross-platform x86/Linux assembler engine. | **No** (via external macro packages + `convbin`). | Dominant in **TI-84+ CE (eZ80)** toolchain ([`cesium`](https://github.com/mateoconlechuga/cesium), `ti84pceg.inc`), **not** monochrome Z80 `ti83plus.inc`. | Wrong target (use for CE/eZ80 only) |
| **`Brass`** | [benryves/Brass](https://github.com/benryves/Brass) | MIT | Older codebase; README warns against new use. | Originally targeted TI-73/82/83/83+/85/86. | Historically TI-friendly, but unmaintained. | **Avoid** — author says *"Please do not use it in your new projects."* |

### Notes on `spasm-ng` Build & OpenSSL 3 Gotcha

- **Current repo state:** `spasm-ng` was last tagged at `v0.5-beta.3` (August 2017) on [GitHub Releases](https://github.com/alberthdev/spasm-ng/releases), which provides 32-bit and 64-bit `.deb` packages.
- **Building from source on Ubuntu:**
  - Full build (with built-in app signing):
    ```bash
    sudo apt-get install build-essential libssl-dev zlib1g-dev libgmp-dev
    make version
    make
    ```
  - Minimal build (no OpenSSL/GMP deps — pair with `rabbitsign` for `.8xk`):
    ```bash
    sudo apt-get install build-essential
    make version
    make NO_APPSIGN=1
    ```
- **Note on OpenSSL 3:** Ubuntu 22.04+ and 24.04 ship OpenSSL 3.x instead of OpenSSL 1.1. Older C codebases using legacy OpenSSL APIs can emit deprecation warnings or linker issues on Ubuntu 24.04. Building with `NO_APPSIGN=1` avoids OpenSSL and GMP completely and lets `rabbitsign` handle Flash app signing instead.
- **Key CLI flags confirmed from `spasm-ng` README/usage:**
  - `spasm [options] <input file> <output file>`
  - `-E` = Assemble eZ80 code (do **not** use for monochrome TI-84+ Z80!)
  - `-T` = Generate code listing
  - `-I <dir>` = Add include directory search path (e.g., `-I ./inc`)

---

## 2. Canonical `ti83plus.inc` Sources & Licensing

The repository already references `TI83plus.inc` in multiple pages (such as `content/ti-84-asm/dev-guide/system-development-environment.md`, `content/tios-system/GetKey.md`, and `content/tios-system/PutMap.md`), as well as the earlier hooks research note (`.agents/tracks/site-content-expansion/research/wikiti-hooks-landscape.md`).

### Main Upstream Sources

1. **`spasm-ng` bundled `inc/ti83plus.inc`** — [alberthdev/spasm-ng/blob/master/inc/ti83plus.inc](https://github.com/alberthdev/spasm-ng/blob/master/inc/ti83plus.inc)
   - 3,898 lines (3,764 LOC), 117 KB.
   - Header shows `Last Updated 11/09/2001` and `Copyright (c) 1999, 2001 Texas Instruments: The Licensed Materials are...`.
   - Defines `bcall(xxxx)` macro as `rst 28h \ .dw xxxx`, plus `.addinstr B_CALL * EF 3 NOP 1` and `bjump(label)`.
2. **WikiTI community-expanded `ti83plus.inc`** — referenced at `https://wikiti.brandonw.net/index.php?title=83Plus:OS:ti83plus.inc` (also noted in [`siraben/ti84p-re`](https://github.com/siraben/ti84p-re) as the *"full 2007 TI-83 Plus SDK equates file hosted on WikiTI"*, defining TI-84 Plus-era `0x8xxx` boot `bcall` IDs).
   - More complete than the older 2001 TI SDK copy for TI-84+ / OS 2.55MP hooks, RAM areas, and boot calls.

### Licensing & Vendoring Assessment

- **Do not assume open-source redistribution rights:** TI's original `ti83plus.inc` starts with a Texas Instruments copyright notice (`All Rights Reserved` / SDK Licensed Materials). Fedora's legal mailing list specifically raised a licensing question about `inc/ti83plus.inc` ([Fedora legal archive, Aug 2016](https://lists.fedoraproject.org/archives/list/legal@lists.fedoraproject.org/thread/LLGMBUU4SSZGMY5R7Q7TR2G5E3WPMX7T/)).
- **Recommended repo strategy:**
  - **For full builds / local agent tooling:** Download `ti83plus.inc` externally into a gitignored build/tools folder (or use the one bundled with `spasm-ng`).
  - **For small verified examples in docs:** Either keep a tiny header defining only the exact addresses used (e.g., `_PutS = 450Ah`, `_ClrLCDFull = 4540h`, `_GetKey = 4972h`, `userMem = 9D95h`), which are factual numeric OS entry points rather than copied SDK prose.
  - **Naming caveat (`bcall` vs `B_CALL`):** Most `ti83plus.inc` editions define `bcall(...)` (lowercase), while TI's SDK docs and older tutorials often write `B_CALL(...)` or `b_call(...)`. Mention this explicitly in site docs so readers know why an example might fail to assemble if they mix include files.

---

## 3. Flash App Signing & `.8xp` Packaging Tools on Linux

### Flash App Signing: `rabbitsign`

- **Upstream repo:** [abbrev/rabbitsign](https://github.com/abbrev/rabbitsign) (by Benjamin Moody; also mirrored at [ticalc.org](https://www.ticalc.org/archives/files/fileinfo/383/38392.html), v2.1)
- **License:** GPL-3.0 or later
- **Ubuntu Linux x64 availability:** Packaged directly in Ubuntu `universe` (`rabbitsign`, e.g. `2.1+dmca1-2` in Ubuntu `noble`, `2.1+dmca1-4` in newer releases; see [packages.ubuntu.com](https://packages.ubuntu.com/en/stonking/amd64/devel/rabbitsign)). Also builds from source with `./configure && make && make check && sudo make install` (optional `libgmp-dev` recommended for speed).
- **Built-in freeware key:** Includes the TI-83/84 Plus shareware/freeware signing key **`0104`** inside the library (no external `.key` file required). Also includes the unofficial `05` OS signing key.
- **Usage:**
  ```bash
  # Sign an Intel HEX or binary app into GraphLink .8xk format
  rabbitsign -g myapp.hex
  # Verify an existing signature (exit 0 = valid)
  rabbitsign -c myapp.8xk
  ```
- **Caveat (from `rabbitsign(1)` manpage):** Apps that come very close to filling the last Flash page can trigger a TI-Connect transfer bug (TiLP handles them fine). `rabbitsign` accepts `-f` to force signing and `-P` to append an extra page for the signature if needed.

### `.8xp` Packaging Utilities (Only Needed If Not Using `spasm-ng`)

If you ever pair a raw-binary assembler (like `sjasmplus`) with a separate `.8xp` packer:

- **`binpac8x.py` (v1.3)** — [ticalc.org](https://www.ticalc.org/archives/files/fileinfo/429/42915.html). Classic Python packer created to replace 16-bit DOS `DevPac8x` on Linux/Windows. Single script (`8,590` bytes).
- **`convbin`** — [mateoconlechuga/convbin](https://github.com/mateoconlechuga/convbin). Actively maintained C utility (used by the CE toolchain). Supports binary/CSV/8x inputs and `.8xp`, `.8xv`, `.8xg`, compression (`zx0`, `zx7`).
- **`tivars_lib_cpp`** — [LibHunt listing](https://www.libhunt.com/compare-tivars_lib_cpp-vs-mscharconv) (MIT-licensed C++ library by `adriweb`). Useful for inspecting/decoding/converting TI-82/83/84 variable files (`.8xp`, `.8xv`, etc.) via CLI.

---

## 4. Minimal "Hello World" Monochrome TI-84+ Example (`.asm` → `.8xp`)

### Verified Numeric Equates Used

These addresses match the TI-83 Plus / TI-84+ system routine tables and community sources ([ticalc.org tutorial](https://www.ticalc.org/archives/news/articles/3/30/30863.html), [`libticalcs/romdump_84p_usb/romdump.z80`](https://github.com/debrouxl/tilibs/blob/master/libticalcs/trunk/src/romdump_84p_usb/romdump.z80)):

- `userMem` = `$9D95` (execution start for `Asm(prgm...)` programs; the two-byte token header `$BB, $6D` is placed at `$9D93–$9D94` when counted before code execution, or emitted at the start of the `.org userMem-2` body)
- `t2ByteTok` = `$BB`, `tAsmCmp` = `$6D` (`AsmPrgm` compiled Z80 program marker)
- `_ClrLCDFull` = `$4540` (clears full 96×64 LCD)
- `_PutS` = `$450A` (prints zero-terminated string pointed to by `HL` at `curRow`/`curCol`)
- `_GetKey` = `$4972` (waits for a keypress)
- `curRow` = `$800C`, `curCol` = `$800D` (cursor position, optional; `0, 0` = top-left)

> **Important quirk with `.org userMem` vs `.org userMem-2`:** On the monochrome TI-84+, TI-OS copies the program bytes **after** `$BB, $6D` to `userMem` (`$9D95`), OR includes them in the variable starting at `$9D93`. With `spasm-ng`, the standard convention is `.org userMem - 2` followed by `.db t2ByteTok, tAsmCmp` so that every label after those two bytes lands at its true runtime address starting at `$9D95`. (Note: the web demo `spasm-emscripten` shows `.org userMem` followed by `.db t2ByteTok, tAsmCmp`, which shifts labels by 2 bytes if not corrected — test label resolution in your listing `-T` output and on an emulator!)

### Source File: `hello.asm`

```z80
.nolist
#include "ti83plus.inc"
.list

.org userMem - 2
.db t2ByteTok, tAsmCmp

    bcall(_ClrLCDFull)
    ld hl, 0
    ld (curRow), hl      ; curRow = 0, curCol = 0 (little-endian)
    ld hl, message
    bcall(_PutS)
    bcall(_GetKey)
    ret

message:
    .db "Hello, World!", 0
```

*(If assembling without `ti83plus.inc`, replace `#include "ti83plus.inc"` with the macro and numeric equates: `#define bcall(addr) rst 28h \ .dw addr`, `userMem = $9D95`, `t2ByteTok = $BB`, `tAsmCmp = $6D`, `_ClrLCDFull = $4540`, `_PutS = $450A`, `_GetKey = $4972`, `curRow = $800C`.)*

### Exact CLI Build Command (`spasm-ng`)

```bash
spasm -T -I ./inc hello.asm hello.8xp
```

- `-I ./inc` tells `spasm-ng` where to find `ti83plus.inc`.
- `-T` writes a listing file so an agent can inspect the assembled addresses (confirming the first `rst 28h` opcode lands at `$9D95`, right after `$BB $6D` at `$9D93–$9D94`).
- `hello.8xp` is generated directly with the TI-83+/84+ `.8xp` variable header and checksum.
- **On-calculator / emulator run command:** `Asm(prgmHELLO)` (from the home screen, `2nd` → `0` (`CATALOG`) → `Asm(`, then `PRGM` → `HELLO`).

---

## UNVERIFIED / GAPS

- **Not assembled/executed live in this VM:** Neither `spasm-ng` nor `rabbitsign` is installed in the current VM environment (only `gcc`, `g++`, `make`, and `python3` were found via `which`), and no TI-84+ emulator was run in this ticket. The `hello.asm` recipe and `spasm -T -I ./inc hello.asm hello.8xp` command are verified against primary documentation/examples, **not** yet executed end-to-end here.
- **OpenSSL 3 compilation of `spasm-ng` `master`:** GitHub raw pages were blocked by fetch policy in this session, so the exact OpenSSL 3 API compatibility of `spasm-ng`'s `master` branch was not inspected line-by-line. Building with `make NO_APPSIGN=1` avoids OpenSSL/GMP entirely.
- **Exact `spasm-ng` `.8xk` output flags:** While `spasm-ng` README confirms app signing support using GMP/OpenSSL, the exact CLI flags for `.8xk` output (versus `rabbitsign -g`) were not directly browsed from `main.cpp`. Recommend using `rabbitsign` for `.8xk` signing until verified locally.
- **Exact `ti83plus.inc` redistribution terms:** Only the top header (`Copyright (c) 1999, 2001 Texas Instruments`) and Fedora legal thread existence were confirmed; the full TI SDK license text was not retrieved. Treat `ti83plus.inc` as non-redistributable until legally verified.
- **WikiTI direct page fetch:** WikiTI URLs (`wikiti.brandonw.net`) were cited from search snippets and existing repo notes (`wikiti-hooks-landscape.md`), not fetched verbatim in this session.
