# IBounds

Tests if a pixel coordinate lies within the graph window defined by the current split mode settings.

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

G-T and HORIZ split screen modes will affect how this routine maps the coordinates specified. To avoid this, turn off the split screen modes. 

See [ForceFullScreen](ForceFullScreen) and [IBoundsFull](IBoundsFull) routines for further information.
