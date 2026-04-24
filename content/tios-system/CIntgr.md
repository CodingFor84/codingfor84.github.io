# CIntgr

Executes the [`Intgr`](Intgr) function on a complex number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1/OP2 = complex result
Registers destroyed: | All
RAM used:            | OP1, OP2

Return the next integer less than or equal to, for both the real and imaginary
parts of the complex number.
See [`Intgr`](Intgr).

### Example

```asm
B_CALL       CIntgr
```
