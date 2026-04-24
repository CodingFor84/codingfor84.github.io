# RunIndicOn

Turns on run indicator.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | indicRun, (IY+indicFlags) = 1
    --- Others:      | None

### Example

```asm
B_CALL     RunIndicOn
```
