# InvOP1S

Negates a floating-point number OP1, if OP1 = 0 then set OP1 = positive.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = floating-point number. No check is made for a valid floating-point <br> number.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = (OP1), unless 0 then it is set to positive.
Registers destroyed: | A

### Example

Set OP1 = 1

```asm
B_CALL        OP1Set1        ; OP1 = floating point 1
B_CALL        InvOP1S        ; OP1 = -1
```
