# CanAlphIns

Cancels alpha, alpha lock, and insert mode.

--|--
Category:            | Keyboard
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | textInsMode (In textFlags) and shiftALock (In shiftFlags) cleared <br> shiftAlpha (In shiftFlags) and shiftLwrAlph (In shiftFlags) may also be cleared <br> depends on flag shiftKeepAlph (In shiftFlags)
    --- Others:      | None
Registers destroyed: | None

### Example

```asm
B_CALL        CanAlphIns
```
