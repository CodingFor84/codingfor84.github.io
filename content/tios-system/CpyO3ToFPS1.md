# CpyO3ToFPS1

This description covers a group of routines that copies a single nine-byte OP register (`OP1` - `OP6`), to an entry on the Floating Point Stack (FPS).

For example, [CpyO1ToFPS2](CpyO1ToFPS2): `OP1` is copied to (`FPS2`).

See also: [CpyO1ToFPST](CpyO1ToFPST), [CpyO1ToFPS1](CpyO1ToFPS1), [CpyO1ToFPS2](CpyO1ToFPS2), [CpyO1ToFPS3](CpyO1ToFPS3), [CpyO1ToFPS4](CpyO1ToFPS4), [CpyO1ToFPS5](CpyO1ToFPS5), [CpyO1ToFPS6](CpyO1ToFPS6), [CpyO1ToFPS7](CpyO1ToFPS7), [CpyO2ToFPST](CpyO2ToFPST), [CpyO2ToFPS1](CpyO2ToFPS1), [CpyO2ToFPS2](CpyO2ToFPS2), [CpyO2ToFPS3](CpyO2ToFPS3), [CpyO2ToFPS4](CpyO2ToFPS4), [CpyO3ToFPST](CpyO3ToFPST), [CpyO3ToFPS1](CpyO3ToFPS1), [CpyO3ToFPS2](CpyO3ToFPS2), [CpyO5ToFPS1](CpyO5ToFPS1), [CpyO5ToFPS3](CpyO5ToFPS3), [CpyO6ToFPST](CpyO6ToFPST), [CpyO6ToFPS2](CpyO6ToFPS2)

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP register = 9 bytes to copy to FPS entry <br> For example, [CpyO1ToFPS2](CpyO1ToFPS2): `OP1` = nine-bytes to copy
Outputs:             ||
    --- Registers:   | `DE` = FPS entry following the one copied to <br> For example, [CpyO1ToFPS2](CpyO1ToFPS2): `DE` = address of `FPS1` <br> `HL` = OP register + 9 <br> For example, [CpyO1ToFPS2](CpyO1ToFPS2): `HL` = `OP1` + 9
    --- Flags:       | None
    --- Others:      | OP register = copy of the nine-byte FPS entry <br> For example, [CpyTo1FPS2](CpyTo1FPS2): `OP1` = `FPS2` entry
Registers destroyed: | ALL <br> The OP register is written to.

These routines do not allocate or deallocate entries. See entry point [CpyToStack](CpyToStack). See entry point [CpyTo1FPST](CpyTo1FPST). See Floating Point Stack section of Chapter 2.
