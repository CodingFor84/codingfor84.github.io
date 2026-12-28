# OP1ToOP2

Copies 11 bytes from OP(x) to OP(y).

See also: [OP1ToOP2](OP1ToOP2), [OP1ToOP3](OP1ToOP3), [OP1ToOP4](OP1ToOP4), [OP1ToOP5](OP1ToOP5), [OP1ToOP6](OP1ToOP6), [OP2ToOP1](OP2ToOP1), [OP2ToOP3](OP2ToOP3), [OP2ToOP4](OP2ToOP4), [OP2ToOP5](OP2ToOP5), [OP2ToOP6](OP2ToOP6), [OP3ToOP1](OP3ToOP1), [OP3ToOP2](OP3ToOP2), [OP3ToOP4](OP3ToOP4), [OP3ToOP5](OP3ToOP5), [OP4ToOP1](OP4ToOP1), [OP4ToOP2](OP4ToOP2), [OP4ToOP3](OP4ToOP3), [OP4ToOP5](OP4ToOP5), [OP4ToOP6](OP4ToOP6), [OP5ToOP1](OP5ToOP1), [OP5ToOP2](OP5ToOP2), [OP5ToOP3](OP5ToOP3), [OP5ToOP4](OP5ToOP4), [OP5ToOP6](OP5ToOP6), [OP6ToOP1](OP6ToOP1), [OP6ToOP2](OP6ToOP2), [OP6ToOP5](OP6ToOP5)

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
Registers destroyed: | `BC`, `DE`, `HL`

Combinations available:

        | OP1 | OP2   | OP3   | OP4  | OP5  | OP6
-|------------------|-----|-------|-------|------|------|------
OP1 |     |  [OP1ToOP2](OP1ToOP2)  |  [OP1ToOP3](OP1ToOP3)  |  [OP1ToOP4](OP1ToOP4)  |  [OP1ToOP5](OP1ToOP5)   |  [OP1ToOP6](OP1ToOP6)
OP2 |  [OP2ToOP1](OP2ToOP1)  |     |  [OP2ToOP3](OP2ToOP3)  |  [OP2ToOP4](OP2ToOP4)  |  [OP2ToOP5](OP2ToOP5)   |  [OP2ToOP6](OP2ToOP6)
OP3 |  [OP3ToOP1](OP3ToOP1)  |  [OP3ToOP2](OP3ToOP2)  |     |  [OP3ToOP4](OP3ToOP4)  |  [OP3ToOP5](OP3ToOP5) |
OP4 |  [OP4ToOP1](OP4ToOP1)  |  [OP4ToOP2](OP4ToOP2)  |  [OP4ToOP3](OP4ToOP3)  |     |  [OP4ToOP5](OP4ToOP5)   |  [OP4ToOP6](OP4ToOP6)
OP5 |  [OP5ToOP1](OP5ToOP1)  |  [OP5ToOP2](OP5ToOP2)  |  [OP5ToOP3](OP5ToOP3)  |  [OP5ToOP4](OP5ToOP4)  |      |  [OP5ToOP6](OP5ToOP6)
OP6 |  [OP6ToOP1](OP6ToOP1)  |  [OP6ToOP2](OP6ToOP2)  |     |     |  [OP6ToOP5](OP6ToOP5) |


### Example

```asm
    B_CALL OP1ToOP3
```
