# OutputExpr

Converts a numeric value, string or equation, into a string and displays it using the large 5x7 font. This routine should be used with the split screen setting to set to FullScreen.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | H = column number to display at: e.g., 0...15 <br> L = row number to display at: e.g., 0...7
    --- Flags:       | textInverse, (IY + textFlags) = 1 to display in reverse video <br> appTextSave, (IY + appFlags) = 1 to write character to textShadow also
    --- Others:      | OP1/OP2 = what to display: <br> Floating-point number in OP1 <br> Complex number in OP1/OP2 <br> A variable name in OP1 of type: complex, list (real/complex), matrix, <br> string, equation.
Outputs:             ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | System errors can be generated, See the Error Handlers section in Chapter <br> 2. <br> String output to display.
Registers destroyed: | All

Previous cursor setting is restored to curRow and curCol. Output will wrap to
next line if complete string does not fit on a single line. Output will stop at
bottom of screen.

### Example

Output the contents of matrix variable [A] at cursor location row 2, column 3.

```asm
LD             HL,matAname
RST            rMov9ToOP1      ; OP1 = matrix [A] name
;
AppOnErr       Catch_Error     ; install error handler
;
LD             HL,3*256+2      ; row 2 column 3
B_CALL         OutputExpr
;
AppOffErr
;
Catch_Error:
RET
```
