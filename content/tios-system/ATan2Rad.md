# ATan2Rad

Returns the angle portion of a complex number in rectangular form -- forced to return the angle in radians no matter what the current system angle settings are.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = imaginary part of complex number, floating-point number <br> OP2 = real part of complex number, floating-point number
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP1 = the angle portion of the polar form of the input rectangular complex <br> number.
Registers destroyed: | All
RAM used:            | OP1 – OP5
