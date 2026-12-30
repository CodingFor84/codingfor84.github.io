---
title: RAM Assembly Programs vs. Flash Applications
---

# RAM Assembly Programs vs. Flash Applications

On the monochrome TI-84+ (and TI-83+), machine-code programs run in one of two formats: a **RAM assembly program** (`.8xp`) or a **Flash Application** (`.8xk`). Pick the right format up front because their start addresses, size limits, write rules, and exit calls are different. *(Targeting a colour TI-84 Plus CE? See the [Models & TI-84+ CE Guide](/models-and-ce) for how the eZ80 differs.)*

## Quick Comparison

| Property | RAM Assembly Program (`.8xp`) | Flash Application (`.8xk`) |
| --- | --- | --- |
| **Where code runs** | User RAM, copied to `userMem` (`$9D95`) | Flash ROM bank mapped at `$4000`–`$7FFF` |
| **Logical origin (`.org`)** | `.org userMem - 2` (`$9D93`) before the `BB 6D` token, so code starts at **`$9D95`** | **`$4000`** (entry code typically at `$4080` after the header) |
| **Header / prefix** | 2-byte TI-OS token `BB 6D` (`t2ByteTok`, `tAsmCmp`) inside a `**TI83F*` `.8xp` file | TI Flash App header (name, page count, key ID, signature) in a `.8xk` file |
| **Code size limit** | **~8,811 bytes** execution limit via `Asm(prgm...)` (without a shell) | **16 KB per Flash page** (~480 KB / ~30 pages on TI-84+, ~1.5 MB / ~94–96 pages on TI-84+ SE, 10 pages / 160 KB on TI-83+) |
| **Storage granularity** | Exact program byte size in User RAM | Always allocated in **whole 16 KB pages** (a 40-byte app still uses 16 KB) |
| **Self-modifying code / write-back** | **Allowed.** RAM is read/write. Changes stay until OS overwrites or clears RAM (unless archived). | **Not allowed.** Flash ROM is read-only during execution. Put mutable data in RAM or an AppVar. |
| **Cryptographic signing** | None needed | Required for real hardware / OS load (sign with **`spasm-ng`** built-in `0104` key, `z88dk-appmake +ti83papp`, or upstream `rabbitsign`) |
| **Multi-page calls** | Not applicable (flat RAM) | Needs a **branch table** right after the header on page 0 |
| **How to exit** | **`ret`** (if the hardware stack `SP` matches entry) | **`B_JUMP JForceCmdNoChar`** (after resetting flags and `ReloadAppEntryVecs`) |
| **Launch command** | `Asm(prgmNAME)` from the homescreen (or via a shell) | `APPS` menu |

## RAM Assembly Programs (`.8xp`)

A RAM assembly program is a TI-83+/84+ program variable whose first two data bytes are `$BB, $6D` (`t2ByteTok`, `tAsmCmp`). When you run `Asm(prgmNAME)`, TI-OS copies the executable code to `userMem` (`$9D95`) and calls it.

- **Watch the 2-byte offset with `spasm-ng`:** Use `.org $9D93` (`userMem - 2`), emit `.db $BB, $6D`, and check your listing file (`-T`) to confirm the first instruction lands at **`$9D95`**. If you put `.org $9D95` before `.db $BB, $6D`, every label in your program will be off by 2 bytes.
- **Mind the ~8,811-byte limit:** Stock TI-OS blocks `Asm(prgm...)` from running code larger than roughly 8,811 bytes directly from RAM (`ERR:INVALID`). Larger programs need a shell, code splitting, or a Flash App.
- **Exit cleanly:** Leave the hardware stack (`SP`) balanced and finish with `ret`. If you used safe RAM or modified system flags (`IY`), restore any flags TI-OS expects before returning.

## Flash Applications (`.8xk`)

A Flash App lives permanently in Flash ROM and maps one 16 KB page at a time into Z80 address space `$4000`–`$7FFF`. See the SDK guide pages for details:

- [Flash ROM Structure](/ti-84-asm/dev-guide/flash-rom-structure) — 16 KB page layout on TI-83+ (512 KB, 32 pages), TI-84+ (1 MB, 64 pages, ~480 KB user archive), and TI-83+ SE / TI-84+ SE (2 MB, 128 pages, ~1.5 MB user archive).
- [Creating an Application — One-Page and Multi-Page](/ti-84-asm/dev-guide/application-development-process/hello-application) — why apps always take whole 16 KB pages shared with archived variables (up to ~30 pages on TI-84+, ~94–96 pages on TI-84+ SE, and 10 pages / 160 KB on TI-83+).
- [Creating a Multiple Page Application](/ti-84-asm/dev-guide/application-development-process/creating-multiple-page-application) — the 3-byte branch table on the first app page.
- [Signing and Downloading](/ti-84-asm/dev-guide/application-development-process/signing-and-downloading) — signing basics. On Linux, **`spasm-ng`** built with `libgmp-dev` and `libssl-dev` (default `make`, without `NO_APPSIGN=1`) signs `.8xk` files directly with the built-in `0104` freeware key; Debian/Ubuntu's `rabbitsign` `+dmca1` package strips the `0104` key files.
- [Entering and Exiting an Application Properly](/ti-84-asm/dev-guide/entering-and-exiting) — exact exit sequence:

```asm
ExitCode:
    LD      (IY+textFlags),0    ; reset text flags
    B_CALL  SetTblGraphDraw     ; only if you used the Graph Backup Buffer
    B_CALL  ReloadAppEntryVecs  ; make sure Application Loader is set
    B_JUMP  JForceCmdNoChar     ; force back to the home screen
```

::: warning Do not write to Flash code addresses
Writes to `$4000`–`$7FFF` while running a Flash App do **not** update your variables. Keep runtime state in [safe RAM](/ti-84-asm/ram-map-quick-ref) for temporary scratch data, or in an AppVar / User RAM variable if it must survive after exit.
:::

- **Flash App pages & hardware execution protection (Port `$23`):** TI-OS installs Flash Apps downward from the top free app page (`$29` on a 1 MB TI-84+, `$69` on a 2 MB TI-84+ SE / TI-83+ SE, `$15` on a 512 KB TI-83+) and sets hardware Port `$23` (the Flash no-execute upper limit) below the lowest installed app page. Tools or emulators that inject a `.8xk` directly into Flash onto an already-booted state must lower Port `$23` below the app's lowest page, or executing the app will fault as a restricted-Flash access.

## TI-84+ CE (eZ80) Differences

This page is for the **monochrome TI-84+ (Z80)**. The colour **TI-84+ CE (eZ80)** is different:

- **24-bit ADL mode:** The eZ80 uses a 24-bit address space instead of 16-bit Z80 paging.
- **Much larger RAM:** Programs run in RAM at `$D00000`-area addresses without the classic ~8,811-byte Z80 `Asm(` limit.
- **Different toolchain:** CE programs use the CE C/C++ toolchain (`cedev` / `fasmg`) rather than `spasm-ng` + `rabbitsign`.

## Related Pages

- [Agent Reference Index](/AGENT-INDEX)
- [RAM Map Quick Reference](/ti-84-asm/ram-map-quick-ref)
- [Z80 RAM Structure](/ti-84-asm/dev-guide/z80-ram-structure)
- [TI-OS System Routines](/tios-system/)
