# CSquare

Computes the square of a complex number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`/`OP2` = complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`/`OP2` = complex result
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP4`

### Example

```asm
    B_CALL CSquare
```
