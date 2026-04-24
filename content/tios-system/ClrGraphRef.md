# ClrGraphRef

Clears all graph reference flags in the symtable and the temporary symtable.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Graph reference reset
Registers destroyed: | HL, DE, BC

### Example

```asm
B_CALL     ClrGraphRef
```
