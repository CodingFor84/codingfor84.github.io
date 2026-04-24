# CheckSplitFlag

Checks if either horizontal or G-T split screen modes are active.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | `grfSplitOverride`, `(IY + sGrFlags)` = 1 to ignore split mode settings. <br> This flag is set to make system routines draw to the full screen even when in a split screen mode.
    --- Others:      | None
Outputs: ||
    --- Registers:   | None
    --- Flags:       | `Z` = 1 if no split screen mode is active <br> = 0 if a split screen mode is active
    Others:          | None
Registers destroyed: | None

### Example
```asm
B_CALL      CheckSplitFlag
```