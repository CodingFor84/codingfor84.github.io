# Regraph

Graphs any selected equations in the current graph mode along with any selected statplots.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | smartGraph_inv, (IY + smartFlags)  = 1 to defeat smart regraphing feature <br> and force all equations to be <br> regraphed, not just new ones. <br> bufferOnly, (IY + plotFlag3)  = 1 if draw to the backup buffer plotSScreen, <br> not to the display.
    --- Others:      | Current graph equations <br> Current window settings
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Graph redrawn to the display and backup buffer plotSScreen, or the <br> plotSScreen only.
Registers destroyed: | All but AF

G-T and HORIZ split screen modes will affect how this routine maps the
coordinates specified. . To avoid this situation, turn off the split screen modes.
See the [`ForceFullScreen`](ForceFullScreen) routine for further information. Also, see the Smart
Regraphing section.

### Example

```asm
B_CALL         Regraph
```
