# CpHLDE

Non destructives compare of registers `HL` and `DE`.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | `HL` = two-byte value <br> `DE` = two-byte value
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL`, `DE` intact
    --- Flags:       | CA = 1 if `DE` > `HL` <br> Z = 1 if `HL` = `DE` <br> CA = 0 if `HL` > `DE`
    --- Others:      | None
Registers destroyed: | None

### Example

```asm
    B_CALL CpHLDE
```
