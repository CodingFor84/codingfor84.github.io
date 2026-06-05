---
title: Keyboard
chapterNumber: 2
sourcePages: "64-71"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Keyboard

The keyboard is part of the Drivers layer. There are two ways to read key presses on the TI-83 Plus:

- Poll for scan codes directly.
- Use the system key read routine, `GetKey`.

## Poll for scan codes

This method is used in two different situations:

- When alpha or second functions located on the keyboard are not used in the application.
- When keys need to be recognized as fast as possible, this is usually used for game-type applications programming.
- See the Automatic Power Down (APD) section.

This method will allow an application to know what physical key is pressed only.

- This method will not support silent link activity. Any link activity started by either another unit or a computer will not be detected by the system. Applications must poll for link activity on their own. See the Link Port section later in this chapter.

### How it works

- The system interrupt handler will look for key presses and when one is detected, it will write the scan code for that key to a RAM location. An application will then periodically check that RAM location for a scan code value.
- Interrupts must be enabled for the system to scan the keyboard in the background. This system flag must be reset:

  `indicOnly, (IY + indicFlags)`

  If this flag is set, then the interrupt handler will not scan the keyboard. This flag should only be set when the run indicator needs to be seen and no keyboard inputs are expected. Setting this flag will cause the interrupt service time to be shortened and overall execution faster.

- The [ON] key (É) does not have a scan code assigned to it; the interrupt handler will set a flag if it is pressed. An application must check this flag to handle the [ON] key press.

  Flag: `onInterrupt, (IY + onFlags)`

  This flag should be reset by an application after detecting an [ON] key press. If it is not reset, an application will assume that the [ON] key had been pressed again. The interrupt handler does not reset this flag.

- The scan code values are equated in the include file named TI83plus.inc. Fig. 2.8 below shows the scan codes associated with their keys.

```
                       35       34     33        32         31

                                                      04
                       36       37     38
                                            02                  03

                                                      01
                       30       28     20


                       2F       27     1F    17            0F


                       2E       26    1E     16            0E


                       2D       25    1D     15            0D


                       2C       24    1C     14            0C


                       2B       23    1B     13            0B


                       2A       22    1A     12            0A


                               21     19     11            09
```

Fig. 2.8: Calculator Scan Code (see also the image render of the diagram for the key layout)

Example one: This example will use the Z80 halt instruction to enter into low power mode, and upon waking up, will check:

- if a key had been pressed,
- check for the [ON] key being pressed,
- turn off the run indicator while waiting for a key, and
- disable APD while waiting and re-enable it after.

```asm
anykey:
              RES           indicOnly,(IY+indicFlags)        ; make sure keys are
                                                             ; scanned
              B_CALL        RunIndicOff                      ; turn off run indicator
              RES           onInterrupt,(IY+onFlags)         ; reset On key flag
              RES           apdAble,(IY+apdFlags)            ; turn off APD
anykeylp:
              EI                                             ; turn on interrupts
              HALT                                           ; low power state
              BIT           onInterrupt,(IY+onFLags)         ; On key pressed
              JR            NZ,foundkey                      ; return if yes
;
              CALL          GetCSC                           ; local routine to look
                                                             ; for scan code
              OR            A                                ; if non zero then have
                                                             ; a scan code
              JR            Z,anykeylp                       ; jump if no scan code
                                                             ; present
foundkey:
              SET           apdAble,(IY+apdFlags)            ; turn on APD
              RES           onInterrupt,(IY+onFlags)         ; reset On key flag
              RET
;
GetCSC:
              LD            HL,kbdScanCode
              DI                                             ; interrupts off
              LD            A,(HL)                           ; get possible scan code
              LD            (HL),0                           ; clear out for next
                                                             ; scan
              RES           kbdSCR,(IY+kbdFlags)             ; needed for system
                                                             ; key scan to work
              EI                                             ; interrupts on
              RET
```

Example two: This example will stay in a loop and make calls to read key, which will return:

- Z = 1 if no key found, Z = 0 if a key is detected,
- ACC = scan code of key, 0 = [ON] key
- run indicator will be running, and
- allow APD.

```asm
ex_2:
              B_CALL        RunIndicOn                   ; turn on run indicator
              SET           apdAble,(IY+apdFlags)        ; turn on APD
KeyLoop:
           RES         onInterrupt,(IY+onFLags)   ; reset On key flag
;
; this part of the loop could be modifying the screen with
; animation of some kind, or doing other work while waiting for a key to
; be input.
;
           CALL        readKey                    ; see if key pressed
           JR          Z,KeyLoop                  ; jump if no key found
;
; here we have a key press, ACC = scan code, 0 = on key
;
           OR          A                          ; is it the on key ?
           JP          Z,Handle_On_Key            ; jump if yes
;
           CP          skEnter                    ; enter key scan code ?
           JP          Z,Handle_Enter_key
;
; check for rest of keys that matter ...
;

;
;
readkey:
              RES           indicOnly,(IY+indicFlags)    ; make sure keys are
                                                         ; scanned
              EI                                         ; turn on interrupts
              CALL          GetCSC                       ; local routine to look
                                                         ; for scan code
              BIT           onInterrupt,(IY+onFlags)     ; On key pressed
              JR            Z,notOnkey
;
              LD            A,0                          ; scan code for on key,
                                                         ; Z = 0 from test
              RET
notOnkey:
              OR            A                            ; any scan code found
              RET                                        ; Z = 1 if no key, else
                                                         ; Z = 0
```

## Use the system key read routine, GetKey

This method is used when the alpha and second functions on the keyboard are valid inputs to the applications.

- Unlike polling for scan codes which returns only one value for each key on the keyboard, this routine could possibly return up to four different values for the same key. Depending what key modifiers, alpha and second, may have been activated.
- See the Automatic Power Down (APD) section.
- This method will support silent link activity. Any link activity started by either another unit or a computer will be detected by the system. If the TI GRAPH LINK or TI Connect™ attempts transfer a variable to/from the TI-83 Plus, the application will be shut down. See the following example.
- The pull down menu system is not controlled by this routine — the key value of the menu will be returned but the menu will not activate.

### How it works

- Interrupts must be enabled.
- The [ON] key flag should be reset before calling.

  `onInterrupt, (IY + onFlags)`

- This system flag must be reset:

  `indicOnly, (IY + indicFlags)`

  If this flag is set, the interrupt handler will not scan the keyboard. This flag should only be set when the run indicator needs to be seen and no keyboard inputs are expected. Setting this flag will cause the interrupt service time to be shortened and overall execution faster.

- Make a `B_CALL` to `GetKey`.
- Control remains in `GetKey` until a returnable key entry is pressed, the unit is turned off, or link activity has caused the application to be put away.
- The key presses that are not returned are [ALPHA] and [2nd].
- The key code is returned in the ACC.
- The [ON] key has a key code of 0 and the flag indicating that it was pressed is also set.

  `onInterrupt, (IY + onFlags)`

- The key code returned can be either one or two bytes. The ACC is checked to see if a one or two byte key code is returned.
  There are two values returned that signal a two byte key code:

  `kExtendEcho` and `kExtendEcho2`

  There is a table for each of these keys that list the second byte key values associated with them which can be found in the include file, TI83plus.inc.
  If either of the above values are returned, the second byte of the key code is located in the RAM location `(keyExtend)`.

  For example, the key code for DrawF are the two bytes `kExtendEcho` and `kDrawF`. `GetKey` would return the ACC = `kExtendEcho` and `(keyExtend)` = `kDrawF`.

- Lowercase Alpha keys

  When the following flag is set, consecutive presses of the [ALPHA] key will become the mechanism for lowercase alpha key entry.

  `lwrCaseActive, (IY + appLwrCaseFlag)`

  This flag should be reset when lowercase is not needed. It should also be reset before exiting the application.
  The lowercase alpha keys are two byte key codes with the first byte being `kExtendEcho2`.

For example, use the `GetKey` routine to input only keys A-Z until either [ENTER] or [ON] is pressed.

```asm
Enter_Alphas:
              B_CALL    RunIndicOff                 ; no run indicator
              RES       indicOnly,(IY+indicFlags)   ; make key reads are
                                                    ; done
              B_CALL    DisableApd                  ; no auto power down
keyLoop:
              RES       onInterrupt,(IY+onFlags)    ; clear on pressed
              EI
              B_CALL    GetKey                      ; wait for a key
;
              RES       onInterrupt,(IY+onFlags)    ; clear on pressed
              OR        A                           ; on key ?
              JR        Z,Return                    ; yes return
;
              CP        kEnter
              JR        Z,Return                    ; jump if Enter key
;
              CP        kCapZ+1                     ; possible A-Z
              JR        NC,keyLoop                  ; no ignore
;
              CP        kCapA
              CALL      NC,StoreKey                 ; store it if A-Z
              JR        keyLoop                     ; look for more
;
Return:
              B_CALL    EnableApd                   ; auto power down is
                                                    ; enabled
              RET
```

See the System Routine Documentation for the full details on `GetKey`, `GetCSC`, `RunIndicOn`/`RunIndicOff`, `DisableApd`/`EnableApd`, and related flags/equates in TI83plus.inc (e.g. `kbdScanCode`, `keyExtend`, `skEnter`, `kCapA`/`kCapZ`, `kExtendEcho*`).

Applications should usually rely on the system input routines rather than polling the hardware directly to respect APD, link activity, etc. Direct polling examples above are for cases where speed or specific behavior is required (e.g. games).
