# RclSysTok

Recalls a value in system variable specified by token number in the accumulator to OP1.

--|--
Category:            | Parser
Inputs:              ||
    --- Registers:   | A = system variable token number
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | OP1 = contents of system variable
    --- Flags:       | None
    --- Others:      | None

### Example

```asm
LD           A,XMINt
B_CALL       RclSysTok       ; OP1 = contents of Xmin
```
