# ClrScrn

Clears the display. If textShadow is in use clears it also.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | `appTextSave`,(`IY` + `appFlags`) = 1 if the textShadow is to be cleared also <br> G-T and HORIZ split screen modes will affect how this routine maps the <br> coordinates specified. To avoid this turn off the split screen modes. <br> See [ForceFullScreen](ForceFullScreen). <br> `grfSplit`, (`IY` + `sGrFlags`) = 1 if horizontal split mode set <br> `vertSplit`, (`IY` + `sGrFlags`) = 1 if graph-table split mode set <br> `grfSplitOverride`, (`IY` + `sGrFlags`) = 1 to ignore split modes
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Display and possibly textShadow cleared.
Registers destroyed: | ALL

### Example

```asm
    B_CALL ClrScrn
```
