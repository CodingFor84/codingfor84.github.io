# OP1ExpToDec

Converts absolute value of exponent to a bcd number.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 + 1 = exponent to convert
Outputs:             ||
    --- Registers:   | (HL) = OP1 + 1 = |Exp| as hex <br> A = |Exp| as bcd
    --- Flags:       | None
    --- Others:      | OP1 + 1 = |Exp| as hex
Registers destroyed: | A, BC

Overflow Error if |Exp| > 99

### Example

```asm
; Input OP1 + 1 value -> Output OP1 + 1 and A register
81h (10^1   )   ->     01h        &  01h
7Fh (10^-1 )    ->     01h        &  01h
8Dh (10^13 )    ->     0Dh        &  13h
73h (10^-13)    ->     0Dh        &  13h
```
