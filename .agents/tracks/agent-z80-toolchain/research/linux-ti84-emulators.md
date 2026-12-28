# Linux TI-84+ (Monochrome Z80) Emulators for Headless AI Agent Testing

## Executive Summary

**No monochrome TI-84+ emulator ships an out-of-the-box, agent-ready headless CLI debugger on Linux today.** (The closest thing is **CEmu**, which has a headless stdin/stdout runner and Lua scripting — but CEmu is **eZ80 / TI-84+ CE only** and cannot run monochrome Z80 TI-84+ software.)

**Recommended path: Build a thin headless Linux CLI wrapper around TilEm2's C core (`libtilemcore`).**

- **Why TilEm2 (`libtilemcore`) wins:** It models monochrome TI-84+ Z80 hardware very accurately, separates its C core (`emu/`, **GNU LGPL v2.1+**) cleanly from the GTK+ GUI, is already packaged in Debian/Ubuntu, and is proven to run headlessly for real TI-84+ OS v2.55MP research (`siraben/ti84p-re`).
- **Runner-up / fallback:** **WabbitEmu's C core** (`sputt/wabbitemu`, **MIT license**) is also separable from Win32 (proven by the `numero` libretro port) and includes **BootFree** support for building a ROM from a `.8xu` OS file — but its upstream core has not been updated in ~11 years and its Linux port (`wxWabbitemu`) is an unmaintained wxWidgets GUI.
- **Fastest throwaway prototype:** **N84** (`FerdinandoPH/n84`, **GPL-3.0**) already includes a tiny headless Linux binary (`n84-host`) that boots a TI-84+ ROM, sends timed keypresses (`T:KEY`), and saves `.ppm` screenshots. It is alpha software without a register/breakpoint debugger yet, but it is a great reference for how small a C CLI harness can be.
- **Important correction on `textShadow`:** Ticket 28 / the research prompt mentioned `$86E8`, but on the TI-83+/TI-84+ the homescreen text buffer **`textShadow` is at `$8508`** (128 bytes: 16 columns × 8 rows, ending at `$8587`). Confirm against `ti83plus.inc` before coding the wrapper.

### Action Steps

1. **Choose your ROM source first.** Obtain a legal 1 MB TI-84+ (or 2 MB TI-84+ SE) full ROM dump (OS v2.55MP + boot page), **or** pair an official TI `.8xu` OS upgrade file with **BootFree** (note the minor boot-page differences below).
2. **Install Ubuntu build dependencies** for `libtilemcore` (no GTK needed for a headless wrapper):
   ```bash
   sudo apt-get update && sudo apt-get install -y \
     build-essential libglib2.0-dev libticonv-dev libtifiles-dev libticalcs-dev
   ```
3. **Create a thin C CLI harness** (estimated **2–4 days** for MVP, **1–2 weeks** for polished JSON/stdin-stdout agent protocol) linking against TilEm2's `emu/` (`libtilemcore.a`) and `libticalcs` (for loading `.8xp`/`.8xk` files).
   - **Watch out for endianness:** If you write your own `config.h`, use `#undef WORDS_BIGENDIAN` (not `#define WORDS_BIGENDIAN 0`), because `emu/tilem.h` checks `#ifdef WORDS_BIGENDIAN`.
4. **Implement the 6 agent commands** in the harness:
   - `load-rom` / `load-state` / `save-state`
   - `send-file <.8xp|.8xk>` (via `libticalcs` or TilEm's link interface)
   - `press <key>` / `release <key>` / `hold <key> <frames>` (hardware matrix port `$01` + `ON`, supporting multi-key chords)
   - `run` / `step` / `bp-add` (stop on PC/memory breakpoint or frame count)
   - `screen --ascii` (read 128 bytes from `textShadow` at `$8508` into a 16×8 grid) and `screen --png/--pbm` (dump 96×64 monochrome LCD)
   - `regs` (print `AF, BC, DE, HL, IX, IY, SP, PC`, flags, shadow registers), `mem-read`, and `search-pages` (scan all Flash ROM and RAM pages for bytes/patterns/hooks).

---

## Key Hardware & File Facts (Read Before Building)

- **Monochrome Z80 vs. CE (eZ80):** This repo focuses on the **monochrome TI-84+** (Zilog **Z80** CPU, 96×64 1-bit LCD, 1 MB Flash / 64 pages on TI-84+ or 2 MB on TI-84+ SE). The **TI-84+ CE** uses an **eZ80** CPU and a 320×240 color LCD. Emulators for one **cannot** run machine code or OS ROMs from the other ([Emulation General Wiki](https://emulation.gametechwiki.com/index.php/Calculator_emulators)).
- **`.8xu` OS upgrade vs. full `.rom` dump:** A `.8xu` file only holds the OS Flash pages — it does **not** include the protected boot code page (page `0x3F` on TI-84+). To boot an emulator, you need either:
  1. A **full dumped `.rom` image** (OS + retail boot page, e.g., dumped from your own calculator via TiLP), **or**
  2. **`.8xu` + BootFree** (open-source replacement boot code, used by WabbitEmu's setup wizard). BootFree works for most programs, though retail `0x8xxx` boot bcalls on page `0x3F` and USB boot routines on page `0x2F` behave differently than a physical retail dump ([siraben/ti84p-re](https://github.com/siraben/ti84p-re)).
- **`textShadow` address:** On TI-83+ / TI-84+, **`textShadow` lives at `$8508`** (128 bytes = 8 rows × 16 columns, ending at `$8587`), **not `$86E8`** ([Z80 Heaven — Free RAM](https://z80-heaven.wikidot.com/free-ram)).
- **Hardware keypad (port `$01`):** Pressing a calculator button flips bits in an 8×7 key matrix read through Z80 I/O port `$01` (with `ON` wired separately via interrupt/status bits). Many games and assembly tools poll port `$01` directly instead of calling TI-OS `GetKey`/`GetCSC`, and some expect a key to be **held across multiple frames** or **two keys held at once** (chords).

---

## Candidate Comparison Table

Grading key:
- **Yes** — Supported in the core/tool today (may need a thin CLI wrapper to expose to agents).
- **Partial** — Works with caveats, extra patching, or incomplete hardware accuracy.
- **No** — Missing, broken, closed-source, or wrong CPU architecture.

| Candidate | Target CPU | License & Maintenance | 1. Load TI-84+ OS v2.55MP (`.rom` / `.8xu`) | 2. Load & Run `.8xp` / `.8xk` Headlessly | 3. Screen Capture (16×8 ASCII + 96×64 Image) | 4. RAM & Z80 Registers / Breakpoints | 5. Search All Flash & RAM Pages | 6. Programmatic Keypad (`GetKey` + Port `$01`, Hold/Chords) | Overall Fit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **TilEm2 (`libtilemcore`)** | Z80 (TI-73–86, incl. **TI-84+**) | Core `emu/`: **LGPL v2.1+**; GUI: **GPL-3.0**. Packaged in Debian/Ubuntu (`tilem 2.0-5`/`2.0-6`). | **Yes** — Full `.rom` dump natively. Needs BootFree/pre-built ROM for `.8xu`-only. | **Yes** (with wrapper) — Uses `libticalcs` to send `.8xp`/`.8xk`; proven headless in `ti84p-re`. | **Yes** (with wrapper) — Direct RAM read at `$8508` + LCD framebuffer dump. | **Yes** (with wrapper) — Full Z80 regs, breakpoints, stepping, memory access in core. | **Yes** (with wrapper) — Direct access to full Flash & RAM backing arrays. | **Yes** (with wrapper) — Hardware matrix key-down/key-up + `ON` modeled in core. | **Best Choice** |
| **WabbitEmu (`core/`)** | Z80 (TI-73–86, incl. **TI-84+**) | **MIT**. Official repo `sputt/wabbitemu` (~11 yrs since core commits). | **Yes** — Full `.rom` or `.8xu` + **BootFree** built in. | **Partial** — Core supports sendfile, but no maintained Linux CLI; requires stripping Win32 deps. | **Yes** (with wrapper) — RAM + LCD buffer accessible in C core. | **Yes** (with wrapper) — Core tracks regs, breakpoints, memory. | **Yes** (with wrapper) — Direct access to Flash & RAM page structs. | **Yes** (with wrapper) — Hardware keypad matrix & `ON` modeled in core. | **Strong Fallback** |
| **wxWabbitemu** | Z80 (**TI-84+**) | WabbitEmu fork (wxWidgets). Stale (~6–10 yrs old). | **Yes** (GUI only) | **No** — Desktop wxWidgets GUI, not headless CLI. | **No** (GUI screenshot only) | **No** (GUI debugger only) | **No** | **No** (interactive GUI only) | Poor (use core instead) |
| **N84 (`n84-host`)** | Z80 (**TI-84+**) + eZ80 (CE) | **GPL-3.0**. Active v0.1.1-alpha (commits last month). | **Partial** — Full `.rom` only (alpha; tested on 3 ROMs, no `.8xu`/BootFree). | **Partial** — Parses `.8x?` files; `n84-host` runs headless with timed `T:KEY` events. | **Partial** — Outputs `.ppm` 96×64 image; ASCII `$8508` dump needs minor patch. | **No** (no breakpoint/register CLI documented yet) | **No** (needs custom code) | **Partial** — Timed `T:KEY` events exist; hold/multi-key chords need small patch. | Good Prototype Ref |
| **KnightOS `z80e`** | Z80 (KnightOS focus) | **MIT**. Active (commit 6 mos ago). | **Partial** — Built for KnightOS; README warns *"It's not done yet."* | **No** — Not built/verified for full TI-OS v2.55MP `.8xp`/`.8xk` workflows. | **Partial** — Has terminal/curses/SDL frontends; Emscripten JS build exists. | **Yes** — Built-in GDB-like CLI debugger & curses debugger. | **Partial** — C core exposes memory/Flash arrays. | **Partial** — Keypad state exists, but TI-OS fidelity is weaker than TilEm2. | Weak for TI-OS |
| **MAME (`ti84p`)** | Z80 (`ti85.cpp`) | GPL/BSD-style (MAME). Active overall. | **No** — `ti83p`, `ti83pse`, `ti84p`, `ti84pse` marked **`NOT_WORKING`**. | **No** (blocked by `NOT_WORKING` driver) | N/A (would work via Lua if driver worked) | N/A (strong Lua debugger, unusable driver) | N/A | N/A | **Ruled Out** |
| **jsTIfied** | Z80 (**TI-84+**) | **Closed source** (Cemetech web app). | **Yes** (browser only) | **No** — Minified browser JS tied to DOM; no official Node.js/CLI API. | **No** (no headless API) | **No** | **No** | **No** | **Ruled Out** |
| **CEmu** | **eZ80 ONLY** (TI-84+ CE) | **GPL-3.0**. Active. | **No** — Wrong CPU (eZ80) and LCD (color). | **No** | **No** | **No** (great for CE, useless for Z80) | **No** | **No** | **Wrong Platform** |
| **VirtualTI / PindurTI** | Z80 (legacy) | Legacy Windows/Delphi tools (abandoned 2000s). | N/A on Linux | **No** — Windows-only legacy GUIs, no Linux port. | **No** | **No** | **No** | **No** | **Ruled Out** |

---

## Detailed Evaluation by Candidate

### 1. TilEm2 / `libtilemcore` (Recommended)

- **Source repos:** Upstream at [SourceForge (`tilem`)](https://sourceforge.net/projects/tilem/); GitHub SVN mirror at [SeSamSeg/TilEm](https://github.com/labsin/TilEm) (also mirrored under `labsin/TilEm`). Packaged in Debian/Ubuntu as `tilem` (`2.0-5` / `2.0-6`, [Debian Packages](https://packages.debian.org/search?suite=default&section=all&arch=any&searchon=all&keywords=calculator)).
- **License:** **`libtilemcore` (`emu/`) is GNU LGPL v2.1 or later** (© 2009–2011 Benjamin Moody and the TilEm authors). The GTK+ frontend (`gui/`) and `TilEm-Qml` are **GNU GPL v3.0** ([JimKnopfIoT/TilEm-Qml-SailfishOS](https://github.com/JimKnopfIoT/TilEm-Qml-SailfishOS)).
- **Why it fits AI agents best:**
  - **Clean C core separation:** `emu/` compiles into `libtilemcore.a` with no GTK dependency. Other projects (like `TilEm-Qml-SailfishOS`) already link `libtilemcore` into non-GTK frontends.
  - **Proven for headless TI-84+ OS v2.55MP work:** The active reverse-engineering project [siraben/ti84p-re](https://github.com/siraben/ti84p-re) explicitly runs the TI-84+ OS v2.55MP ROM under **headless TilEm** with macro scripts (`tools/{probes,macros}/`) to collect dynamic traces.
  - **Hardware accuracy:** Models TI-73 through TI-86 (including TI-84+ and TI-84+ SE), Flash/RAM banking, LCD, timers, interrupts, link port, and the hardware keypad matrix (port `$01` + `ON`).
  - **File loading:** Uses `libticalcs` (`libticalcs-dev`, `libtifiles-dev`, `libticonv-dev`) to send `.8xp`, `.8xk`, `.8xv`, and `.8xg` files into the emulated calculator.
- **Caveats / watch-outs:**
  - The stock GTK+ `tilem2` binary is **not** a headless agent debugger. You still need to write a thin C CLI wrapper around `libtilemcore.a`.
  - TilEm's built-in macro parser is rough — Debian's `tilem 2.0-6` [TODO file](https://sources.debian.org/src/tilem/2.0-6/TODO) still lists *"Rewrite macro (parser and tokens)"*. Do not rely on the GUI macro file format; call `libtilemcore`'s keypad functions directly from your C wrapper.
  - **Endianness build trap:** `emu/tilem.h` checks `#ifdef WORDS_BIGENDIAN` (not `#if WORDS_BIGENDIAN`). If you write a custom `config.h` with `#define WORDS_BIGENDIAN 0`, it compiles the **big-endian** register layout on x86_64/ARM64 and breaks `IN`/`OUT` port instructions. Always `#undef WORDS_BIGENDIAN` on little-endian Linux ([JimKnopfIoT/TilEm-Qml-SailfishOS](https://github.com/JimKnopfIoT/TilEm-Qml-SailfishOS)).
- **Ubuntu build dependencies (headless core + file transfer):**
  ```bash
  sudo apt-get install -y build-essential autoconf automake libtool pkg-config \
    libglib2.0-dev libticonv-dev libtifiles-dev libticalcs-dev
  ```
- **Estimated effort:** **2–4 days** for a working CLI MVP (boot ROM, load `.8xp`/`.8xk`, press/release/hold keys, dump `$8508` ASCII + 96×64 PBM/PNG, print regs, search Flash/RAM pages); **1–2 weeks** for a clean JSON-RPC / stdin-stdout daemon with breakpoints and watchpoints.

### 2. WabbitEmu (`sputt/wabbitemu`) & `wxWabbitemu`

- **Source repos:** [sputt/wabbitemu](https://github.com/sputt/wabbitemu) (official repo), [alberthdev/wxwabbitemu](https://github.com/alberthdev/wxwabbitemu) (Linux wxWidgets port), and [nbarkhina/numero](https://github.com/nbarkhina/numero) (libretro core port based on WabbitEmu).
- **License:** **MIT** for `sputt/wabbitemu` (`LICENSE.txt`). (`numero`'s libretro wrapper metadata lists `GPLv2` in [libretro-super `numero_libretro.info`](https://github.com/libretro/libretro-super/blob/master/dist/info/numero_libretro.info).)
- **Linux & headless feasibility:**
  - `wxWabbitemu` builds on Linux using `build-essential libwxgtk3.0-dev` (originally targeting wxWidgets 2.8/3.0), but it is an **unmaintained desktop GUI** (last `build` commit ~10 years ago, `CMakeLists.txt` ~6 years ago) and is not headless.
  - Extracting WabbitEmu's C core (`core/`, `hardware/`, `interface/`, `utilities/`) **is feasible** — `numero` already proved it can compile on Linux without Win32 UI.
  - **Big perk:** WabbitEmu's repo includes **BootFree** support (updated for Flash unlocks) so it can assemble a bootable ROM image from a TI `.8xu` OS upgrade file without needing a physical calculator's boot page.
- **Why it is #2 instead of #1:** The core files in `sputt/wabbitemu` haven't seen commits in ~11 years, there are no active Debian/Ubuntu packages, and separating Win32/COM leftovers (`CalcAddress.rgs`, `stdafx.h`, `debugger/`) takes more cleanup than linking TilEm2's `libtilemcore.a`.

### 3. N84 (`FerdinandoPH/n84`) — New Alpha Project Worth Watching

- **Source repo:** [FerdinandoPH/n84](https://github.com/FerdinandoPH/n84) (**GPL-3.0**, v0.1.1-alpha, active commits last month).
- **What it is:** A C emulator for TI-83/84+ (Z80) and TI-84+ CE (eZ80) primarily targeting TI-Nspire CX II (Ndless), written with AI assistance (references TilEm and WikiTI for its TI-83+/84+ hardware layer).
- **Cool Linux headless tool:** `make host` builds `build/host/n84-host` with only `gcc` and `make`:
  ```bash
  build/host/n84-host ROM SECONDS [-o shot.ppm] [-s STATE] [-l STATE] [-t] [T:KEY ...]
  ```
  It boots a full `.rom`, triggers timed keypresses (like `5.0:ENTER`), saves/loads states, and outputs 96×64 `.ppm` screenshots (`6.0:shot=step.ppm`).
- **Why not #1 yet:** Alpha maturity (tested on only three ROMs), requires a full dumped `.rom`, and does not document an interactive breakpoint/register/memory-search CLI. Great as a **minimal reference** or quick smoke-test runner.

### 4. KnightOS `z80e`

- **Source repo:** [KnightOS/z80e](https://github.com/KnightOS/z80e) (**MIT**, actively maintained — commit `00b5973` 6 months ago).
- **Strengths:** Clean, ultra-portable C library (`libz80e`), built-in **GDB-like CLI debugger**, curses debugger, optional SDL2 frontend, and Emscripten build for Node.js (`emconfigure cmake . && make`).
- **Limitations:** Requires `scas` built with `libscas` (`SCAS_LIBRARY=1`). More importantly, the README warns: *"A z80 emulator designed for debugging the KnightOS kernel. It emulates Texas Instruments calculators and is not recommended for general-purpose z80 debugging. It's not done yet."* It is not the safest choice for full TI-OS v2.55MP fidelity, `.8xp`/`.8xk` installation, and subtle hardware quirks.

### 5. MAME (`ti84p` / `ti83p`)

- **Source:** [mamedev/mame `src/mame/ti/ti85.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/ti/ti85.cpp).
- **Why it is ruled out:** Although MAME has a great [Lua scripting & debugger interface](https://docs.mamedev.org/luascript/ref-debugger.html), the `ti83p`, `ti83pse`, `ti84p`, and `ti84pse` machines are explicitly marked **`NOT_WORKING` / `MACHINE_NOT_WORKING`** (since MAME 0.194, and still listed on the [MAMEdev MNW Wiki](https://wiki.mamedev.org/index.php/MNW) updated September 2026). Building all of MAME for a non-working driver makes no sense.

### 6. jsTIfied

- **Source:** Cemetech web app by Christopher Mitchell ([z80.me/projects](https://z80.me/projects/)).
- **Why it is ruled out:** **Closed source** (confirmed by [artemis.sh, 2022](https://artemis.sh/2022/08/07/emulating-calculators-fast-in-js.html)). Only distributed as minified browser JS tied to DOM elements, with no Node.js package, headless API, or license allowing us to fork or redistribute it.

### 7. CEmu (Wrong Platform — eZ80 Only)

- **Source repo:** [CE-Programming/CEmu](https://github.com/CE-Programming/CEmu) (**GPL-3.0**).
- **Important distinction:** CEmu has the **exact developer UX we wish existed for monochrome Z80**: a headless stdin/stdout runner, Lua scripting, conditional breakpoints, GDB support, and memory viewers. **However, CEmu only emulates the eZ80-based TI-84 Plus CE / TI-83 Premium CE.** It cannot run monochrome Z80 TI-84+ ROMs, `.8xp` Z80 assembly programs, or `.8xk` Flash apps. (Keep it in mind only if this repo later adds automated testing for TI-84+ CE pages.)

### 8. Legacy Windows Emulators (PindurTI, VirtualTI)

- **PindurTI (PTI):** Legacy Windows-oriented emulator listed on [TI-Basic Developer](https://tibasicdev.wikidot.com/downloads); not maintained for modern Linux headless automation.
- **VirtualTI (VTI):** Legacy Windows/Delphi emulator abandoned in the 2000s (even TIGCC dropped VTI debugging in favor of TiEmu in 2006 per [tigcc.ticalc.org](http://tigcc.ticalc.org/)). No Linux port exists.

---

## How the 6 Required Capabilities Map to `libtilemcore`

When building the thin headless CLI wrapper around TilEm2's `emu/` (`libtilemcore.a`), each required capability is straightforward:

1. **Load TI-84+ OS (v2.55MP):** Load a 1 MB TI-84+ (or 2 MB TI-84+ SE) `.rom` file (or `.8xu` + BootFree assembled into a `.rom` offline).
2. **Load & execute `.8xp` / `.8xk`:** Send files over TilEm's virtual link interface using `libticalcs` (same mechanism TilEm2 GUI uses), then send scripted keypresses to launch the program/app (or load a pre-populated `.sav` state snapshot for fast test startup).
3. **Dual screen capture:**
   - **16×8 ASCII grid:** Read the 128 bytes at **`textShadow` (`$8508`–`$8587`)** from emulated RAM and map TI-84+ character codes to ASCII/UTF-8.
   - **96×64 monochrome image:** Read the LCD controller buffer directly from `libtilemcore` and write **PBM (`P4`/`P1`)**, **PNG**, or block-char ASCII (`█` / ` `). PBM takes ~10 lines of C with zero extra dependencies.
4. **RAM & Z80 CPU registers at breakpoints:** Register execution/read/write breakpoints in `libtilemcore`, run until hit or cycle limit, and dump `AF, BC, DE, HL, IX, IY, SP, PC`, `AF', BC', DE', HL'`, `I`, `R`, `IM`, `IFF1/IFF2`, flags (`S, Z, H, P/V, N, C`), and arbitrary RAM ranges.
5. **Search across all Flash & RAM pages:** Walk the emulator's flat Flash ROM buffer (64 × 16 KB pages on TI-84+, 128 × 16 KB on TI-84+ SE) and RAM buffer (8 × 16 KB pages) directly in C to find byte sequences, `bcall` tables, hooks, or strings — no banking overhead required.
6. **Programmatic hardware button / keypad input:** Expose explicit `key-down <KEY>`, `key-up <KEY>`, `tap <KEY> [hold_ms] [wait_ms]`, and multi-key chord commands wired straight into TilEm's hardware keypad matrix (port `$01`) and `ON` key line. Because this acts at the hardware layer, **both** TI-OS routines (`GetKey` / `GetCSC`) **and** direct port `$01` polling in assembly games work faithfully, including holding keys across frames and simultaneous key presses.

---

## Sources

- TilEm2 SVN mirror: [SeSamSeg/TilEm](https://github.com/labsin/TilEm)
- `libtilemcore` LGPL v2.1+ & `WORDS_BIGENDIAN` gotcha: [JimKnopfIoT/TilEm-Qml-SailfishOS](https://github.com/JimKnopfIoT/TilEm-Qml-SailfishOS)
- Debian `tilem` & `libticalcs-dev` packages: [Debian Package Search](https://packages.debian.org/search?suite=default&section=all&arch=any&searchon=all&keywords=calculator)
- TilEm 2.0-6 TODO (macro rewrite note): [Debian Sources](https://sources.debian.org/src/tilem/2.0-6/TODO)
- Headless TilEm usage on TI-84+ OS v2.55MP + BootFree notes: [siraben/ti84p-re](https://github.com/siraben/ti84p-re)
- WabbitEmu official repo (MIT): [sputt/wabbitemu](https://github.com/sputt/wabbitemu)
- wxWabbitemu Linux port: [alberthdev/wxwabbitemu](https://github.com/alberthdev/wxwabbitemu)
- Numero (WabbitEmu libretro port): [nbarkhina/numero](https://github.com/nbarkhina/numero) and [libretro-super info](https://github.com/libretro/libretro-super/blob/master/dist/info/numero_libretro.info)
- KnightOS z80e (MIT): [KnightOS/z80e](https://github.com/KnightOS/z80e)
- N84 (GPL-3.0, `n84-host`): [FerdinandoPH/n84](https://github.com/FerdinandoPH/n84)
- MAME `ti85.cpp` & `NOT_WORKING` status: [mamedev/mame `ti85.cpp`](https://github.com/mamedev/mame/blob/master/src/mame/ti/ti85.cpp), [MAMEdev MNW Wiki](https://wiki.mamedev.org/index.php/MNW), [MAME Lua Debugger Docs](https://docs.mamedev.org/luascript/ref-debugger.html)
- jsTIfied closed-source confirmation: [artemis.sh (2022)](https://artemis.sh/2022/08/07/emulating-calculators-fast-in-js.html), [Christopher Mitchell projects](https://z80.me/projects/)
- CEmu (eZ80 / TI-84+ CE only, GPL-3.0): [CE-Programming/CEmu](https://github.com/CE-Programming/CEmu)
- `textShadow` address (`$8508`): [Z80 Heaven — Free RAM](https://z80-heaven.wikidot.com/free-ram)
- Legacy emulator references: [TI-Basic Developer Downloads](https://tibasicdev.wikidot.com/downloads), [TIGCC Site](http://tigcc.ticalc.org/), [Emulation General Wiki](https://emulation.gametechwiki.com/index.php/Calculator_emulators)
