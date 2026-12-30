---
title: Calling Flash App Libraries from TI-BASIC with OpenLib( and ExecLib
---

# Calling Flash App Libraries with `OpenLib(` and `ExecLib`

On a monochrome TI-84+ or TI-84+ SE, **`OpenLib(`** and **`ExecLib`** are TI-BASIC commands that let a BASIC program call fast machine-code routines inside a specially built **Flash Application**.

Think of them as a controlled bridge: TI-BASIC handles the friendly prompts and math, while the Flash App does heavy work like USB communication or binary parsing.

::: warning Not for arbitrary `.8xp` programs or ordinary Flash Apps
- **`OpenLib(` and `ExecLib` only work on Flash Apps written to register TI-OS's Library Hook (`$9B80`).** A standard `z88dk` `.8xk` Flash App won't respond to `OpenLib(` unless you add library-hook support.
- **To run a standalone `.8xp` assembly program** from TI-BASIC, use `Asm(prgmNAME)` instead.
- **Calculator support:** Available on **TI-84+ and TI-84+ SE** (2-byte tokens: `$EF $11` for `OpenLib(` and `$EF $12` for `ExecLib`). Not available on the original TI-83+.
:::

## How the Two Commands Work Together

- **`OpenLib(APPNAME)`** selects an installed Flash App library by its 8-character `APPS` menu name and loads its hook into TI-OS. That library stays active for subsequent calls.
- **`ExecLib`** runs a routine inside whichever library you opened last. Because `ExecLib` itself accepts **no arguments**, libraries pass inputs *and* return outputs through the **`Ans` list**.

In the TI-BASIC program editor, both commands sit at the bottom of **`PRGM` → `CTL`**:
- `I: OpenLib(`
- `J: ExecLib`

### Only One Library Can Be Open at a Time

TI-OS keeps **a single active library slot** (`libraryHookPtr` at `$9B80`–`$9B82`). Calling `OpenLib(APP2)` immediately replaces `APP1` in that slot.

If your TI-BASIC program uses more than one Flash App library, open the right one **immediately before** calling `ExecLib`:

```8xp
:OpenLib(LIBA)
:{1,10}
:ExecLib
:Ans→L₁
:OpenLib(LIBB)
:{3,L₁(2)}
:ExecLib
```

You can also avoid repeating `OpenLib(` by wrapping each library in a small helper subprogram (see Example 3).

## Other Ways TI-BASIC Can Call Functions Inside a Flash App

`OpenLib(` + `ExecLib` is **not** the only way a TI-BASIC program can reach code inside a Flash App. Depending on calculator support and syntax, developers use four main bridges:

| Approach | Calls what? | Arguments / returns | Calculator support |
| --- | --- | --- | --- |
| **`OpenLib(` + `ExecLib`** | Flash App with `$4087` special header & Library Hook (`$9B80`) | List passed and returned in **`Ans`** | TI-84+ / SE (and CE with different eZ80 format) |
| **Parser-hook apps** (`xLib`, `Celtic III`, `Omnicalc`) | Flash App intercepting `real(`, `det(`, or `sum(` via `$9BAC` (only one slot; chaining hooks is fragile) | Inline arguments like `real(fn, a, b, ...)` | TI-83+ / TI-84+ / SE |
| **`.8xp` `Asm(` shim + `_FindApp`** | Tiny RAM assembly wrapper that locates and calls a Flash App (`$4C4E`) | Shared BASIC vars (`A`–`Z`, `Str1`, `L₁`) or `Ans` | TI-83+ / TI-84+ / SE |
| **Direct launch via `Asm(` (`_ExecuteApp`)** | Tiny `.8xp` assembly launcher calling OS routine `_ExecuteApp` (`$4C51` — not a TI-BASIC command) | N/A — normally **exits** the BASIC program | TI-83+ / TI-84+ / SE |

*(To run a standalone `.8xp` assembly or C program that isn't a Flash App at all, call `Asm(prgmNAME)` directly.)*

## Examples

The best-known monochrome TI-84+ Flash App built specifically for `OpenLib(` and `ExecLib` is **`usb8x`** (`USBDRV8X`), which drives the TI-84+ USB port from TI-BASIC.

### Example 1: Open a Library and Query Its Version

This snippet opens `USBDRV8X`, puts function code `6` (get version) into `Ans` as a one-element list, runs `ExecLib`, and combines the returned major/minor version numbers:

```8xp
:OpenLib(USBDRV8X)
:{6}
:ExecLib
:Ans(2)+.01Ans(3)
```

Notice there's no `→L₁` or variable assignment before `ExecLib` — evaluating `{6}` on its own line automatically stores the list in `Ans`, which `ExecLib` reads right away and replaces with the result list.

*(Note: on TI-84+, closing parentheses at the end of a line are optional in TI-BASIC, so you'll often see `:OpenLib(USBDRV8X` and `:{6` in community code.)*

### Example 2: Pass Function ID + Parameters and Check Status

Most library commands follow a simple convention: **element 1 is the function number**, and the remaining elements are arguments. Save `Ans` into a list variable (like `L₁`) right after `ExecLib` whenever you plan to inspect more than one field, because the next expression overwrites `Ans`:

```8xp
:OpenLib(USBDRV8X)
:{2,1}
:ExecLib
:Ans→L₁
:If L₁(1)≠0
:Then
:Disp "LIB ERROR:",L₁(1)
:Stop
:End
:Disp "OK VALUE:",L₁(2)
```

*(Here, function `2` with parameter `1` is illustrative of the multi-argument pattern: `L₁(1)` acts as a status/error code, and `L₁(2)` holds the returned value.)*

### Example 3: Wrap Calls in a Reusable Subprogram

If a larger TI-BASIC program calls the library several times, repeating `OpenLib(` and error checks clutters your main script. Put the library call inside a small helper program (for example, `prgmLIBCALL`) so the caller just passes a request list in `Ans`:

```8xp
:"prgmLIBCALL — expects request list in Ans"
:OpenLib(USBDRV8X)
:ExecLib
:Ans→L₁
:If L₁(1)<0
:Then
:ClrHome
:Disp "CALL FAILED",L₁(1)
:Stop
:End
:L₁
```

Then from your main program:

```8xp
:{6}
:prgmLIBCALL
:Disp "VER:",Ans(2)+.01Ans(3)
```

### Example 4: Guarding Against a Missing Library or Old Model

`OpenLib(` throws an error if the Flash App isn't installed or isn't a valid library. In a distributable program, check or document the requirement clearly up front (and remember that `OpenLib(` and `ExecLib` won't run at all on a classic TI-83+):

```8xp
:Disp "REQUIRES:"
:Disp "TI-84+ OR SE"
:Disp "APP: USBDRV8X"
:Pause
:OpenLib(USBDRV8X)
:{6}
:ExecLib
:Disp "USB8X",Ans(2)+.01Ans(3)
```

## Notes for C and Assembly App Authors

If you're building a monochrome TI-84+ Flash App (in Z80 assembly or [`z88dk` C](/ti-84-c/flash-apps-and-multipage)) and want TI-BASIC programs to call into it, read the full implementation guide: **[Writing a Flash App That Intercepts `OpenLib(` and `ExecLib`](/ti-84-asm/writing-execlib-flash-apps)**.

- Your Flash App needs TI-OS's **`$4087` special header** pointing to a hook routine starting with **`db $83`**, so `OpenLib(` registers it into **`libraryHookPtr` (`$9B80`)** automatically.
- Because `ExecLib` passes no inline parameters, design your API around a list passed in `Ans` (typically `{function_id, arg1, arg2, ...}`) and return a status code plus output values in a new `Ans` list.
- If you only need a small helper callable from a single TI-BASIC program, shipping a standalone `.8xp` and calling `Asm(prgmHELPER)` is usually much simpler than wiring up a full Flash App library hook.

*(Note for TI-84+ CE authors: the colour eZ80 TI-84+ CE uses a completely different Flash App header and relocation format for `ExecLib`, with flags at header offset `$00C` and a jump-table offset at `$021`.)*
