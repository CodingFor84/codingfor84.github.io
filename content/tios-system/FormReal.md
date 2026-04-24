# FormReal

Converts a RealObj (single floating-point number) in OP1 into a displayable string. Specify the maximum width allowed for the string generated.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | ACC = maximum width of output, minimum of six
    --- Flags:       | fmtExponent, (fmtFlags) = 1 for scientific display mode <br> fmtEng, (fmtFlags) = 1 for engineering display mode <br> If both of the above flags are reset, then NORMAL display mode.
    --- Others:      | (fmtDigits) = 0FFh for FLOAT, no fix setting <br> = 0 – 9 if fix setting is specified <br> OP1 = value to format
Outputs:             ||
    --- Registers:   | BC = length of string
    --- Flags:       | None
    --- Others:      | String returned in RAM starting in OP3, and is 0 terminated.
Registers destroyed: | All
RAM used:            | OP1 – OP6

If the current display mode settings are SCI or ENG, the output string will
reflect the setting. The value is rounded based on the maximum width
entered and the current fix setting.

### Example

Generate a random number and display it with a maximum of six characters at the current cursor position.

```asm
B_CALL        Random              ; OP1 = random number
LD            A,6                 ; max width to format value with
B_CALL        FormReal            ; generate the string
;
LD            HL,OP3              ; start of string
B_CALL        PutS                ; display string
```
