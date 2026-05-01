# LnX

Returns natural log of a floating-point number in `OP1`.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` = floating-point number, must be positive
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Error if `OP1` is negative <br> Else `OP1` = Ln(`OP1`)
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP5`

A system error can be generated. See section on Error Handlers.

### Example

Compute the `Ln(OP1)`, install an error handler to avoid the system reporting the error.

```asm
    AppOnErr CatchError  ; install error handler

    B_CALL LnX           ; compute Ln(OP1)

    AppOffErr            ; remove error handler, no
                         ; error occurred

    RET

                         ; come here if LnX generated an error

CatchError:
```
