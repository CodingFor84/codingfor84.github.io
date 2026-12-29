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

- **`OpenLib(APPNAME)`** selects an installed Flash App library by its 8-character `APPS` menu name and prepares its library hook. It stays open for subsequent calls.
- **`ExecLib`** runs a routine inside whichever library you opened last. Because `ExecLib` itself accepts **no arguments**, libraries pass inputs *and* return outputs through the **`Ans` list**.

In the TI-BASIC program editor, both commands sit at the bottom of **`PRGM` → `CTL`**:
- `I: OpenLib(`
- `J: ExecLib`

## Comparing TI-BASIC ↔ Machine-Code Bridges

Pick the right bridge before building or targeting a library:

| Approach | Calls what? | Arguments / returns | Calculator support |
| --- | --- | --- | --- |
| **`OpenLib(` + `ExecLib`** | Flash App with Library Hook (`$9B80`) | List passed and returned in **`Ans`** | TI-84+ / SE (and CE with different eZ80 format) |
| **`Asm(prgmNAME)`** | Standalone `.8xp` assembly / C program | Shared BASIC vars (`A`–`Z`, `Str1`, `L₁`), or `Ans` | TI-83+ / TI-84+ / SE |
| **Parser-hook apps** (`xLib`, `Celtic III`) | Flash App intercepting `real(` / `det(` | Arguments inside `real(fn, a, b, ...)` | TI-83+ / TI-84+ / SE |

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

If you're writing a monochrome TI-84+ Flash App (in Z80 assembly or [`z88dk` C](/ti-84-c/flash-apps-and-multipage)) and want TI-BASIC programs to call into it:

- Your Flash App must implement TI-OS's **Library Hook (`$9B80`)**, which intercepts `OpenLib(` and `ExecLib` calls.
- Because `ExecLib` passes no inline parameters, design your API around a list passed in `Ans` (typically `{function_id, arg1, arg2, ...}`) and return a status code plus output values in a new `Ans` list.
- If you only need a small helper callable from a single TI-BASIC program, shipping a standalone `.8xp` and calling `Asm(prgmHELPER)` is usually much simpler than wiring up a full Flash App library hook.

*(Note for TI-84+ CE authors: the colour eZ80 TI-84+ CE uses a completely different Flash App header and relocation format for `ExecLib`, with flags at header offset `$00C` and a jump-table offset at `$021`.)*
