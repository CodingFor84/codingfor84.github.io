# DisplayImage

Displays a bitmap image stored in RAM.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = pointer to image structure <br> Height of image in pixels -- one-byte <br> Width of image in pixels -- one-byte <br> Image data by rows <br> The first byte contains the data for the first eight-pixels of the first row. Bit 7 <br> is the left-most pixel of the first row. <br> Each new row starts on a byte boundary. <br> There may be unused bits in the last byte of each row if the image is not a <br> multiple of eight in width. <br> DE = location on screen to place the upper left corner of the image. <br> (row, column) <br> (0,0) = upper left corner of the screen. <br> The image can be oriented off of the screen: ffh = -1. The only restriction is <br> that the image cannot be entirely off screen.
    --- Flags:       | plotLoc, (IY + plotFlags)      = 1 if image drawn to display only. <br> = 0 if image drawn to display and graph buffer. <br> bufferOnly, (IY + plotFlags) = 1 if image drawn to graph buffer only. <br> This flag overrides the plotLoc flag.
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Screen, graph buffer <br> RAM locations @ ioPrompt - ioPrompt + 7
Registers destroyed: | All

### Example

Display an image three-pixels high by 17 pixels wide at position (0,0) to the display only.

```asm
;
LD           HL,ImageData              ; pointer to bitmap
LD           DE,OP1
LD           BC,11
LDIR                                   ; copy image data to
; RAM
;
LD           HL,OP1                    ; pointer to image
LD           DE,0                      ; position of upper
; left corner
;
SET          plotLoc,(IY+plotFlags)
;
B_CALL       DisplayImage

ImageData:
DB           3,17                      ; height, width
;
DB           80h,3eh,10h               ; row 1, only bit 7
; of the last byte
; is used
DB           11h,35h,0h                ; row 2
DB           0ffh,01h,10h              ; row 3
```
