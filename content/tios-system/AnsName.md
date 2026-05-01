# AnsName

Loads `OP1` with the variable name Ans.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | `OP1` contains the variable name Ans.
Registers destroyed: | ALL

### Example

```asm
    B_CALL AnsName  ; load OP1 with Ans variable
```
