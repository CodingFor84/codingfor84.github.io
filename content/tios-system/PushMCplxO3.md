# PushMCplxO3

[PushMCplxO1](PushMCplxO1) pushes a complex value onto the FPS (`OP1` = real part; `OP2` = imaginary part). No checks are made on the data that is put onto the stack.

PushMCplxO3 accomplishes the same task, except inputs are `OP3` and `OP4`.

See also: [PushMCplxO1](PushMCplxO1), [PushMCplxO3](PushMCplxO3)

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (`OP1`)...(`OP1`+8) and (`OP2`)...(`OP2`+8) contain 18 bytes of data to be pushed. <br> `FPS1` = 9 bytes from `OP1` <br> `FPST` = 9 bytes from `OP2`
Registers destroyed: | ALL

Memory error if not enough free RAM. 

See also: [PushRealO1](PushRealO1), [PushOP1](PushOP1) and the Floating Point Stack section
