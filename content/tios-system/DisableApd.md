# DisableApd

Turns off Auto Power Down feature.

--|--
Category:            | Utility
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | apdAble, (IY + apdFlags) is reset
Registers destroyed: | None

Applications should re-enable APD before exiting. See [`EnableApd`](EnableApd).
