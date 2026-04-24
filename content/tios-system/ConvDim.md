# ConvDim

Converts floating-point value in OP1 to a two-byte hex value -- make sure valid matrix or vec dimension. Less than 100 is valid dimension

--|--
Category:            | List
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = FP number
Outputs:             ||
    --- Registers:   | A = LSB HEX VALUE, DE = ENTIRE HEX VALUE
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | A, BC, DE, HL, OP1

Error if negative, non-integer, or greater than 99.

### Example

```asm
B_CALL                ConvDim
```
