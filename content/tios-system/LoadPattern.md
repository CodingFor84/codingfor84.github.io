# LoadPattern

Loads the font pattern for a character to RAM. Also includes the characters width in pixels. This will work for both variable width and 5x7 fonts.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | ACC = character equate
    --- Flags:       | fracDrawLFont, (IY + fontFlags) = 1 to use Large 5x7 font <br> = 0 to use variable width font
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | For large 5x7 font: RAM @ lFont_record = width of character, seven-byte <br> font <br> For variable width font: RAM @ sFont_record = width of character, seven- <br> byte font <br> The first byte of the font is the pixel mapping for the top row and each <br> subsequent byte is the next row. <br> The LSB of each byte represents the right most pixel of a row.
Registers destroyed: | All

If fracDrawLFont is set, it must be reset.
