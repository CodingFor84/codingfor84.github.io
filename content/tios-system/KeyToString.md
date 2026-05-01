# KeyToString

Converts key to a string value.

--|--
Category:            | Edit
Inputs:              ||
    --- Registers:   | `DE` = key <br> `D` = 0 if a one-byte key
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `HL` = keyToStrRam (keyForStr + 1)
    --- Flags:       | None
    --- Others:      | keyForStr initialized to string
Registers destroyed: | `AF`, `BC`, `DE`, `HL`

Keys are converted to tokens (if possible) and the token string copied to the keyForStr RAM area (18 bytes). `HL` points to the length byte of the string (in keyToStrRam). See TI83plus.inc for key and token values.

### Example

To display the string for the Continue key:

```asm
    LD D,0              ; "Continue" is a one byte key,
                        ; so set to 0.
    LD E,kCont          ; "Continue"
    B_CALL KeyToString  ; convert to string: HL points
                        ; to keyToStrRam.
    B_CALL PutPSB       ; display string preceded by a
                        ; length byte...
    B_CALL EraseEOL     ; erase the rest of the line if
                        ; need be.
```

keyToStrRam would appear as follows: 08h, 43h, 6Fh, 6Eh, 74h, 69h, 6Eh, 75h, 65h (Length of string is eight bytes, followed by the ASCII characters Continue.) See TI83plus.inc or Appendix `B` for the TI-83 Plus character set values.
