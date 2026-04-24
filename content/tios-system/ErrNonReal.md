# ErrNonReal

Errors if nonreal input to command error. System will take over with message ERR: DATA TYPE.

--|--
Category:            | Error
Inputs:              ||
    --- Registers:   | B = number of arguments to check.
    --- Flags:       | None
    --- Others:      | Arguments on Floating Point Stack.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Error if nonreal input to command. <br> Screen will have data type error menu.
Registers destroyed: | A, B

### Example

```asm
B_JUMP     ErrNonReal
```
