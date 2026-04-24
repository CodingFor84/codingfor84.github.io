# SetPolM

Changes from current graph mode to polar mode.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current flags saved with current mode, polar mode flags and pointers set up.
Registers destroyed: | A, BC, DE, HL

### Example

```asm
B_CALL           SetPolM
```
