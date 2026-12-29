---
title: Single-Page & Multi-Page Flash Apps (.8xk) in C
---

# Single-Page & Multi-Page Flash Apps (`.8xk`) in C

When your C program outgrows the **~8,811-byte** RAM execution limit of `Asm(prgm...)`, switch to a **Flash Application (`.8xk`)**. Flash Apps run directly from ROM in **16 KiB pages** mapped into `$4000`–`$7FFF`, opening up **~480 KiB** of space on a monochrome TI-84+ (~30 pages).

Even better: `z88dk` v2.5 builds **and cryptographically signs** valid `.8xk` files automatically using `-Cz+ti83papp` — its `ti8xk.c` packager already embeds the `0104` freeware Rabin signing key, so you don't need an external `0104.key` file or `rabbitsign` step.

## `.8xp` RAM Programs vs. `.8xk` Flash Apps

Flash removes the code-size ceiling, but changes where your mutable variables live:

| Property | `.8xp` RAM Program | `.8xk` Flash App |
| --- | --- | --- |
| **Max executable size** | ~8,811 B (`Asm()` limit) | **~480 KiB** (~30 × 16 KiB pages on TI-84+) |
| **Granularity** | Byte-exact | **16 KiB per page** (minus 96-byte signature on last page) |
| **Code / `const` data** | RAM (`$9D95`+) | **Read-only Flash** (`$4000`–`$7FFF`) |
| **Mutable globals (BSS & DATA)** | RAM (`$9D95`+) | **RAM (`appBackUpScreen` `$9872`–`$9B71`, 768 B)** |
| **Extra runtime RAM / saves** | Static pool or AppVars | **AppVars (up to free User RAM, ~15–24 KiB)** |
| **Signing** | None required | **Required** (`0104` key — embedded in `z88dk-appmake +ti83papp`) |
| **Launch & exit** | `Asm(prgmNAME)` / `ret` | `APPS` menu / `B_JUMP(_jforcecmdnochar)` |
| **Grayscale (`<gray.h>`)** | Supported | Disallowed (`ti83papp_crt0.asm`) |

See [RAM vs. Flash Programs](/ti-84-asm/ram-vs-flash) and [Entering and Exiting an Application Properly](/ti-84-asm/dev-guide/entering-and-exiting) for the OS-level details.

## 1. Build a Single-Page `.8xk` Flash App

Single-page apps fit up to **16,288 bytes** (16,384 minus the 96-byte signature block). Add `#pragma string name MYAPP` in your C file to set the ≤8-character name shown in the `APPS` menu.

::: warning Use `#pragma string name`, not `#pragma output name`
`#pragma output name = MYAPP` is silently ignored by `ti83papp_crt0.asm`, leaving the default menu name `"TI83+APP"`. Always use `#pragma string name MYAPP`.
:::

Compile and sign in one command (works with both `sccz80` and `zsdcc`):

```bash
# sccz80
zcc +ti83p -subtype=app_one_page -m -create-app -o MYAPP main.c

# zsdcc (recommended for smaller code)
zcc +ti83p -compiler=sdcc -SO3 -Cs--reserve-regs-iy \
  -subtype=app_one_page -m -create-app -o MYAPP main.c
```

`z88dk`'s `ti83papp_crt0.asm` automatically:
- Emits the TI Flash App header at `$4000` (with freeware ID `0104`).
- Maps **BSS** (global and `static` variables that start at zero) and **DATA** (globals with non-zero initial values) to `appBackUpScreen` (`$9872`) and copies initial values into RAM on startup (`CRT_INITIALIZE_BSS = 1`).
- Calls `bcall(_ForceFullScreen)` and `bcall(_ClrLCDFull)`. Standard `printf()` works out of the box.
- Enables `IM 2` via `intwrap83p.asm`, then restores `IY = $89F0`, `IM 1`, `EI`, and exits via `B_JUMP(_jforcecmdnochar)` (`$4027`).

### Verified Single-Page Layout

On a test app with `const` arrays (`app_banner`, `sq_lut`) and mutable globals (`g_counter`, `s_step`):

| Compiler | Raw binary | `.8xk` size | `app_banner` (`const`, Flash) | `g_counter` (RAM) |
| --- | ---: | ---: | :--- | :--- |
| `sccz80` | 1,934 B | 5,006 B (1 page) | `$4731` | `$98DF` |
| `zsdcc` | 1,994 B | 5,152 B (1 page) | `$476C` | `$98DF` |

Both emitted `108 B` of BSS (zero-initialised globals) and `4 B` of DATA (pre-initialised globals) inside `$9872`–`$98E2`, leaving plenty of room in the 768-byte `appBackUpScreen` region. If you need more than 768 bytes of writable memory (either temporary workspace or persistent save data), see [Using AppVars for Large & Persistent Storage](/ti-84-c/ram-management-and-safety#4-using-appvars-for-large-persistent-storage).

## 2. Build a Multi-Page `.8xk` Flash App (2+ Pages)

When your app exceeds 16 KiB (for example, large `const` lookup tables, maps, or multi-module C code), split it into `app_first_page` (Page 0, includes header and `main()`) and one or more `app_sub_page` builds (Page 1+, no header, no `main()`).

On TI-84+, Flash App pages sit in **descending** ROM page order (for example, Page 0 at `0x29` and Page 1 at `0x28`). Because swapping Flash port `6` changes what is mapped at `$4000`–`$7FFF`, **the code that switches pages must run from RAM**.

::: tip Why a RAM trampoline instead of `z88dk`'s automatic banked calls?
`z88dk` v2.5's `src/appmake/ti8xk.c` has parser and pointer-arithmetic bugs in its automatic `__banked_import_` branch-table scanner on 64-bit hosts. A tiny 14-byte RAM-resident port-6 trampoline in `saveSScreen` (`$86EC`, separate from BSS at `$9872`) is completely reliable and easy to reason about.
:::

### Step 1: Write the Page 1 C File (`page1.c`)

Keep Page 1 functions self-contained and mark them `__z88dk_fastcall` so the argument and return value travel cleanly in `HL`.

```c
#include <stdint.h>

/* Example: large read-only table kept out of Page 0 */
const uint8_t big_rom_table[12288] = {
    0x11, 0x22, 0x33, 0x44, 0x55, 0x66, 0x77, 0x88
    /* ... remaining bytes zero-filled in Flash ... */
};

uint16_t page1_compute(uint16_t input) __z88dk_fastcall {
    uint16_t sum = input * 3;
    for (uint8_t i = 0; i < 8; i++) {
        sum += big_rom_table[i];
    }
    return sum;
}
```

### Step 2: Build Page 1 and Read Its Function Address

```bash
zcc +ti83p -subtype=app_sub_page -m -o page1 page1.c
```

Look up `_page1_compute` in the generated `page1.map` file (in our 12 KiB table build, `page1` was `12,539` bytes with `_page1_compute = $4058` and `_big_rom_table = $40FB`).

### Step 3: Copy the 14-Byte Port-6 Trampoline to `saveSScreen` (`$86EC`)

In `page0.c`, copy this RAM-resident trampoline into `saveSScreen` (`$86EC`), which disables interrupts around the port-6 swap so `IM 2` never fires while Page 1 is mapped:

```c
#pragma string name MPAPP2
#include <stdint.h>
#include <string.h>

#define TRAMP_ADDR ((uint8_t*)0x86EC) /* saveSScreen: separate from BSS at $9872 */

typedef uint16_t (*page1_fn_t)(uint16_t) __z88dk_fastcall;

static const uint8_t tramp_code[] = {
    0xF3,                                           /* di */
    0xDB, 0x06,                                     /* in a, (6)       ; read Page 0 */
    0xF5,                                           /* push af */
    0x3D,                                           /* dec a           ; Page 1 = Page 0 - 1 */
    0xD3, 0x06,                                     /* out (6), a      ; map Page 1 at $4000 */
    0xCD, PAGE1_FN_ADDR & 0xFF, PAGE1_FN_ADDR >> 8, /* call _page1_compute */
    0xF1,                                           /* pop af */
    0xD3, 0x06,                                     /* out (6), a      ; restore Page 0 */
    0xFB,                                           /* ei */
    0xC9                                            /* ret */
};

static uint16_t call_page1(uint16_t arg) {
    page1_fn_t fn = (page1_fn_t)TRAMP_ADDR;
    return fn(arg);
}

/* Inside main(), before calling call_page1(100):
 * memcpy(TRAMP_ADDR, tramp_code, sizeof(tramp_code));
 * uint16_t result = call_page1(100); // returns 912 (612 + 300)
 */
```

### Step 4: Build Page 0 and Combine into a Signed `.8xk`

Pass the exact address of `_page1_compute` from `page1.map`, then join and sign both pages with `z88dk-appmake +ti83papp`:

```bash
# Build Page 0 pointing the trampoline at _page1_compute
zcc +ti83p -subtype=app_first_page -m -DPAGE1_FN_ADDR=0x4058 \
  -pragma-define:MULTI_PAGE_CALLS=4 -o page0 page0.c

# Combine and sign into a 2-page .8xk (embeds the 0104 freeware key)
z88dk-appmake +ti83papp -j -p page0,page1 -o mpapp2.8xk
```

In our verified build, `page0` was `1,980` bytes, `page1` was `12,539` bytes, and `mpapp2.8xk` came out to `69,952` bytes (2 pages). Running `MPAPP2` from the `APPS` menu displayed `RES=912` / `EXP=912` and exited cleanly back to the homescreen (`IM=1`, `IY=89F0`, `SP=FFE5`, `PC=03A4`).

::: info Multi-page scaling note
Remember that `appBackUpScreen` (`$9872`) holds your Page 0 BSS and `saveSScreen` (`$86EC`) holds your trampoline. If Page 1 needs mutable state, pass pointers to Page 0 globals (or allocate scratch memory elsewhere in safe RAM) rather than declaring writable globals in `page1.c`.
:::

Want TI-BASIC programs to call routines inside your Flash App? See [Writing a Flash App That Intercepts `OpenLib(` and `ExecLib`](/ti-84-asm/writing-execlib-flash-apps) (covers the `$4087` special header, `$9B80` hook, and alternatives) and the TI-BASIC caller guide [Calling Flash App Libraries with `OpenLib(` and `ExecLib`](/ti-basic/openlib-and-execlib).

For the SDK-level background on multi-page Flash Apps and signing, see [Creating a Multiple Page Application](/ti-84-asm/dev-guide/application-development-process/creating-multiple-page-application) and [Signing and Downloading](/ti-84-asm/dev-guide/application-development-process/signing-and-downloading).
