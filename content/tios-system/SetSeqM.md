# SetSeqM

Changes from current graph mode to sequence mode.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current flags saved with current mode, sequence mode flags and pointers set <br> up.
Registers destroyed: | A, BC, DE, HL

### Example

```asm
B_CALL            SetSeqM
```
