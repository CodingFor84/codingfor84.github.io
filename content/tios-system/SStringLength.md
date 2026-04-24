# SStringLength

Returns the width in pixels a string would use if displayed using the small variable width font.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = pointer to the string, with the first byte being the number of characters <br> in the string. The string must reside in RAM.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | ACC and B = number of pixels needed to display the string using the small <br> font.
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All but HL
