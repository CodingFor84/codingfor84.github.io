# ConvDim00

Converts floating-point number in OP1 to a two-byte value and compares that value with an input two-byte value.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | HL = two-byte test value
    --- Flags:       | None
    --- Others:      | OP1 = floating-point value, must be a positive integer < 10,000
Outputs:             ||
    --- Registers:   | If no error on the input: <br> A = LSB hex value of OP1 <br> DE = entire hex value of OP1
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

### Example

Test OP1 = positive integer < or = 400:

```asm
LD      HL,400d          ; test value
B_CALL  ConvDim00
```
