# GetCSC

Gets and clears keyboard scan code. This routine should be used to read the keyboard only when an app does not care about second keys or alpha keys or pull down menus.

This routine only returns to the application which physical key on the keyboard was last pressed.

--|--
Category:            | Keyboard
Inputs:              ||
    --- Registers:   | None
    --- Flags:       | None
    --- Others:      | None
Outputs:             ||
    --- Registers:   | `A` = (kbdScanCode) value
    --- Flags:       | None
    --- Others:      | presses are detected in the interrupt handler, this routine returns that value. A <br> 0 value is returned if no key has been pressed since the previous call to <br> GetCSC. <br> This routine does not wait for a key press to return back to the app. Key <br> (kbdScanCode) set to 0. kbdSCR flag reset.
Registers destroyed: | `AF`, `HL`

No silent link activity will be detected if this routine is used to poll for keys. Below are the scan code equates.

```
skDown             equ      01h       skCos          equ      1Eh
skLeft             equ      02h       skPrgm         equ      1Fh
skRight            equ      03h       skStat         equ      20h
skUp               equ      04h       sk0            equ      21h
skEnter            equ      09h       sk1            equ      22h
skAdd              equ      0Ah       sk4            equ      23h
skSub              equ      0Bh       sk7            equ      24h
skMul              equ      0Ch       skComma        equ      25h
skDiv              equ      0Dh       skSin          equ      26h
skPower            equ      0Eh       skMatrix       equ      27h
skClear            equ      0Fh       skGraphvar     equ      28h
skChs              equ      11h       skStore        equ      2Ah
sk3                equ      12h       skLn           equ      2Bh
sk6                equ      13h       skLog          equ      2Ch
sk9                equ      14h       skSquare       equ      2Dh
skRParen           equ      15h       skRecip        equ      2Eh
skTan              equ      16h       skMath         equ      2Fh
skVars             equ      17h       skAlpha        equ      30h
skDecPnt           equ      19h       skGraph        equ      31h
sk2                equ      1Ah       skTrace        equ      32h
sk5                equ      1Bh       skZoom         equ      33h
sk8                equ      1Ch       skWindow       equ      34h
skLParen           equ      1Dh       skYEqu         equ      35h
                                      sk2nd          equ      36h
                                      skMode         equ      37h
                                      skDel          equ      38h
```

### Example

Poll for the 2nd key.

```asm
    EI             ; enable interrupts

                   ; the halt is optional, this
                   ; will help save battery life.

                   ; you can still use GetCSC at
                   ; anytime without the halt.

sleep:
    HALT           ; sleep in low power for a
                   ; little

    B_CALL GetCSC  ; check for a scan code
    CP ksk2nd      ; 2nd key ?
    JR NZ, sleep   ; jump if no
```
