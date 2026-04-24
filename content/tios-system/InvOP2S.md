# InvOP2S

Negates a floating-point number OP2, if OP2 = 0 then set OP2 = positive.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP2 = floating-point number, no check is made for a valid floating-point <br> number.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP2 = -(OP2), unless 0 then it is set to positive
Registers destroyed: | A

### Example

Set OP2 = -1

```asm
B_CALL       OP2Set1         ; OP2 = floating point 1
B_CALL       InvOP2S         ; OP2 = -1
```
