# SetAllPlots

Selects or deselects all statplots.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | B = 0 to unselect <br> B = 1 to select
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | If any plot's selection stat changes then the graph is marked dirty.
Registers destroyed: | All

### Example

Turn off all stat plots.

```asm
LD            B,0
B_CALL        SetAllPlots
```
