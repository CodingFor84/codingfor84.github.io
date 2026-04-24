# PDspGrph

Tests if the graph of the current mode needs to be regraphed. If so, the graph is regraphed, otherwise copies plotSScreen to the display.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | bufferOnly, (IY + plotFlag3) = 1 if draw to the backup buffer plotSScreen, not <br> to the display
    --- Others:      | Current graph window settings and equations
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

G-T and HORIZ split screen modes will affect how this routine maps the
coordinates specified. To avoid this situation, turn off the split screen modes.
See the [`ForceFullScreen`](ForceFullScreen) routine for further information.

### Example

Generate the current graph screen in the display.

```asm
B_CALL      PDspGrph
```
