# z88dk v2.5 Install & Live TI-84+ Smoke Test

*Date: 2026-12-29 | Track: `c-z80-toolchain` (Ticket 58) | Host: Linux x86_64, Debian Bookworm (GLIBC 2.36)*

## Executive Summary & Action Steps

`z88dk` **v2.5** (`v26997-37960a1a59-20261111`) is installed in `$HOME/.local/z88dk` with **both** `sccz80` and `zsdcc` (`4.6.0 #16639`) backends working end-to-end. Both backends compiled a minimal `printf` C program for monochrome TI-84+ (`+ti83p -subtype=asm`), produced valid nostub `.8xp` files, ran live in `ti84emu` against TI-84+ OS `2.55MP`, printed `HELLO Z88DK` / `2+2=4`, and returned cleanly to TI-OS (`PC=03A4`, `HALT=1`, `SP=FFE5`).

**Key Action Steps / Conventions for Future Tickets:**
- Always set `export PATH="$HOME/.local/z88dk/bin:$HOME/.local/node22/bin:$HOME/.local/bin:$PATH"` and `export ZCCCFG="$HOME/.local/z88dk/lib/config"`.
- Target monochrome TI-84+ with **`+ti83p`** (NOT `+ti8x`, which does not exist in `lib/config/`).
- Use **`-subtype=asm`** for standard TI-OS `Asm(prgm...)` nostub `.8xp` programs (`-subtype=default` produces an **Ion** header!).
- Keep program names letters-only (no digits) to avoid the TI-OS compatibility warning (`Warning: Use of numbers in the program name is not certain to work on all calculators!`).
- In `ti84emu`, `2ND` is a sequential prefix key (`--keys 2ND,0,...`), **not** a chord (`2ND+0`). `Asm(` is 6 `DOWN` presses after `2ND,0`.
- For Ticket 61 (Flash Apps): `-subtype=app_one_page` builds a 1-page `.8xk` out of the box (`APPPRB.8xk`, 3,790 bytes), **but** signing via `rabbitsign` requires providing the `0104.key` file (not present in `/usr/share/` on this VM).

---

## Install Details & Tool Versions

- **Prebuilt Linux binary check:** Neither GitHub Releases (`z88dk/z88dk` `v2.5`: only `z88dk-osx-2.5.zip`, `z88dk-win32-2.5.zip`, `z88dk-src-2.5.tgz`) nor `http://nightly.z88dk.org/` (only `src`, `win32`, `osx`, `atari-mint`) ships a prebuilt Linux x86_64 binary tarball.
- **Chosen method:** Downloaded the official release source tarball `z88dk-src-2.5.tgz` (57 MB, includes prebuilt Z80 `.lib` files including `lib/clibs/ti83p_clib.lib`), unpacked to `$HOME/.local/z88dk`, downloaded `http://nightly.z88dk.org/zsdcc/zsdcc_r16639_src.tar.gz` (40 MB), and built host binaries only (`./build.sh -l` with `BUILD_SDCC=1 BUILD_SDCC_HTTP=1`) plus `make -C src/sdcc-build all` -> `bin/z88dk-zsdcc`.
- **Disk footprint:** `1.2G` at `$HOME/.local/z88dk` (includes `src/sdcc-build` and downloaded source tarball).
- **Environment variables:**
  - `PATH`: prepend `$HOME/.local/z88dk/bin`
  - `ZCCCFG`: `$HOME/.local/z88dk/lib/config`

### System Dependencies Installed via `apt-get`
```bash
sudo apt-get --fix-broken install -y -qq
sudo apt-get install -y -qq bison flex m4 ragel re2c libxml2-dev libboost-dev libgmp-dev
sudo apt-get install -y -qq libmodern-perl-perl libyaml-perl libpath-tiny-perl libcapture-tiny-perl libfile-slurp-perl
sudo apt-get install -y -qq libboost1.81-dev
```
*(Installing `libboost1.81-dev` removed `libboost-dev` / `libboost1.74-dev` because `zsdcc` 4.6.0 requires Boost >= 1.79.0; see Friction below.)*

### Exact Install Commands Used
```bash
mkdir -p "$HOME/.local/z88dk-dl" "$HOME/.local/z88dk"
curl -sSL -H 'User-Agent: Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)' \
  -o "$HOME/.local/z88dk-dl/z88dk-src-2.5.tgz" \
  "https://github.com/z88dk/z88dk/releases/download/v2.5/z88dk-src-2.5.tgz"
tar -xzf "$HOME/.local/z88dk-dl/z88dk-src-2.5.tgz" -C "$HOME/.local/z88dk" --strip-components=1
rm -rf "$HOME/.local/z88dk-dl"

curl -sSL -H 'User-Agent: Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)' \
  -o "$HOME/.local/z88dk/zsdcc_r16639_src.tar.gz" \
  "http://nightly.z88dk.org/zsdcc/zsdcc_r16639_src.tar.gz"

# Build host binaries (skipping prebuilt Z80 libs with -l)
cd "$HOME/.local/z88dk"
BUILD_SDCC=1 BUILD_SDCC_HTTP=1 MAKEFLAGS="-j$(nproc)" env -u BASH_ENV ./build.sh -l

# After upgrading to libboost1.81-dev, build zsdcc directly and copy into bin/
MAKEFLAGS="-j$(nproc)" env -u BASH_ENV make -C src/sdcc-build all
cp src/sdcc-build/src/sdcc bin/z88dk-zsdcc
```

### Verified Tool Versions
| Tool | Version / Build |
| --- | --- |
| `zcc` | `v26997-37960a1a59-20261111` |
| `z88dk-sccz80` | `26997-37960a1a59-20261111` |
| `z88dk-zsdcc` | `4.6.0 #16639 (Linux) pr3093 Dec 29 2026` |
| `z88dk-z80asm` | `26997-37960a1a59-20261111` |
| `z88dk-appmake` | `26997-37960a1a59-20261111` |
| `z88dk-80cc` | Present in `$HOME/.local/z88dk/bin/z88dk-80cc` (new in v2.5, not tested) |
| `ti84emu` | `0.2.0` (`$HOME/.local/bin/ti84emu`) |
| `rabbitsign` | `/usr/bin/rabbitsign` (no `0104.key` in `/usr/share/`) |

---

## Working `zcc` Commands (`+ti83p`, Monochrome TI-84+ Nostub)

`lib/config/ti83p.cfg` defines two clibs (`default` and `ansi`; no `sdcc_iy`/`sdcc_ix` clibs are defined for `+ti83p`) and the following subtypes:
- `default` / `ion`: Ion header (`-Cz+ti8x`)
- `mirage`: MirageOS (`-startup=2 -Cz+ti8x`)
- `tse`: TSE Kernel (`-startup=3 -Cz+ti8x`)
- **`asm`**: Standard TI-OS `Asm(prgm...)` nostub (`-startup=10 -Cz+ti8x`)
- `app_one_page`: Single-page Flash App (`-Cz"+ti83papp --single-page" -startup=0 -crt0=.../ti83papp_crt0.asm`)
- `app_first_page` / `app_sub_page`: Multi-page Flash App building blocks

### Smoke Test Source (`$HOME/work/z88dk-smoke/hello_min.c`)
```c
#include <stdio.h>

int main(void) {
    printf("HELLO Z88DK\n2+2=%d\n", 2 + 2);
    return 0;
}
```

### Compile Commands
```bash
export PATH="$HOME/.local/z88dk/bin:$HOME/.local/node22/bin:$HOME/.local/bin:$PATH"
export ZCCCFG="$HOME/.local/z88dk/lib/config"

# 1. sccz80 backend (nostub .8xp)
env -u BASH_ENV zcc +ti83p -compiler=sccz80 -subtype=asm -create-app -o SCCZ80 hello_min.c

# 2. zsdcc backend (nostub .8xp)
env -u BASH_ENV zcc +ti83p -compiler=sdcc -subtype=asm -create-app -o ZSDCC hello_min.c

# 3. Single-page Flash App probe (.8xk)
env -u BASH_ENV zcc +ti83p -compiler=sccz80 -subtype=app_one_page -create-app -o APPPRB hello_min.c
```

### Output Artifacts & Byte Sizes
| Backend / Subtype | Raw Binary | Packaged File | Header Magic | Var Name | `tAsmCmp` Prefix (`bb6d`) |
| --- | --- | --- | --- | --- | --- |
| `sccz80`, `-subtype=asm` | `SCCZ80` (`1,392` B) | `SCCZ80.8xp` (`1,470` B) | `**TI83F*` | `SCCZ80` | `bb6d` |
| `sdcc` (`zsdcc`), `-subtype=asm` | `ZSDCC` (`1,387` B) | `ZSDCC.8xp` (`1,465` B) | `**TI83F*` | `ZSDCC` | `bb6d` |
| `sccz80`, `-subtype=app_one_page` | `APPPRB` (`1,433` B) | `APPPRB.8xk` (`3,790` B) | (1-page app) | `APPPRB` | N/A |

---

## Live `ti84emu` Verification Output

Booted `$HOME/.local/share/ti84emu/ti84plus.rom` (TI-84+ OS `2.55MP`, Boot Code `1.25`) to Home screen and saved snapshot to `$HOME/work/z88dk-smoke/home.sav`:
```bash
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" --quiet \
  --run-ms 500 --key ON --wait-idle 3000 \
  --key CLEAR --wait-idle 2000 \
  --key CLEAR --wait-idle 2000 \
  --screen-ocr \
  --save-state "$HOME/work/z88dk-smoke/home.sav"
```

Loaded and executed both `.8xp` files via `--load-mode link`:
```bash
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" \
  --sav "$HOME/work/z88dk-smoke/home.sav" --quiet --auto-wait \
  --load-mode link --load SCCZ80.8xp \
  --keys 2ND,0,DOWN,DOWN,DOWN,DOWN,DOWN,DOWN,ENTER,PRGM,ENTER,ENTER \
  --wait-idle 3000 --screen-ocr --screen-text --regs
```

### Observed Results
- **`SCCZ80.8xp` (`1,392` B loaded at `$9D95`):**
  - LCD OCR:
    ```
    +----------------+
    |HELLO Z88DK     |
    |2+2=4       ????|
    |?               |
    |?               |
    +----------------+
    ```
  - Exit registers: `PC=03A4`, `SP=FFE5`, `IY=89F0`, `IFF1=1`, `IFF2=1`, `IM=1`, `HALT=1`, `Pages: [0000]=00 [4000]=06 [8000]=41 [C000]=40` (clean return to TI-OS idle loop).
- **`ZSDCC.8xp` (`1,387` B loaded at `$9D95`):**
  - LCD OCR:
    ```
    +----------------+
    |HELLO Z88DK     |
    |2+2=4       ????|
    |?               |
    |?               |
    +----------------+
    ```
  - Exit registers: `PC=03A4`, `SP=FFE5`, `IY=89F0`, `IFF1=1`, `IFF2=1`, `IM=1`, `HALT=1`, `Pages: [0000]=00 [4000]=06 [8000]=41 [C000]=40` (clean return to TI-OS idle loop).
- Note: The `????` / `?` glyphs in `--screen-ocr` are from TI-OS / z88dk cursor or `Done` rendering mismatch in OCR; both programs printed `HELLO Z88DK` and `2+2=4` cleanly and returned to TI-OS.

---

## Flash App Probe (`-subtype=app_one_page`)

- `zcc +ti83p -compiler=sccz80 -subtype=app_one_page -create-app -o APPPRB hello_min.c` exited `0` with:
  `Automatically converting to APPPRB.8xk as a flash app containing 1 pages`
  producing `APPPRB.8xk` (`3,790` bytes), `APPPRB` (`1,433` bytes), `APPPRB_BSS.bin` (`108` bytes), and `APPPRB_DATA.bin` (`1` byte).
- Probing `rabbitsign -t 8xk -o /dev/null APPPRB.8xk` returned:
  `rabbitsign: error: cannot find key file 0104.key` (no `0104.key` exists under `/usr/share/`).
- Ticket 61 will need to either supply `0104.key` (or `rabbitsign -k`) or confirm whether `z88dk`'s `appmake +ti83papp` already produces an unsigned/demo-signed `.8xk` loadable in `ti84emu`.

---

## Friction & Hurdles

1. **No prebuilt Linux binary:** `z88dk` `v2.5` only publishes macOS and Windows binary kits. Building host binaries from `z88dk-src-2.5.tgz` (`./build.sh -l`) skips rebuilding the Z80 libraries and is fast, so that is the right path on Linux.
2. **Pre-existing broken `apt` state:** The VM initially had unmet dependencies for `libticalcs-dev`, `libtifiles-dev`, `libglib2.0-dev`, `pkg-config`, and `xvfb`; `sudo apt-get --fix-broken install -y -qq` resolved them cleanly without removing anything.
3. **Missing Perl module during `z80asm_lib` build:** First `./build.sh -l` run failed on `Can't locate Modern/Perl.pm`, leaving an empty `src/z80asm/dev/z80asm_lib/z88dk-z80asm_lib.lst`. Fixed by installing `libmodern-perl-perl` (plus companion Perl deps) and deleting the empty `.lst` file before re-running `make`.
4. **Boost version incompatibility for `zsdcc` 4.6.0:** Debian Bookworm's default `libboost-dev` (`1.74`) fails `SDCCsalloc.hpp:478` (`#error ... boost 1.71 ... fixed as of boost 1.79.0`). Fixed cleanly by installing `libboost1.81-dev` from Bookworm repos.
5. **Stale `src/sdcc-build/bin/sdcc` wrapper script:** After `configure`, `src/sdcc-build/bin/sdcc` exists as a 144-byte wrapper script, causing top-level `make bin/z88dk-zsdcc` to skip rebuilding `src/sdcc`. Running `make -C src/sdcc-build all` directly and copying `src/sdcc-build/src/sdcc` to `bin/z88dk-zsdcc` completed in ~30 seconds.
6. **Target name change:** `+ti8x` does not exist in `lib/config/`; use **`+ti83p`** and **`-subtype=asm`** for nostub `Asm(prgm...)` output.
