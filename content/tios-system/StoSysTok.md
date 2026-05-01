# StoSysTok

Stores a value in `OP1` to system variable specified by token number in the accumulator.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | `A` = system variable token number <br> `OP1` = real number to save
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `OP1` = contents of system variable
    --- Flags:       | None
    --- Others:      | None

### Example

```asm
                      ; Store -3 into Xmin
    B_CALL OP1Set3    ; register OP1 = floating point 3
    B_CALL InvOP1S    ; negate FP number in OP1,
                      ; OP1 = -3
    LD A,XMINt        ; ACC = Xmin variable token value
    B_CALL StoSysTok  ; store OP1 to Xmin,
```
