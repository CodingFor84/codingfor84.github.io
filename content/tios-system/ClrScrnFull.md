# ClrScrnFull

Clears the display entirely ignoring split screen settings. If textShadow is in use clears it also.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | appTextSave, (IY + appFlags) = 1 if the textShadow is to be cleared also
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Display and possibly textShadow cleared.
Registers destroyed: | All

### Example

```asm
B_CALL        ClrScrnFull
```
