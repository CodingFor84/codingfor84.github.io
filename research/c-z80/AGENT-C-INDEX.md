# Agent C Programming Index (Monochrome TI-84+ Z80)

## Executive Summary & Action Steps

- **Toolchain status:** `z88dk` **v2.5** (`v26997-37960a1a59-20261111`) is installed in `$HOME/.local/z88dk` with both `sccz80` and `zsdcc` (`4.6.0 #16639`) verified live in `ti84emu 0.2.0` against TI-84+ OS `2.55MP`.
- **Default build recipe:** Use `zcc +ti83p -subtype=asm -compiler=sdcc -SO3 -Cs--reserve-regs-iy -pragma-define:CRT_ENABLE_STDIO=0 -create-app` for `.8xp` RAM programs, and `-subtype=app_one_page` (or `app_first_page` + `app_sub_page` + `z88dk-appmake +ti83papp -j -p page0,page1`) for signed `.8xk` Flash Apps.
- **Action steps for agents:**
  1. Export `PATH` and `ZCCCFG` before invoking `zcc` (always wrap `cd` / commands with `env -u BASH_ENV` when needed).
  2. Read the matching public guide under `content/ti-84-c/` for language/RAM/Flash details, and the private VM docs below for Linux build and `ti84emu` automation recipes.
  3. Never touch `statVars` (`$8A3A`–`$8C4C`) in `z88dk +ti83p`, never expect `saveSScreen` (`$86EC`) to survive `.8xp` exit on OS `2.55MP`, and never treat `appBackUpScreen` (`$9872`) as raw scratch in `.8xk` Flash Apps.
  4. **Treat these guides as living docs:** whenever real TI-84+ C development surfaces a new compiler quirk, library wrapper pattern, RAM gotcha, or `ti84emu` workflow trick, refine and expand the matching page under `content/ti-84-c/` (public) or `research/c-z80/` (VM/agent-specific) so future runs benefit immediately.

---

## Documentation Map

### Public VitePress Guides (`content/ti-84-c/`)
- [C Programming on the Monochrome TI-84+](../../content/ti-84-c/index.md): Overview, C vs. ASM vs. hybrid trade-offs, and guide directory.
- [Getting Started with `z88dk`](../../content/ti-84-c/getting-started.md): Install, `+ti83p` / `-subtype=asm` gotchas, first build, `ti84emu` quick check, and RAM debug log buffer.
- [Compilers, Alternatives & Libraries](../../content/ti-84-c/compilers-and-libraries.md): `sccz80` vs. `zsdcc`, calling conventions, `IY` safety, incompatible toolchains (`CEdev`, `GCC4TI`), and library reality.
- [Code Size, Bloat Myths & Hybrid C + Assembly](../../content/ti-84-c/size-benchmarks-and-hybrid.md): `01_empty`, `02_hello`, `03_constructs` benchmarks, disassembly excerpts, and Pattern A/B hybrid templates.
- [RAM Management & Safe C Guidelines](../../content/ti-84-c/ram-management-and-safety.md): Stack limits (`~335–345 B`), `malloc`/`sbrk` overhead, `z88dk` RAM collisions, and crash-prevention checklist.
- [Single-Page & Multi-Page Flash Apps (`.8xk`)](../../content/ti-84-c/flash-apps-and-multipage.md): `app_one_page` auto-signing (`0104` key), `app_first_page` + `app_sub_page`, and the 14-byte port-6 RAM trampoline.

### Private Gemini+VM Research Docs (`research/c-z80/`)
- [VM `z88dk` Setup & `.8xk` Workaround](./vm-z88dk-setup-and-workflow.md): Debian Bookworm source build (`libboost1.81-dev`, `libmodern-perl-perl`), `$HOME/.local/z88dk` layout, `BASH_ENV` gotcha, and `inject_8xk.py`.
- [`ti84emu` Automated Debug Workflow](./ti84emu-automated-debug-workflow.md): Cold-boot `.sav` creation, `CATALOG` and `APPS` (`MATRIX`) key sequences, `--mem` hex-length gotcha, and `--search` + `--json` RAM log extraction.

### Raw Empirical Scratch Reports (`.agents/tracks/c-z80-toolchain/scratch/`)
- [01a: `z88dk` Install & Smoke Test](../../.agents/tracks/c-z80-toolchain/scratch/01a-z88dk-install-smoketest.md)
- [01b: Ecosystem & Libraries Survey](../../.agents/tracks/c-z80-toolchain/scratch/01b-ecosystem-survey.md)
- [02: Compilers, Bloat & Hybrid Benchmarks](../../.agents/tracks/c-z80-toolchain/scratch/02-compilers-bloat-and-hybrid.md)
- [03: RAM Safety & Debugging](../../.agents/tracks/c-z80-toolchain/scratch/03-ram-safety-and-debugging.md)
- [04: Flash Apps & Multi-Page C](../../.agents/tracks/c-z80-toolchain/scratch/04-flash-apps-and-multipage.md)

---

## Agent Cheat Sheet

### 1. Environment Variables
```bash
export PATH="$HOME/.local/z88dk/bin:$HOME/.local/node22/bin:$HOME/.local/bin:$PATH"
export ZCCCFG="$HOME/.local/z88dk/lib/config"
```

### 2. Verified `zcc +ti83p` Build Commands
```bash
# Lean .8xp RAM program (recommended default)
env -u BASH_ENV zcc +ti83p -subtype=asm -compiler=sdcc -SO3 -Cs--reserve-regs-iy \
  -pragma-define:CRT_ENABLE_STDIO=0 -create-app -o MYPROG main.c

# Fast iteration with sccz80
env -u BASH_ENV zcc +ti83p -subtype=asm -compiler=sccz80 \
  -pragma-define:CRT_ENABLE_STDIO=0 -create-app -o MYPROG main.c

# Single-page signed .8xk Flash App (add `#pragma string name MYAPP` in C)
env -u BASH_ENV zcc +ti83p -compiler=sdcc -SO3 -Cs--reserve-regs-iy \
  -subtype=app_one_page -m -create-app -o MYAPP main.c

# Two-page signed .8xk Flash App (with RAM port-6 trampoline in saveSScreen $86EC)
env -u BASH_ENV zcc +ti83p -subtype=app_sub_page -m -o page1 page1.c
# Read _page1_compute address from page1.map (e.g. 0x4058), then:
env -u BASH_ENV zcc +ti83p -subtype=app_first_page -m -DPAGE1_FN_ADDR=0x4058 \
  -pragma-define:MULTI_PAGE_CALLS=4 -o page0 page0.c
env -u BASH_ENV z88dk-appmake +ti83papp -j -p page0,page1 -o mpapp2.8xk
```

### 3. `z88dk +ti83p` Safe RAM Collision Table
| Region | Address | Status |
| --- | --- | --- |
| `saveSScreen` | `$86EC`–`$89EB` | Safe during run (used for multi-page trampoline); **clobbered on `.8xp` exit** by OS `2.55MP` (`Done`). |
| `flags` (`IY`) | `$89F0` | Reserved for TI-OS. Pass `-Cs--reserve-regs-iy` and wrap inline `bcall`s. |
| `statVars` | `$8A3A`–`$8C4C` | **DO NOT USE** — `z88dk` IM2 vector table (`$8B00`–`$8C00`), `JP` (`$8A8A`), `intcount` (`$8A8D`). |
| `plotSScreen` | `$9340`–`$963F` | `z88dk` graphics buffer (`base_graphics`). |
| `appBackUpScreen` | `$9872`–`$9B71` | Best scratch/heap/log RAM for `.8xp`. **DO NOT USE** as scratch in `.8xk` (BSS starts at `$9872`). |
| `userMem` | `$9D95`+ | `.8xp` execution start (`$BB $6D` at `$9D93`–`$9D94`), ~8,811 B stock `Asm()` limit. |

### 4. Quick `ti84emu` Verification Command
```bash
ti84emu --rom "$HOME/.local/share/ti84emu/ti84plus.rom" \
  --sav "$HOME/work/z88dk-smoke/home.sav" --quiet --auto-wait \
  --load-mode link --load MYPROG.8xp \
  --keys 2ND,0,DOWN,DOWN,DOWN,DOWN,DOWN,DOWN,ENTER,PRGM,ENTER,ENTER \
  --wait-idle 3000 --screen-ocr --regs
```
