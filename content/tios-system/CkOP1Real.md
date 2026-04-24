# CkOP1Real

Tests object in OP1 to be a real data type.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (OP1) = objects data type byte
Outputs:             ||
    --- Registers:   | ACC = data type of object in OP1
    --- Flags:       | If OP1 contains a real number, then Z = 1; otherwise, Z = 0.
    --- Others:      | None
Registers destroyed: | A
RAM used:            | None

### Example

```asm
B_CALL          CkOP1Real
```
