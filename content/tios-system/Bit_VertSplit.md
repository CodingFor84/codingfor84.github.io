# Bit_VertSplit

Tests if the TI−83 Plus is set to G-T (graph-table) display mode. 

--|--
Category:            | Display
Inputs:              || 
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             || 
    --- Registers:   | None
    --- Flags:       | `NZ` = 1 if G-T mode is set
    --- Others:      | None
Registers destroyed: | None
 
Applications may want to reset the 83+ to full screen mode if graphing
functionality is used. In G-T mode the screen is split vertically with 1/2 being
the graph screen and the other the table display.

### Example
```asm
B_CALL   Bit_VertSplit             ; test for G-T mode
JR       NZ,Screen_is_Split        ; jump if G-T mode
```