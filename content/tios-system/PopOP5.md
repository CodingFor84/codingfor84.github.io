# PopOP5

This description covers three entry points that are similar. The description is given for [PopOP1](PopOP1). The inputs/outputs are the same for the other two routines replacing `OP1`/`OP2` with either `OP3`/`OP4` or `OP5`/`OP6`.

These routines will pop either one or two floating-point numbers off of the top of the FPS. They are used to either pop a real or a complex value off of the top of the FPS without knowing in advance whether a real or a complex value is on the top of the stack.

The top entry (`FPST`) is popped into `OP1`. The sign byte of the popped value in `OP1` is checked for [CplxObj](CplxObj). If it is complex, `OP1` is moved to `OP2` and the new `FPST` is popped into `OP1`. If it is not complex, the floating-point number popped into `OP1` is left there.

See also: [PopOP1](PopOP1), [PopOP3](PopOP3), [PopOP5](PopOP5)

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | If the data type of `FPST` = [RealObj](RealObj) then `OP1` = `FPST` <br> If the data type of `FPST` = [CplxObj](CplxObj) then `OP1` = `FPS1`, <br> the real part of the complex value <br> `OP2` = `FPST`, the imaginary part of the complex value.
Registers destroyed: | ALL
RAM used:            | `OP1`/`OP2` or `OP3`/`OP4` or `OP5`/`OP6` depending on which of the routines is <br> used.

When using this routine make sure that the `FPST` entry is not a complex variable name. If it is, it will be interpreted as a complex value causing two floating-point numbers to be popped from the FPS. 

See also: [PopRealO1](PopRealO1), [PopMCplxO1](PopCplxO1), and the Floating Point Stack section
