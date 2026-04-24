# BufClr

Executes the routine [`GrBufClr`](GrBufClr) on a bitmap of the graph screen other than plotSScreen, the system graph backup buffer.

--|--
Category:            | Graphing and Drawing
Inputs:              ||
    --- Registers:   | HL = pointer to start of graph buffer to clear, 768 bytes
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | RAM cleared.
Registers destroyed: | All

G-T and Horizontal modes will affect how much of the buffer is cleared. In
order to have the entire buffer cleared set to full screen mode.
There are two additional bit image display buffers allocated other than
plotSScreen, they start at addresses appBackUpScreen and saveSScreen.

### Example

```asm
LD           HL,appBackUpScreen
B_CALL       BufClr                ; clear backup
```
