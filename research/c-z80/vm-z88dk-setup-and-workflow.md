# VM `z88dk` v2.5 Setup & `.8xk` Workaround

## Executive Summary & Action Steps

- **Host environment:** Linux x86_64, Debian Bookworm (`GLIBC 2.36`), `z88dk` **v2.5** (`v26997-37960a1a59-20261111`) installed in `$HOME/.local/z88dk` (1.2 GB disk footprint including `src/sdcc-build`).
- **Action steps for reproducing on a fresh VM:**
  1. Install `libboost1.81-dev` (not default 1.74) and `libmodern-perl-perl` (plus companion Perl deps) before building.
  2. Download `z88dk-src-2.5.tgz` and `zsdcc_r16639_src.tar.gz`, build host binaries with `./build.sh -l`, then finish `zsdcc` directly via `make -C src/sdcc-build all && cp src/sdcc-build/src/sdcc bin/z88dk-zsdcc`.
  3. Always invoke `zcc` with `env -u BASH_ENV` when changing directories, and use the `inject_8xk.py` workaround to test `.8xk` Flash Apps in `ti84emu` v0.2.0.

---

## Verified Tool Versions

| Tool | Version / Path |
| --- | --- |
| `zcc` | `v26997-37960a1a59-20261111` (`$HOME/.local/z88dk/bin/zcc`) |
| `z88dk-sccz80` | `26997-37960a1a59-20261111` |
| `z88dk-zsdcc` | `4.6.0 #16639 (Linux) pr3093 Dec 29 2026` |
| `z88dk-z80asm` | `26997-37960a1a59-20261111` |
| `z88dk-appmake` | `26997-37960a1a59-20261111` |
| `z88dk-80cc` | Present in `$HOME/.local/z88dk/bin/z88dk-80cc` (not tested) |
| `ti84emu` | `0.2.0` (`$HOME/.local/bin/ti84emu`) |
| `rabbitsign` | `/usr/bin/rabbitsign` (no `0104.key` or `0104.pub` installed) |

---

## Debian Bookworm Source Build Recipe

No prebuilt Linux x86_64 binary tarball is published for `z88dk` v2.5 (only `osx`, `win32`, and `src`). `z88dk-src-2.5.tgz` already ships the prebuilt Z80 `.lib` files (including `lib/clibs/ti83p_clib.lib`), so `./build.sh -l` builds only the host binaries.

```bash
# 1. System dependencies (libboost1.81-dev replaces 1.74 for zsdcc 4.6.0)
sudo apt-get --fix-broken install -y -qq
sudo apt-get install -y -qq bison flex m4 ragel re2c libxml2-dev libgmp-dev \
  libboost1.81-dev libmodern-perl-perl libyaml-perl libpath-tiny-perl \
  libcapture-tiny-perl libfile-slurp-perl

# 2. Download source tarballs
mkdir -p "$HOME/.local/z88dk-dl" "$HOME/.local/z88dk"
curl -sSL -H 'User-Agent: Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)' \
  -o "$HOME/.local/z88dk-dl/z88dk-src-2.5.tgz" \
  "https://github.com/z88dk/z88dk/releases/download/v2.5/z88dk-src-2.5.tgz"
tar -xzf "$HOME/.local/z88dk-dl/z88dk-src-2.5.tgz" -C "$HOME/.local/z88dk" --strip-components=1
rm -rf "$HOME/.local/z88dk-dl"

curl -sSL -H 'User-Agent: Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)' \
  -o "$HOME/.local/z88dk/zsdcc_r16639_src.tar.gz" \
  "http://nightly.z88dk.org/zsdcc/zsdcc_r16639_src.tar.gz"

# 3. Build host binaries (skipping Z80 libs with -l)
cd "$HOME/.local/z88dk"
BUILD_SDCC=1 BUILD_SDCC_HTTP=1 MAKEFLAGS="-j$(nproc)" env -u BASH_ENV ./build.sh -l

# 4. Work around stale src/sdcc-build/bin/sdcc wrapper script
MAKEFLAGS="-j$(nproc)" env -u BASH_ENV make -C src/sdcc-build all
cp src/sdcc-build/src/sdcc bin/z88dk-zsdcc
```

### VM Build Gotchas Encountered
- **`BASH_ENV` resets `cd`:** Always prefix commands with `env -u BASH_ENV` when running build scripts or `zcc` inside a subdirectory.
- **Missing `Modern/Perl.pm`:** Without `libmodern-perl-perl`, `z80asm_lib` fails and leaves an empty `src/z80asm/dev/z80asm_lib/z88dk-z80asm_lib.lst`; delete that empty `.lst` file before re-running `make`.
- **Boost version:** Debian Bookworm's default `libboost-dev` (1.74) fails `SDCCsalloc.hpp:478`; `libboost1.81-dev` satisfies the >= 1.79.0 requirement.
- **Stale `sdcc` wrapper:** After `configure`, `src/sdcc-build/bin/sdcc` exists as a 144-byte wrapper script, causing top-level `make bin/z88dk-zsdcc` to skip building `src/sdcc`. Running `make -C src/sdcc-build all` directly completes in ~30 seconds.

---

## Flash App Signing & `inject_8xk.py` Workaround

- **Signing:** `z88dk-appmake +ti83papp` embeds the complete `0104` freeware Rabin signing key inside `$HOME/.local/z88dk/src/appmake/ti8xk.c` lines 79–122 and signs via GMP in `siggen()`. No external `0104.key` file is needed. (`rabbitsign -c` fails locally only because `0104.pub` is missing from `/usr/share/`.)
- **`ti84emu` v0.2.0 `.8xk` limitation (`src/ti8xp.c:697–703`):**
  - Default `--load-mode ram` parses `.8xk` and returns `ok = 1` as a no-op (silently discards pages).
  - `--load-mode link` queues raw ASCII Intel HEX bytes instead of the TI-OS silent-link Flash app protocol.
- **Workaround:** Decode Intel HEX pages from the signed `.8xk` using `$HOME/work/c-exp-t61/inject_8xk.py` and write them into a **scratch copy** of `ti84plus.rom` (never modify the original ROM) starting at page **`0x29` descending** (`page0 -> 0x29`, `page1 -> 0x28`, ...).

### TI-84+ ROM Page Map (`ti84plus.rom`, 1 MiB / 64 pages)
| Pages | Contents |
| --- | --- |
| `0x00`–`0x07` | TI-OS (`2.55MP`) |
| `0x08`–`0x32` | 43 empty (`0xFF`) user Archive/App pages (OS scans apps from `0x29` descending) |
| `0x33`–`0x3D` | OS built-ins (Finance, USB, etc.) |
| `0x3E` | Certificate |
| `0x3F` | Boot code (`1.25`) |
