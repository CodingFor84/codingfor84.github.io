# RestoreDisp

Displays one to 64 rows of the display starting with the top row.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = pointer to ROM/RAM of the data for the first row to display, from left to <br> right. This is followed by the remaining row's data. Each row is stored <br> in 12-bytes, the first column is bit seven of the first byte for each row. <br> B = number of pixel rows to be displayed
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Data written to the display. <br> Interrupts are disabled, turn them back on if needed.
Registers destroyed: | All
RAM used:            | curXRow -- 1 byte

### Example

Copy the first 10 lines of the graph buffer to the display.

```asm
LD            HL,plotSScreen    ; start of buffer
LD            B,10              ; 10 rows to display
;
B_CALL        RestoreDisp
;
EI                              ; re-enable interrupts
;
```
