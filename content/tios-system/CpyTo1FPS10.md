# CpyTo1FPS10

This description covers a group of routines that copies a single nine-byte entry from the Floating Point Stack (FPS), to one of the OP registers (OP1 – OP6). For example, [`CpyTo1FPS2`](CpyTo1FPS2): (FPS2) is copied to OP1.

--|--
Category:            | Floating Point Stack
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | HL = FPS entry following one copied <br> For example, [`CpyTo1FPS2`](CpyTo1FPS2): HL = address of FPS1 <br> DE = OP register + 9 <br> For example, [`CpyTo1FPS2`](CpyTo1FPS2): DE = OP1 + 9
    --- Flags:       | None
    --- Others:      | OP register = copy of the nine-byte FPS entry <br> For example, [`CpyTo1FPS2`](CpyTo1FPS2): OP1 = FPS2 entry
Registers destroyed: | All <br> The OP register is written to.

These routines do not allocate or deallocate entries. See entry point
[`CpyStack`](CpyStack). See entry point [`CpyO1ToFPST`](CpyO1ToFPST). See Floating Point Stack section
of Chapter 2.
