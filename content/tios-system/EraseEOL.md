# EraseEOL

Erases screen to end of line.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | curRow, curCol point to screen position.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Registers destroyed: | None, saves registers beforehand.

curRow, curCol are also saved and restored.
If the sEditRunning, (IY + apiFlg3) flag is set (sfont running).

### Example

```asm
LD           HL,0801h          ; curRow = 1, curCol = 8
LD           (curRow),HL
LD           A,'H'
B_CALL       PutC
LD           A,'I'
B_CALL       PutC
B_CALL       EraseEOL          ; clear to end of line
;
```
