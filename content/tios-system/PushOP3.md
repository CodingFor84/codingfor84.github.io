# PushOP3

This description covers three entry points that are similar. The description is given for [PushOP1](PushOP1). The inputs/outputs are the same for the other two routines replacing `OP1`/`OP2` with either `OP3`/`OP4` or `OP5`/`OP6`.

These routines will push either one or two floating-point numbers onto the FPS. It is used to either push a real or a complex value onto the FPS without knowing in advance whether a real or a complex value is being pushed onto the stack.

The sign byte of `OP1` is checked for [CplxObj](CplxObj). If it is Complex, `OP1` is pushed on to the stack and the `OP2` is pushed onto the stack. If it is not complex, the floating-point number in `OP1` is only pushed onto the stack.

See also: [PushOP1](PushOP1), [PushOP3](PushOP3), [PushOP5](PushOP5)

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | If the data type of `OP1` = [RealObj](RealObj) then `FPST` = `OP1` <br> If the data type of `OP1` = [CplxObj](CplxObj) then `FPS1` = `OP1`, <br> the real part of the complex value <br> `FPST` = `OP2`, the imaginary part of the complex value.
Registers destroyed: | ALL
RAM used:            | None

When using this routine make sure that the `OP1` is not a complex variable name. If it is it will be interpreted as a complex value causing two floating-point numbers to be pushed onto the FPS. 

See also: [PushRealO1](PushRealO1), [PushMCplxO1](PushCplxO1) and the Floating Point Stack section
