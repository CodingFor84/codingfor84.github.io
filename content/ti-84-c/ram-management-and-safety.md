---
title: RAM Management & Safe C Guidelines
---

# RAM Management & Safe C Guidelines

Most mystery crashes in TI-84+ C programs aren't compiler bugs: they're a stack overflow, a buffer placed in RAM that `z88dk` is already using, or a clobbered `IY` register. Knowing the exact addresses `z88dk +ti83p` claims keeps your code predictable.

## 1. `z88dk +ti83p` RAM Map & Hidden Collisions

Not every region listed as "safe RAM" in general Z80 assembly guides stays free once `z88dk`'s runtime starts.

| Region | Address Range | Size | `z88dk +ti83p` Status |
| --- | --- | ---: | --- |
| `textShadow` | `$8508`–`$8587` | 128 B | Homescreen text buffer (8×16). Clobbered by normal-font TI-OS text when `appTextSave` is set. |
| `saveSScreen` | `$86EC`–`$89EB` | 768 B | Safe *during* execution (if APD is disabled). **Clobbered on exit** by TI-OS `2.55MP` (`...........Done.` at `$86EC`–`$86FB`). |
| `flags` (`IY`) | `$89F0` | — | Must stay `$89F0` for TI-OS `bcall`s. Restored by `intwrap83p.asm` ISR and `ti83p_crt0.asm` `__Exit`. |
| **`statVars`** | `$8A3A`–`$8C4C` | 531 B | **Occupied by `z88dk` IM2.** `JP IntProcStart` sits at `$8A8A`–`$8A8C`, `intcount` at `$8A8D`, and the vector table at `$8B00`–`$8C00`. |
| `plotSScreen` | `$9340`–`$963F` | 768 B | Default `z88dk` graphics buffer (`base_graphics = plotSScreen`, used by `cpygraph`). |
| **`appBackUpScreen`** | `$9872`–`$9B71` | 768 B | **Best scratch/heap/log RAM for `.8xp` programs** (survives TI-OS exit). **Occupied in Flash Apps (`.8xk`)**, where `ti83papp_crt0.asm` puts BSS (`__crt_org_bss = $9872`). |
| `userMem` | `$9D95`+ | dynamic | Program execution start (after `$BB $6D` at `$9D93`–`$9D94`). **~8,811 B** stock `Asm(` execution limit. |
| Hardware Stack (`SP`) | `~$FE66`–`$FFFF` | ~400 B | Grows downward with **no overflow guard**. TI-OS idle `SP = $FFE5`; `main()` entry `SP = $FFBF`–`$FFC1`. |

For the full system map, see [RAM Map Quick Reference](/ti-84-asm/ram-map-quick-ref) and [Safe RAM Locations](/ti-84-asm/dev-guide/safe-ram-locations).

::: danger Three silent RAM traps to avoid
1. **Never write to `statVars` (`$8A3A`–`$8C4C`)** in `z88dk +ti83p`. Writing a buffer or heap over the IM2 vector table (`$8B00`–`$8C00`) crashes on the next interrupt.
2. **Don't expect `saveSScreen` (`$86EC`) to survive exit** on TI-OS `2.55MP`: the OS writes `...........Done.` over `$86EC`–`$86FB` when your `.8xp` returns.
3. **Never use `appBackUpScreen` (`$9872`) as raw scratch in a Flash App (`.8xk`):** `z88dk` maps your global `BSS` variables there automatically.
:::

## 2. Hardware Stack Limits (`auto` vs. `static` Locals)

By default (`TAR__register_sp = -1`), `z88dk` does **not** move `SP`: your C program runs directly on TI-OS's hardware stack (`~$FE66`–`$FFFF`).

Measured live on TI-OS `2.55MP` with two nested function calls holding a 64-byte buffer:

| Measurement | `sccz80` (`-O2`) | `zsdcc` (`-SO3 --opt-code-size`) |
| --- | ---: | ---: |
| `SP` at homescreen idle | `$FFE5` (27 B used by OS) | `$FFE5` (27 B used by OS) |
| `SP` at `main()` entry | **`$FFBF`** (65 B below `$FFFF`) | **`$FFC1`** (63 B below `$FFFF`) |
| `depth1` with 64 B `auto` array | `$FF79` (**−70 B**) | `$FF7F` (**−66 B**) |
| `depth2` with 64 B `auto` array | `$FF35` (**−68 B**) | `$FF3B` (**−68 B**) |
| `depth1` with 64 B `static` array | `$FFB9` (**−6 B**) | `$FFBD` (**−4 B**) |
| `depth2` with 64 B `static` array | `$FFB5` (**−4 B**) | `$FFB9` (**−4 B**) |

Only **~335–345 bytes** remain below `main()` — and `IM 2` interrupts push `AF`, `HL`, `DE`, `BC`, `IY`, plus return address (**12+ bytes** at any moment). Keep call depth shallow, avoid recursion, and declare arrays or large structs as `static` (or place them in safe RAM) instead of `auto` locals.

*(Note: After a `.8xp` program exits, `z88dk` leaves `I = $8B` in `IM 1`. That's harmless because `IM 1` ignores `I` and always vectors to `$0038`.)*

::: details Relocating `SP` when you genuinely need a deeper stack
In `.8xp` RAM programs, you can point `SP` at the top of `appBackUpScreen` using `#pragma output REGISTER_SP = 0x9B72`. `ti83p_crt0.asm` saves TI-OS's original `SP` at startup and restores it on exit.
:::

## 3. Heap (`malloc` / `free`) Placement & Alternatives

Dynamic allocation works in `z88dk`, but each option has a clear binary-size cost (measured over the default empty `main()` floor of `395 B` / `400 B`):

| Strategy | `sccz80` raw (Δ vs. empty) | `zsdcc` raw (Δ vs. empty) | When to use |
| --- | ---: | ---: | --- |
| Empty `main()` baseline | 395 B (n/a) | 400 B (n/a) | Reference floor |
| **`static Entity pool[16];` (96 B)** | **499 B (+104 B)** | **502 B (+102 B)** | **Safest default.** Zero allocator overhead, predictable RAM usage. |
| `mallinit()` + `sbrk((void*)0x9872, 768)` | 724 B (+329 B) | 716 B (+316 B) | Dynamic sizing ≤768 B in `.8xp` RAM programs only. |
| `#pragma define CLIB_MALLOC_HEAP_SIZE = 256` | 937 B (+542 B) | 929 B (+529 B) | **Avoid.** Embeds the heap inside your `.8xp`, eating into the ~8,811 B limit. |

**Required gotcha for `mallinit()` + `sbrk()`:** Declare **`long heap;`** at global scope, or linking fails with `error: undefined symbol: _heap`.

```c
#include <stdlib.h>

long heap; /* required by z88dk classic malloc */

int main(void) {
    mallinit();
    sbrk((void*)0x9872, 768); /* appBackUpScreen: .8xp RAM programs only */

    void *buf = malloc(48);
    if (buf) {
        /* use buf */
        free(buf);
    }
    return 0;
}
```

*(Allocator note: `z88dk`'s classic `malloc` allocates **top-down** inside the `sbrk()` region with a 2-byte size header before each block. In testing, freeing a 48 B block and then requesting 40 B carved the new block from the remaining main block rather than splitting the freed node.)*

For dynamic storage **larger than 768 B**, use assembly stubs calling TI-OS `_CreateAppVar`, `_InsertMem`, and `_DelMem` to manage a temporary AppVar in User RAM (always clean it up before exiting, and don't touch `tempSwapArea` at `$82A5` while archiving variables).

## 4. Safe C Crash-Prevention Checklist

Run through this list before testing any non-trivial C build:

1. **Protect `IY = $89F0`:** Pass `-Cs--reserve-regs-iy` to `zsdcc`, and wrap inline `bcall` blocks with `push iy / ld iy, 0x89F0 / ... / pop iy`.
2. **Respect interrupt shadow registers:** `z88dk`'s `intwrap83p.asm` automatically saves and restores `IY` and shadow registers (`AF'`, `BC'`, `DE'`, `HL'`) across `IM 2` ticks. Don't disable `IM 2` handling without restoring `IM 1` and `EI` before exiting.
3. **Stay out of `statVars` (`$8A3A`–`$8C4C`):** Reserved for `z88dk`'s `IM 2` vector table and counter.
4. **Watch which regions `bcall`s overwrite:** `OP1`–`OP6` (`$8478`–`$84B9`) are overwritten by nearly all TI-OS calls; `textShadow` (`$8508`–`$8587`) is overwritten by homescreen text when `appTextSave` is set; `plotSScreen` (`$9340`–`$963F`) is overwritten by graph routines and `cpygraph`.
5. **Avoid recursion and large `auto` locals:** Only ~335–345 B of hardware stack remain at `main()` entry (minus interrupt pushes).
6. **Stay under the ~8,811 B RAM execution limit** for `.8xp` programs launched with `Asm(prgm...)` — or switch to a [Flash App (`.8xk`)](/ti-84-c/flash-apps-and-multipage).
7. **Exit cleanly:** Return from `main()` (or call `exit(0)`) so `ti83p_crt0.asm` restores `IY = $89F0`, `IM 1`, `SP`, and `EI`.

Next: break past the 8,811-byte ceiling with [Single-Page & Multi-Page Flash Apps (`.8xk`)](/ti-84-c/flash-apps-and-multipage).
