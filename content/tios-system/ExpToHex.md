# ExpToHex

Converts absolute value of one-byte. Exponent (in HL) to hexadecimal.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | (HL) = exponent to convert
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | (HL) = absolute value of exponent
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | A

This converts the floating point exponent value from the offset type
(e.g., 7Fh = 10^-1, 80h = 10^0, 81h = 10^1,...) to a value of 0...n. It treats
positive and negative exponents the same:
e.g., 80h = 0
81h = 1
82h = 2
7Fh = 1
7Eh = 2
See [`OP1ExpToDec`](OP1ExpToDec) for another exponent conversion routine.

### Example

```asm
LD     HL,Exponent
LD     (HL),7Eh
B_CALL ExpToHex        ; change (HL) from FEh > 02h.
```
