# RunIndicOff

Turns off run indicator.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | indicRun, (IY+indicFlags) = 0
    --- Others:      | None
Registers destroyed: | Flag register

### Example

```asm
B_CALL        RunIndicOff
```
