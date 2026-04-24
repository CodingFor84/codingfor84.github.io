# DelRes

Invalidates the statistic results.

--|--
Category:            | Statistics
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Statistic result variables marked as undefined. <br> RegEq variable is deleted.
Registers destroyed: | All

Note that this routine does not set the graphDraw flag even if the stat result
variable is used in a graph equation. This is a known problem.

### Example

```asm
B_CALL      DelRes         ; invalidate stat results
```
