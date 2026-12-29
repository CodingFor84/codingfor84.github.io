---
title: Getting Started with z88dk on TI-84+
---

# Getting Started with `z88dk` on TI-84+

`z88dk` is the standard C toolchain for the monochrome TI-84+ (Z80). Once it's on your `PATH` with `ZCCCFG` set, you can go from a `.c` file to a runnable `.8xp` program in one command.

## Prerequisites

- **A monochrome TI-84+ / TI-83+ emulator or calculator** (with TI-OS; these examples were run on OS `2.55MP`).
- **`z88dk` v2.5** (`v26997-37960a1a59-20261111` or compatible).
- **A shell or terminal** where you can set `PATH` and `ZCCCFG`.

## 1. Install `z88dk` and Set Environment Variables

`z88dk` publishes prebuilt binary archives for **macOS** (`z88dk-osx-2.5.zip`) and **Windows** (`z88dk-win32-2.5.zip`) on its GitHub Releases page. On **Linux x86_64**, there's no prebuilt binary archive in v2.5, so build the host binaries from the official source tarball (`z88dk-src-2.5.tgz`, which already includes the prebuilt Z80 `.lib` files).

::: details Building host binaries on Linux (from `z88dk-src-2.5.tgz`)
Install the build dependencies first. Note that `zsdcc` 4.6.0 requires Boost **1.79.0 or later** (`libboost1.81-dev` on Debian Bookworm — the default `libboost-dev` 1.74 will fail in `SDCCsalloc.hpp`).

```bash
sudo apt-get install -y bison flex m4 ragel re2c libxml2-dev libgmp-dev \
  libboost1.81-dev libmodern-perl-perl libyaml-perl libpath-tiny-perl \
  libcapture-tiny-perl libfile-slurp-perl
```

Unpack `z88dk-src-2.5.tgz` into `$HOME/.local/z88dk`, place `zsdcc_r16639_src.tar.gz` inside it, and build host binaries only (`-l` skips rebuilding the prebuilt Z80 libraries):

```bash
cd "$HOME/.local/z88dk"
BUILD_SDCC=1 BUILD_SDCC_HTTP=1 MAKEFLAGS="-j$(nproc)" ./build.sh -l
```

If top-level `make` skips `zsdcc` because of a wrapper script at `src/sdcc-build/bin/sdcc`, build `zsdcc` directly and copy it into `bin/`:

```bash
MAKEFLAGS="-j$(nproc)" make -C src/sdcc-build all
cp src/sdcc-build/src/sdcc bin/z88dk-zsdcc
```
:::

After installing, point your shell at `z88dk/bin` and `z88dk/lib/config`:

```bash
export PATH="$HOME/.local/z88dk/bin:$PATH"
export ZCCCFG="$HOME/.local/z88dk/lib/config"
```

Check that `zcc` responds:

```bash
zcc --version
```

## 2. Avoid the Two Common Target Traps

Before compiling, lock in the right target and subtype flags:

- **Use `+ti83p`, not `+ti8x`.** Older tutorials mention `+ti8x`, but `z88dk` v2.5 ships `lib/config/ti83p.cfg` (there is no `+ti8x` config file).
- **Use `-subtype=asm` for standard `Asm(prgm...)` programs.** The default subtype (`-subtype=default`) wraps your program with an **Ion** shell header instead of a plain nostub TI-OS header.
- **Keep output filenames uppercase, letters-only, and ≤8 characters.** Underscores cause `ERR:SYNTAX` in TI-OS `Asm(prgm...)`, and digits trigger a compatibility warning in `z88dk-appmake`.

## 3. Compile Your First C Program

Save this minimal test as `hello_min.c`:

```c
#include <stdio.h>

int main(void) {
    printf("HELLO Z88DK\n2+2=%d\n", 2 + 2);
    return 0;
}
```

Compile it with either of `z88dk`'s two backends:

```bash
# Fast compilation with sccz80
zcc +ti83p -compiler=sccz80 -subtype=asm -create-app -o SCCZ80 hello_min.c

# Smaller user code with zsdcc (pass -Cs--reserve-regs-iy to protect TI-OS flags)
zcc +ti83p -compiler=sdcc -SO3 -Cs--reserve-regs-iy -subtype=asm -create-app -o ZSDCC hello_min.c
```

Each command outputs both a raw binary and a packaged `.8xp` file carrying the `**TI83F*` header and the 2-byte `AsmPrgm` prefix (`$BB $6D`):

| Backend | Raw binary | Packaged `.8xp` | Run command on TI-84+ |
| --- | ---: | ---: | --- |
| `sccz80` (`-O2` default) | `1,392` B | `1,470` B (`SCCZ80.8xp`) | `Asm(prgmSCCZ80)` |
| `zsdcc` (`-SO2` default) | `1,387` B | `1,465` B (`ZSDCC.8xp`) | `Asm(prgmZSDCC)` |

Both print `HELLO Z88DK` and `2+2=4`, then return cleanly to the homescreen (`SP=FFE5`, `IY=89F0`, `IM=1`, `PC=03A4`).

::: info Want smaller programs?
Using `printf()` pulls in nearly **1 KB** of formatting code on top of the default CRT. Once you've confirmed your toolchain works, see [Code Size, Bloat Myths & Hybrid C + Assembly](/ti-84-c/size-benchmarks-and-hybrid) to drop a hello-world binary from **1,377 B** down to **307 B** using TI-OS [`PutS`](/tios-system/PutS).
:::

## 4. Run and Inspect Programs in `ti84emu`

You can test `.8xp` builds from the command line using [`ti84emu`](https://github.com/CodingFor84/ti84-tools) (`--load-mode link` sends the file via TI-OS Silent Link, then `CATALOG` → `Asm(` runs it).

First, boot your TI-84+ ROM once and save a homescreen snapshot (`home.sav`) so every test run starts instantly:

```bash
ti84emu --rom ti84plus.rom --key ON --wait-idle 5000 --key CLEAR --wait-idle 5000 --save-state home.sav
```

Remember two `ti84emu` details:
- **`2ND` is a sequential prefix key** (`2ND,0`), not a chord (`2ND+0`). `Asm(` is 6 `DOWN` presses from the top of `CATALOG`.
- **`--mem <addr>:<len>` parses `<len>` as hexadecimal.** Use `0x9872:0x20` for 32 bytes — writing `0x9872:32` dumps `0x32` (50) bytes.

```bash
ti84emu --rom ti84plus.rom \
  --sav home.sav --quiet --auto-wait \
  --load-mode link --load ZSDCC.8xp \
  --keys 2ND,0,DOWN,DOWN,DOWN,DOWN,DOWN,DOWN,ENTER,PRGM,ENTER,ENTER \
  --wait-idle 3000 --screen-ocr --screen-text --regs
```

Useful inspection flags:

| Flag | What it gives you |
| --- | --- |
| `--regs` | CPU registers (`AF`, `BC`, `DE`, `HL`, `IX`, `IY`, `SP`, `PC`, `I`, `IM`, `HALT`) and mapped memory `Pages` |
| `--mem <addr>:<hex_len>` | Hex and ASCII memory dump (example: `--mem 0x9872:0x40`) |
| `--search "<str>"` | Scans all Flash ROM and RAM pages, returning `kind`, `page`, `offset`, `phys`, and `logical` addresses |
| `--screen-ocr` | Decodes the 96×64 LCD into a 16×8 ASCII grid (helpful for menus and `ERR:SYNTAX`) |
| `--screen-text` | Dumps `textShadow` (`$8508`–`$8587`, 16×8) |
| `--screen-png <path>` | Saves a 96×64 monochrome PNG screenshot |
| `--json` | Outputs structured JSON (`{"model":..., "results":[...]}`) for scripted checks |

::: details Note on `--screen-ocr` cursor glyphs
After a `z88dk` program finishes, `--screen-ocr` may show `?` or `????` next to your output from cursor or `Done` rendering quirks. Use `--screen-png` to inspect exact pixels.
:::

## 5. Debug with a RAM Log Buffer

Printing debug messages to the 16×8 LCD scrolls away quickly and pulls in `printf()` bloat. For `.8xp` RAM programs, a tiny logger writing into `appBackUpScreen` (`$9872`, 768 bytes) survives returning to the homescreen so you can dump it after exit.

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

Run your program with `--search`, `--mem`, and `--json`, then extract the NUL-terminated text at logical address `9872` to a host `.log` file:

```bash
ti84emu --rom ti84plus.rom --sav home.sav --quiet --auto-wait \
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

*(Note: `--search "DBGLOG:"` matches both the live buffer at `$9872` and the string literal in program memory, so always filter by logical address `9872`.)*

::: warning `.8xk` Flash Apps use `$9872` for BSS
Only use `appBackUpScreen` (`$9872`) as a raw log buffer in **`.8xp` RAM programs**. In `z88dk` Flash Apps (`.8xk`), the startup code maps **BSS** (short for *Block Started by Symbol* — the RAM area holding global and `static` variables that start at zero or have no initial value) to `$9872`. See [RAM Management & Safe C Guidelines](/ti-84-c/ram-management-and-safety) for the full map.
:::

Next: compare `sccz80` and `zsdcc` in [Compilers, Alternatives & Libraries](/ti-84-c/compilers-and-libraries).
