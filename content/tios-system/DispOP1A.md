# DispOP1A

Displays a floating-point number using either small variable width or large 5x7 font. The value is rounded to the current "fix" setting (on the mode screen) before it is displayed.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | `ACC` = maximum number of digits to format for displaying
    --- Flags:       | `textInverse`, (`IY` + `textFlags`) = 1 for reverse video <br> `textEraseBelow`, (`IY` + `textFlags`) = 1 to erase line below character <br> `textWrite`, (`IY` + `sGrFlags`) = 1 to write to graph buffer not display <br> `fracDrawLFont`, (`IY` + `fontFlags`) = 1 to use large font, not small font
    --- Others:      | (`penCol`) = pen column to display at <br> (`penRow`) = pen row to display at
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | ALL
RAM used:            | `OP1`, `OP2`, `OP3`, `OP4`

Displaying stops if the right edge of the screen is reached.
