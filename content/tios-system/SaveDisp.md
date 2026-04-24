# SaveDisp

Copies a bit image of the current display to RAM.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | HL = pointer to RAM location to save the image -- the bit image of the <br> display is 768 bytes in size.
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | Contents of display written to RAM. Interrupts are disabled.
Registers destroyed: | All
RAM used:            | curXRow

Split screen modes are ignored, the entire display is copied.

### Example

Copy the current display to the graph backup buffer, plotSScreen.

```asm
LD           HL,plotSScreen
B_CALL       SaveDisp
RET
```
