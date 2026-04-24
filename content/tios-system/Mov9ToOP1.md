# Mov9ToOP1

Copies nine-bytes of RAM/ROM to OP1.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = pointer to the nine-bytes to copy
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 contains the nine-bytes
Registers destroyed: | All but ACC

### Example

```asm
B_CALL     Mov9ToOP1
```
