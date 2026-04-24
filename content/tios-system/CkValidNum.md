# CkValidNum

Checks for a valid number for a real or complex number in OP1/OP2.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | OP1, if real <br> OP1 and OP2, if complex
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | Err: Overflow if exponent > 100 <br> Value set to 0 if exponent < -99
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | AF, HL

This should be used before storing a real or complex to a user variable or a
system variable.
Intermediate results from the math operations can generate values outside of
the valid exponent range for the TI-83 Plus. This routine will catch those
cases.
If this is not done, then problems can occur when trying to display the invalid
numbers.
This does not need to be done after every floating-point operation. The core
math routines can handle exponents in the range or +/- 127.

### Example

After a floating-point multiply, check the result for validity before stringing to variable X. Assume OP1 and OP2 have values already.

```asm
B_CALL    FPMult        ; generate value to store to 'X'
;
B_CALL    CkValidNum    ; make sure valid exponent
;
B_CALL    StoX          ; store to 'X'
```
