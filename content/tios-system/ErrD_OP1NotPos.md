# ErrD_OP1NotPos

If OP1 is not positive, domain error system will take over with message ERR: DOMAIN.

--|--
Category:            | Error
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | A

### Example

```asm
B_JUMP      ErrD_OP1NotPos
```
