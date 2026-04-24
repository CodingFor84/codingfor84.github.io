# LdHLInd

Loads register pair HL with the contents of memory pointed to by (HL).

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | HL = address.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | H = (HL+1) <br> L = (HL)
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | A, HL

### Example

Same as:

```asm
LdHLInd:
LD            A, (HL)
INC           HL
LD            H, (HL)
LD            L, A
RET
```
