# ClrLCD

Clears the display.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | G-T and HORIZ split screen modes will affect how this routine maps the coordinates specified. To avoid this, turn off the split screen modes. <br> See [ForceFullScreen](ForceFullScreen). <br> `grfSplit`, `(IY + sGrFlags)` = 1 if horizontal split mode set <br> `vertSplit`, `(IY + sGrFlags)` = 1 if graph-table split mode set <br> `grfSplitOverride`, `(IY + sGrFlags)` = 1 to ignore split modes
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All
 

This routine only acts on the display, not the `textShadow`.

### Example

Clear the display using the current split settings:

```asm
B_CALL        ClrLCD
```