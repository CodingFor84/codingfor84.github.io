# FlashToRam

Copies bytes from Flash to RAM.

--|--
Category:            | Memory
Inputs:              ||
    --- Registers:   | A = page of source (Flash) <br> HL = offset of source (Flash) <br> DE = RAM location of destination <br> BC = number of bytes to copy
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None

Certain pages in Flash cannot be copied. This routine will wrap to the next
page if the offset = 8000h. A will be incremented to the next page, and HL will
be reset to 4000h, and the copying will go on.
