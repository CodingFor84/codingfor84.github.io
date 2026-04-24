# OP2SetA

Sets OP2 = floating-point value between 0 and 9.9.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | ACC = two digits of mantissa to set OP2 to
    --- Flags:       | None
    --- Others:      | OP2 set to floating-point value
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | A, HL

### Example

```asm
; Set OP2 = 7.6
LD           A,76h          ; mantissa digits
B_CALL       OP2SetA        ; OP2 = 7.6
```
