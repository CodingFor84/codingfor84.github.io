# Mov9ToOP2

Copies nine-bytes of RAM/ROM to OP2.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = pointer to the nine-bytes to copy
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP2 contains the nine-bytes
Registers destroyed: | All but ACC

### Example

```asm
B_CALL     Mov9ToOP2
```
