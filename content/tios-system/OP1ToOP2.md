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
OP1 |     |  [OP1toOP2](OP1toOP2)  |  [OP1toOP3](OP1toOP3)  |  [OP1toOP4](OP1toOP4)  |  [OP1toOP5](OP1toOP5)   |  [OP1toOP6](OP1toOP6)
OP2 |  [OP2toOP1](OP2toOP1)  |     |  [OP2toOP3](OP2toOP3)  |  [OP2toOP4](OP2toOP4)  |  [OP2toOP5](OP2toOP5)   |  [OP2toOP6](OP2toOP6)
OP3 |  [OP3toOP1](OP3toOP1)  |  [OP3toOP2](OP3toOP2)  |     |  [OP3toOP4](OP3toOP4)  |  [OP3toOP5](OP3toOP5) |
OP4 |  [OP4toOP1](OP4toOP1)  |  [OP4toOP2](OP4toOP2)  |  [OP4toOP3](OP4toOP3)  |     |  [OP4toOP5](OP4toOP5)   |  [OP4toOP6](OP4toOP6)
OP5 |  [OP5toOP1](OP5toOP1)  |  [OP5toOP2](OP5toOP2)  |  [OP5toOP3](OP5toOP3)  |  [OP5toOP4](OP5toOP4)  |      |  [OP5toOP6](OP5toOP6)
OP6 |  [OP6toOP1](OP6toOP1)  |  [OP6toOP2](OP6toOP2)  |     |     |  [OP6toOP5](OP6toOP5) |


### Example

```asm
    B_CALL OP1ToOP3
```
