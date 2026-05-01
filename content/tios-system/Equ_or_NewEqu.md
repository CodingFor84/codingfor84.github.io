# Equ_or_NewEqu

Sees if A = [EquObj](EquObj) or [NewEquObj](NewEquObj) type.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | `A` = type, can have flags set
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `A` = type with flags reset
    --- Flags:       | `Z` set if A = [EquObj](EquObj) or [NewEquObj](NewEquObj) type
    --- Others:      | None
Registers destroyed: | None

### Example

```asm
    ; see if ACC is EquObj or NewEquObj
```

Equ_or_NewEqu::

```asm
    AND 1Fh
    CP EquObj
    RET Z
    CP NewEquObj
    RET
```
