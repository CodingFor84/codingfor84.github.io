# OP2Set60

Sets value of OP(x) to floating point (value).

See also: [OP1Set0](OP1Set0), [OP1Set1](OP1Set1), [OP1Set2](OP1Set2), [OP1Set3](OP1Set3), [OP1Set4](OP1Set4), [OP2Set0](OP2Set0), [OP2Set1](OP2Set1), [OP2Set2](OP2Set2), [OP2Set3](OP2Set3), [OP2Set4](OP2Set4), [OP2Set5](OP2Set5), [OP2Set60](OP2Set60), [OP3Set0](OP3Set0), [OP3Set1](OP3Set1), [OP3Set2](OP3Set2), [OP4Set0](OP4Set0), [OP4Set1](OP4Set1), [OP5Set0](OP5Set0)

--|--
Category:            | Math Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | OP(x) = floating-point value
Registers destroyed: | `A`, `HL`

Combinations available:

    | 0                  | 1                  | 2                  |  3                  |  4                 | 5                  |  60    
-   | -                  | -                  | -                  |  -                  |  -                 | -                  |  -
`OP1` | [OP1Set0](OP1Set0) | [OP1Set1](OP1Set1) | [OP1Set2](OP1Set2) | [OP1Set3](OP1Set3)  | [OP1Set4](OP1Set4) |                    |        
`OP2` | [OP2Set0](OP2Set0) | [OP2Set1](OP2Set1) | [OP2Set2](OP2Set2) | [OP2Set3](OP2Set3)  | [OP2Set4](OP2Set4) | [OP2Set5](OP2Set5) | [OP2Set60](OP2Set60)     
`OP3` | [OP3Set0](OP3Set0) | [OP3Set1](OP3Set1) | [OP3Set2](OP3Set2) |     |     |     |        
`OP4` | [OP4Set0](OP4Set0) | [OP4Set1](OP4Set1) |    |     |     |     |        
`OP5` | [OP5Set0](OP5Set0) |    |     |    |    |     |        


### Example

```asm
    B_CALL OP2Set5
```
