# CpyTo1FPS11

This description covers a group of routines that copies a single nine-byte entry from the Floating Point Stack (FPS), to one of the OP registers (`OP1` - `OP6`).

For example, [CpyTo1FPS2](CpyTo1FPS2): (`FPS2`) is copied to `OP1`.

See also: [CpyTo1FPST](CpyTo1FPST), [CpyTo1FPS1](CpyTo1FPS1), [CpyTo1FPS2](CpyTo1FPS2), [CpyTo1FPS3](CpyTo1FPS3), [CpyTo1FPS4](CpyTo1FPS4), [CpyTo1FPS5](CpyTo1FPS5), [CpyTo1FPS6](CpyTo1FPS6), [CpyTo1FPS7](CpyTo1FPS7), [CpyTo1FPS8](CpyTo1FPS8), [CpyTo1FPS9](CpyTo1FPS9), [CpyTo1FPS10](CpyTo1FPS10), [CpyTo1FPS11](CpyTo1FPS11), [CpyTo2FPST](CpyTo2FPST), [CpyTo2FPS1](CpyTo2FPS1), [CpyTo2FPS2](CpyTo2FPS2), [CpyTo2FPS3](CpyTo2FPS3), [CpyTo2FPS4](CpyTo2FPS4), [CpyTo2FPS5](CpyTo2FPS5), [CpyTo2FPS6](CpyTo2FPS6), [CpyTo2FPS7](CpyTo2FPS7), [CpyTo2FPS8](CpyTo2FPS8), [CpyTo3FPST](CpyTo3FPST), [CpyTo3FPS1](CpyTo3FPS1), [CpyTo3FPS2](CpyTo3FPS2), [CpyTo4FPST](CpyTo4FPST), [CpyTo5FPST](CpyTo5FPST), [CpyTo6FPST](CpyTo6FPST), [CpyTo6FPS2](CpyTo6FPS2), [CpyTo6FPS3](CpyTo6FPS3)

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = FPS entry following one copied <br> For example, [CpyTo1FPS2](CpyTo1FPS2): `HL` = address of `FPS1` <br> `DE` = OP register + 9 <br> For example, [CpyTo1FPS2](CpyTo1FPS2): `DE` = `OP1` + 9
    --- Flags:       | None
    --- Others:      | OP register = copy of the nine-byte FPS entry <br> For example, [CpyTo1FPS2](CpyTo1FPS2): `OP1` = `FPS2` entry
Registers destroyed: | All <br> The OP register is written to.

These routines do not allocate or deallocate entries. See entry point [CpyStack](CpyStack). See entry point [CpyO1ToFPST](CpyO1ToFPST). See Floating Point Stack section of Chapter 2.
