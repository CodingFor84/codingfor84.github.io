# OP1ExOP3

Exchanges 11-byte contents of OP(x) with OP(y).

See also: [OP1ExOP2](OP1ExOP2), [OP1ExOP3](OP1ExOP3), [OP1ExOP4](OP1ExOP4), [OP1ExOP5](OP1ExOP5), [OP1ExOP6](OP1ExOP6), [OP2ExOP4](OP2ExOP4), [OP2ExOP5](OP2ExOP5), [OP2ExOP6](OP2ExOP6), [OP5ExOP6](OP5ExOP6)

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
Registers destroyed: | `A`, `BC`, `DE`, `HL`

Combinations Available:

| (x) | `OP1` | `OP2` | `OP3` | `OP4` | `OP5` | `OP6` |
| --- | --- | --- | --- | --- | --- | --- |
| `OP1` |  | X | X | X | X | X |
| `OP2` | X |  |  | X | X | X |
| `OP3` | X |  |  |  |  |  |
| `OP4` | X | X |  |  |  |  |
| `OP5` | X | X |  |  |  | X |
| `OP6` | X | X |  |  | X |  |

### Example

```asm
    ; Exchange contents of OP2 and OP4
    B_CALL OP2ExOP4
```
