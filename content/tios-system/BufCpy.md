# BufCpy

Executes the routine [`GrBufCpy`](GrBufCpy) on a bitmap of the graph screen other that plotSScreen, the system graph backup buffer. The contents of the buffer are displayed.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | HL = pointer to start of graph buffer to display, 768 bytes
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | All

G-T and Horizontal modes will affect how much of the buffer is displayed. In
order to have the entire buffer displayed, set to full screen mode.
There are two additional bit image display buffers allocated other than
plotSScreen, they start at addresses appBackUpScreen and saveSScreen.

### Example

```asm
LD          HL,appBackUpScreen
B_CALL      BufCpy                ; display backup buffer
```
