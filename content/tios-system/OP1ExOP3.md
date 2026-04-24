# OP1ExOP3

Exchanges 11-byte contents of OP(x) with OP(y).

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP(X) = former contents of OP(Y) <br> OP(Y) = former contents of OP(X)
Registers destroyed: | A, BC, DE, HL

Combinations Available:
(y)        OP1 OP2      OP3  OP4  OP5  OP6
(x)
OP1             X        X    X     X   X
OP2                           X     X   X
OP3
OP4
OP5                                     X
OP6

### Example

```asm
; Exchange contents of OP2 and OP4
B_CALL       OP2ExOP4
```
