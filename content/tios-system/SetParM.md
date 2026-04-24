# SetParM

Changes from current graph mode to parametric mode.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Current flags saved with current mode. Parametric mode flags and pointer set <br> up.
Registers destroyed: | A, BC, DE, HL

### Example

```asm
B_CALL            SetParM
```
