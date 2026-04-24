# ATan2

Returns the angle portion of a complex number in rectangular form.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | trigDeg, (IY + trigFlags) = 1 to return angle in degrees <br> = 0 to return angle in radians
    --- Others:      | OP1 = imaginary part of complex number, floating-point number <br> OP2 = real part of complex number, floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = the angle portion of the polar form of the input rectangular complex <br> number.
Registers destroyed: | All
RAM used:            | OP1 – OP5
