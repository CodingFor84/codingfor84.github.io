# FormDCplx

Converts a [CplxObj](CplxObj) (pair of floating-point numbers) in `OP1`/`OP2` into a displayable string.

Use the current mode settings SCI, ENG, NORMAL, FIX setting, and complex number display format to format the string.

The output can also be formatted as a fraction or a Degrees, Minutes, Seconds (DMS) number.

--|--
Category:            | Display
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | To use the current format settings: <br> (`Flags` + `fmtFlags`) copies to (`Flags` + `fmtOverride`) <br> To override the current settings, modify the following flags: <br> Resetting the next two flags sets the NORMAL display mode. <br> `fmtExponent`, (`fmtOverride`) = 1 for scientific display mode <br> `fmtEng`, (`fmtOverride`) = 1 for engineering display mode <br> These flags control the formatting of complex numbers. <br> `rectMode`, (`fmtOverride`) = 1 for rectangular complex display <br> `fmtEng`, (`fmtOverride`) = 1 for polar complex display <br> Setting the next three flags will signify DMS formatting. <br> `fmtBin`, (`fmtOverride`) <br> `fmtHex`, (`fmtOverride`) <br> `fmtOct`, (`fmtOverride`) <br> Setting the next two flags will signify Fraction formatting. <br> `fmtHex`, (`fmtOverride`) <br> `fmtOct`, (`fmtOverride`)
    --- Others:      | (`fmtDigits`) = `0FFh` for FLOAT, no fix setting <br> = 0 - 9 if fix setting is specified <br> `OP1` = value to format
Outputs:             ||
    --- Registers:   | `BC` = length of string
    --- Flags:       | None
    --- Others:      | String returned in RAM starting in (`fmtString`), and is 0 terminated.
Registers destroyed: | ALL
RAM used:            | `OP1` - `OP6`

If the current display mode settings are SCI or ENG, the output string will reflect the setting. The value is rounded based on the maximum width entered and the current fix setting.

### Example

Generate a random complex number and display it at the current cursor position. Use all the current format settings except force SCI formatting.

```asm
    B_CALL Random          ; OP1 = random number
    RST rPushRealO1        ; save

    B_CALL Random          ; OP1 = random number
    B_CALL PopRealO2       ; OP2 = 2nd part of
                           ; floating-point number

    LD A,(IY+fmtFlags)     ; get current format
                           ; settings
    RES fmtEng,A
    SET FmtExponent, A     ; override current and
                           ; set SCI formatting
    LD (IY+fmtOverride),A  ; set override flags

    B_CALL FormDCplx       ; generate the string

    LD HL,fmtString        ; start of string
    B_CALL PutS            ; display string
```
