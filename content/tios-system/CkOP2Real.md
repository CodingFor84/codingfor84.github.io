# CkOP2Real

Tests object in OP2 to be a real data type.

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | (OP1) = objects data type byte
Outputs:             ||
    --- Registers:   | ACC = data type of object in OP2
    --- Flags:       | If OP2 contains a real number, then Z = 1; otherwise, Z = 0.
    --- Others:      | None
Registers destroyed: | A
RAM used:            | None

### Example

```asm
B_CALL         CkOP2Real
```
