# IBoundsFull

Tests if a pixel coordinate lies within the full pixel range of the display. Full screen mode should be active when using this routine. Valid values will include all 64 rows and 96 columns of the display. Normally only 63 rows and 95 columns are valid.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | `B` = `X` pixel coordinate <br> `C` = `Y` pixel coordinate
    --- Flags:       | The current split screen setting.
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `CA` (carry) = 1 if out of graph window <br> `CA` = 0 if in graph window
    --- Others:      | Line drawn where specified.
Registers destroyed: | ALL registers are preserved.

G-T and HORIZ split screen modes will affect how this routine maps the coordinates specified. To avoid this, turn off the split screen modes. See the [ForceFullScreen](ForceFullScreen) and [IBounds](IBounds) routines for further information.
