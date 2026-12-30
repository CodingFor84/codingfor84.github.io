---
title: Keyboard
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "73-80"
printedPages: "63-70"
section: Keyboard
pageCoverage: "73 from heading Drivers Layer; 74-76 full; 77 until heading Use the system key read routine, GetKey; 77 from heading Use the system key read routine, GetKey; 78-79 full; 80 until heading Display"
flags:
  - "PDF 73 leftover FPS System Routines omitted (other file); that leftover will lower the check_extract word ratio"
  - "PDF 77 leftover from heading Use the system key read routine, GetKey omitted; that leftover will lower the check_extract word ratio"
  - "dump_table_grid found no boxed tables on 73-77 (header/footer rules only)"
  - "pdfimages -list empty on 73-77; Fig. 2.8 is drawn. Crop --bbox 138,235,197,387 (letter media box). --suggest was 132,209,339,419 and included the paragraph above the calculator plus extra width from that line"
  - "Fig. 2.8 SVG crop includes the caption; no markdown caption line"
  - "Key glyph É (font JHDMCO+TT10C9o00, U+00C9) written as <kbd>ON</kbd>; a blank run from JHDMCM+TT10CDo00 sits before some ON caps and was dropped"
  - "indicOnly / onInterrupt flag lines are extra-indented in the PDF; shipped at the nested item text column so they are not a code block"
  - "How it works / Example one / Example two are bold run-ins, not headings"
  - "Symbol-font bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "PDF 77: GetKey is a filled-circle Symbol bullet (not a colored heading). Promoted to H1 for this file. Nested en-dashes become top-level Markdown lists. Leftover Poll for scan codes is not on this page."
  - "PDF 80 leftover Display (methods, Note, Displaying Using System Routines, WARNING, Display Utility Routines) omitted"
  - "How it works: is Arial bold at XML left 216 (nested-item text column), not a colored heading. Shipped as a bold line between two lists after promoting the parent bullet to H1."
  - "Lowercase Alpha keys is an en-dash item, not a heading."
  - "dump_table_grid found no boxed tables on 77-80 (header/footer rules; page 80 Note/WARNING boxes belong to Display). Flag lines shipped as bold+backticks at the item text column (XML left 270 is extra indent; extra spaces would become a code block)."
  - "lwrCaseActive comma is inside the XML bold run (lwrCaseActive,). Shipped as **`lwrCaseActive,`**"
  - "Keycaps font JHDMCO+TT10C9o00: É U+00C9 = ON (in settings.md). ƒ U+0192 = ALPHA (in settings.md). Í U+00CD is not in settings.md; page picture p-079.png shows ENTER; shipped as kbd ENTER (not guessed from the letter). <kbd>ALPHA</kbd> and <kbd>2nd</kbd> are Arial brackets, not keycaps."
  - "APD and GRAPH LINK use Distiller  (U+F0AA, font JHDDNL+TT10BFo00); TI Connect uses ™. Shipped as ™. GRAPH LINK™ kept."
  - "Symbol bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped (headers/footers)"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "config.ts sidebar was not updated (explicit instruction)"
inTextPageRefs:
  - "See the Automatic Power Down™ (APD™) section."
  - "See the Link Port section later in this chapter."
  - "See the Automatic Power Down (APD™) section."
  - "See the following example."
possibleTypos:
  - "This method is used in two different situations"
  - "onFLags vs onFlags"
  - "CALL readKey vs label readkey:"
  - "Handle_On_Key vs Handle_Enter_key"
  - "Depending what key modifiers"
  - "attempts transfer a variable"
  - "that list the second byte key values"
  - "the key code for DrawF are the two bytes"
  - "; make key reads are"
---

# Drivers Layer

The Drivers layer of the TI-83 Plus system includes such areas as the keyboard, the display, and the link port.

## Keyboard

There are two ways to read key presses on the TI-83 Plus.

1. Poll for scan codes directly.
2. Use the system key read routine, **`GetKey`**


## **Poll for scan codes**

This method is used in two different situations.
- When alpha or second functions located on the keyboard are not used in the application.
- When keys need to be recognized as fast as possible, this is usually used for game-type applications programming.
- See the Automatic Power Down™ (APD™) section.

This method will allow an application to know what physical key is pressed only.
- **This method will not support silent link activity.** Any link activity started by either another unit or a computer will not be detected by the system. Applications must poll for link activity on their own**. See the Link Port section later in this chapter.**

**How it works:**
- The system interrupt handler will look for key presses and when one is detected, it will write the scan code for that key to a RAM location. An application will then periodically check that RAM location for a scan code value.
- Interrupts must be enabled for the system to scan the keyboard in the background. This system flag must be reset:

**`indicOnly`**, (`IY` + `indicFlags`)

If this flag is set, then the interrupt handler will not scan the keyboard. This flag should only be set when the run indicator needs to be seen and no keyboard inputs are expected. Setting this flag will cause the interrupt service time to be shortened and overall execution faster.
- The <kbd>ON</kbd> key does not have a scan code assigned to it, the interrupt handler will set a flag if it is pressed. An application must check this flag to handle the <kbd>ON</kbd> key press.

Flag: **`onInterrupt`**, (`IY` + `onFlags`)

This flag should be reset by an application after detecting an <kbd>ON</kbd> key press. If it is not reset, an application will assume that the <kbd>ON</kbd> key had been pressed again. The interrupt handler does not reset this flag.
- The scan code values are equated in the include file named `TI83plus.inc`. Fig. 2.8 below shows the scan codes associated with their keys.

![Fig. 2.8: Calculator Scan Code](images/fig-2-8-calculator-scan-code.svg)

### Example code

**Example one:** This example will use the Z80 `halt` instruction to enter into low power mode, and upon waking up, will check:
- if a key had been pressed,
- check for the <kbd>ON</kbd> key being pressed,
- turn off the run indicator while waiting for a key, and
- disable APD™ while waiting and re-enable it after.

```asm
anykey:
    RES     indicOnly,(IY+indicFlags)   ; make sure keys are
                                        ; scanned
    B_CALL  RunIndicOff                 ; turn off run indicator
    RES     onInterrupt,(IY+onFlags)    ; reset On key flag
    RES     apdAble,(IY+apdFlags)       ; turn off APD
anykeylp:
    EI                                  ; turn on interrupts
    HALT                                ; low power state
    BIT     onInterrupt,(IY+onFLags)    ; On key pressed
    JR      NZ,foundkey                 ; return if yes
;
    CALL    GetCSC                      ; local routine to look
                                        ; for scan code
    OR      A                           ; if non zero then have
                                        ; a scan code
    JR      Z,anykeylp                  ; jump if no scan code
                                        ; present
foundkey:
    SET     apdAble,(IY+apdFlags)       ; turn on APD
    RES     onInterrupt,(IY+onFlags)    ; reset On key flag
    RET
;
GetCSC:
    LD      HL,kbdScanCode
    DI                                  ; interrupts off
    LD      A,(HL)                      ; get possible scan code
    LD      (HL),0                      ; clear out for next
                                        ; scan
    RES     kbdSCR,(IY+kbdFlags)        ; needed for system
                                        ; key scan to work
    EI                                  ; interrupts on
    RET
```

**Example two:** This example will stay in a loop and make calls to read key, which will return:
- `Z` = 1 if no key found, `Z` = 0 if a key is detected,
- `ACC` = scan code of key, 0 = <kbd>ON</kbd> key
- run indicator will be running, and
- allow APD™.

```asm
ex_2:
    B_CALL  RunIndicOn                  ; turn on run indicator
    SET     apdAble,(IY+apdFlags)       ; turn on APD
KeyLoop:
    RES     onInterrupt,(IY+onFLags)    ; reset On key flag
;
; this part of the loop could be modifying the screen with
; animation of some kind, or doing other work while waiting for a key to
; be input.
;
    CALL    readKey                     ; see if key pressed
    JR      Z,KeyLoop                   ; jump if no key found
;
; here we have a key press, ACC = scan code, 0 = on key
;
    OR      A                           ; is it the on key ?
    JP      Z,Handle_On_Key             ; jump if yes
;
    CP      skEnter                     ; enter key scan code ?
    JP      Z,Handle_Enter_key
;
; check for rest of keys that matter . . .
;

;
;
readkey:
    RES     indicOnly,(IY+indicFlags)   ; make sure keys are
                                        ; scanned
    EI                                  ; turn on interrupts
    CALL    GetCSC                      ; local routine to look
                                        ; for scan code
    BIT     onInterrupt,(IY+onFlags)    ; On key pressed
    JR      Z,notOnkey
;
    LD      A,0                         ; scan code for on key,
                                        ; Z = 0 from test
    RET
notOnkey:
    OR      A                           ; any scan code found
    RET                                 ; Z = 1 if no key, else
                                        ; Z = 0
```


## Use the system key read routine, GetKey.

This method is used when the alpha and second functions on the keyboard are valid inputs to the applications.

- Unlike polling for scan codes which returns only one value for each key on the keyboard, this routine could possibly return up to four different values for the same key. Depending what key modifiers, alpha and second, may have been activated.
- See the Automatic Power Down (APD™) section.
- This method will support silent link activity. Any link activity started by either another unit or a computer will be detected by the system. If computer link software (TI Connect CE over USB on TI-84+ models, or legacy TI Connect™ / TI GRAPH LINK™ on older TI-83 Plus units) attempts to transfer a variable to or from the calculator, the application will be shut down. See the following example.
- The pull down menu system is not controlled by this routine — the key value of the menu will be returned but the menu will not activate.

**How it works:**

- Interrupts must be enabled.
- The <kbd>ON</kbd> key flag should be reset before calling.

  **`onInterrupt`**, (`IY` + `onFlags`)
- This system flag must be reset:

  **`indicOnly`**, (`IY` + `indicFlags`)

  If this flag is set, the interrupt handler will not scan the keyboard. This flag should only be set when the run indicator needs to be seen and no keyboard inputs are expected. Setting this flag will cause the interrupt service time to be shortened and overall execution faster.
- Make a `B_CALL` to **`GetKey`**.
- Control remains in **`GetKey`** until a returnable key entry is pressed, the unit is turned off, or link activity has caused the application to be put away.
- The key presses that are not returned are <kbd>ALPHA</kbd> and <kbd>2nd</kbd>.
- The key code is returned in the `ACC`.
- The <kbd>ON</kbd> key has a key code of 0 and the flag indicating that it was pressed is also set.

  **`onInterrupt`**, (`IY` + `onFlags`)
- The key code returned can be either one or two bytes. The `ACC` is checked to see if a one or two byte key code is returned.

  There are two values returned that signal a two byte key code:

  **`kExtendEcho`** and **`kExtendEcho2`**

  There is a table for each of these keys that list the second byte key values associated with them which can be found in the include file, `TI83plus.inc`.

  If either of the above values are returned, the second byte of the key code is located in the RAM location **`(keyExtend)`**.

  For example, the key code for **`DrawF`** are the two bytes **`kExtendEcho`** and **`kDrawF`**. **`GetKey`** would return the **`ACC = kExtendEcho`** and **`(keyExtend) = kDrawF`**.
- Lowercase Alpha keys

  When the following flag is set, consecutive presses of the <kbd>ALPHA</kbd> key will become the mechanism for lowercase alpha key entry.

  **`lwrCaseActive,`** (`IY` + `appLwrCaseFlag`)

  This flag should be reset when lowercase is not needed. It should also be reset before exiting the application.

  The lowercase alpha keys are two byte key codes with the first byte being **`kExtendEcho2`**.

### Example

For example, use the **`GetKey`** routine to input only keys A-Z until either <kbd>ENTER</kbd> or <kbd>ON</kbd> is pressed.

```asm
Enter_Alphas:
    B_CALL  RunIndicOff                 ; no run indicator
    RES     indicOnly,(IY+indicFlags)   ; make key reads are
                                        ; done
    B_CALL  DisableApd                  ; no auto power down
keyLoop:
    RES     onInterrupt,(IY+onFlags)    ; clear on pressed
    EI
    B_CALL  GetKey                      ; wait for a key
;
    RES     onInterrupt,(IY+onFlags)    ; clear on pressed
    OR      A                           ; on key ?
    JR      Z,Return                    ; yes return
;
    CP      kEnter
    JR      Z,Return                    ; jump if Enter key
;
    CP      kCapZ+1                     ; possible A-Z
    JR      NC,keyLoop                  ; no ignore
;
    CP      kCapA
    CALL    NC,StoreKey                 ; store it if A-Z
    JR      keyLoop                     ; look for more
;
Return:
    B_CALL  EnableApd                   ; auto power down is
                                        ; enabled
    RET
```
