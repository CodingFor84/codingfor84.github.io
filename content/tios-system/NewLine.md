# NewLine

Move cursor to beginning of next line and scroll the display if necessary.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | `appAutoScroll`, (`IY`+`appFlags`) = 1 to automatically scroll display
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | `textScrolled`, (`IY`+`textFlags`) = 1 if display scrolled
    --- Others:      | (`curRow`) is incremented if display does not scroll. <br> (`curCol`) = 0.
Registers destroyed: | ALL

Presumes that (`winTop`) has been previously initialized to the top of the window and (`winBtm`) has been initialized to the bottom of the window. (eg.. usually `winBtm` = 8 and `winTop` = 0. In horizontal split screen, `winTop` = 4). Reset the `appAutoScroll` (`IY`+`appFlags`) flag to avoid scrolling the screen if on the bottom line. But if doing so, `curRow` may be incremented to an invalid state (eg, row 8 or above), so this condition needs to be checked and `curRow` re-initialized if you use this flag.
