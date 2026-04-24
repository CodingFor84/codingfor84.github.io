# ErrNotEnoughMem

If not enough memory, memory error system will take over with message ERR: MEMORY.

--|--
Category:            | Error
Inputs:              ||
    --- Registers:   | HL = number of bytes needed.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | DE = Amount of memory requested.
    --- Flags:       | CA = 1 if not enough room.
    --- Others:      | None

### Example

```asm
B_JUMP      ErrNotEnoughMem
```
