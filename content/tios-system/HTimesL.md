# HTimesL

Multiplies `H` (register) * `L` (register).

--|--
Category:            | Math
Inputs:              ||
    --- Registers:   | H, `L`     --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = product of (original H) * (original L)
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | `B`, `DE`

```asm
Restriction:    H cannot be 0  ; If H is 0, performs 256 * L.
```

Cannot overflow if `H` > 0.
