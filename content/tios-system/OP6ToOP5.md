# OP6ToOP5

Copies 11 bytes from OP(x) to OP(y).

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP(x)
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP(y) = former contents of OP(x)
Registers destroyed: | BC, DE, HL

Combinations Available:
Dest(y)    OP1   OP2      OP3    OP4   OP5   OP6
Source(x)
OP1                 X      X      X     X     X
OP2         X              X      X     X     X
OP3         X       X             X     X
OP4         X       X      X            X     X
OP5         X       X      X      X           X
OP6         X       X                   X

### Example

```asm
B_CALL    OP1ToOP3
```
