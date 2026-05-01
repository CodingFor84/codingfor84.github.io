# CMltByReal

Multiplies a complex number by a real number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`/`OP2` = complex number <br> `OP3` = floating point real number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1`/`OP2` = complex result, `OP1`/`OP2`  `OP3` <br> `OP3` = intact
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP4`

### Example

```asm
    B_CALL CMltByReal
```
