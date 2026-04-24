# IOffset

Given a pixel location, computes the offset to add to the start address of the graph buffer to the byte in the buffer containing that pixel. Also returns the bit number in that byte for that pixel. Also computes the row and column commands to set the LCD driver to the display byte for that pixel.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | Pixel's row and column coordinate, (0,0) = lower left pixel of the display. <br> B -- Column coordinate value, (0 – 95) <br> C -- Row coordinate value, (0 – 63)
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | ACC = bit that corresponds to the pixel's location in the byte it resides in is set. <br> For example, pixel (0,0) would return with ACC = 80h, bit 7 is set. <br> HL = byte offset to add to the start address of the display buffer to the byte <br> that contains the pixel's bit. <br> (curXRow) = row command to send to the LCD driver for that pixel. <br> (curY) = column command to send to the LCD driver for that pixel.
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All but DE

### Example

Test if pixel (23,14) is set in the graph buffer plotSScreen.

```asm
LD             BC,23*256+14      ; BC = 23,14
B_CALL         IOffset
;
LD             DE,plotSScreen    ; start of graph buffer
ADD            HL,DE             ; add offset to byte with
; pixel
AND            (HL)              ; and pixels bit with byte
; in buffer
JR             Z,Pixel_is_Off    ; jump if pixel is not set
; in buffer
```
