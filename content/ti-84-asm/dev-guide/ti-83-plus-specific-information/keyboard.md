---
title: Keyboard
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "73-77"
printedPages: "63-67"
section: Keyboard
pageCoverage: "73 from heading Drivers Layer; 74-76 full; 77 until heading Use the system key read routine, GetKey"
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
inTextPageRefs:
  - "See the Automatic Power Down™ (APD™) section."
  - "See the Link Port section later in this chapter."
possibleTypos:
  - "This method is used in two different situations"
  - "onFLags vs onFlags"
  - "CALL readKey vs label readkey:"
  - "Handle_On_Key vs Handle_Enter_key"
---

# Drivers Layer

The Drivers layer of the TI-83 Plus system includes such areas as the keyboard, the display, and the link port.

## Keyboard

There are two ways to read key presses on the TI-83 Plus.

- Poll for scan codes directly.
- Use the system key read routine, **`GetKey`**.
- **Poll for scan codes**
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
