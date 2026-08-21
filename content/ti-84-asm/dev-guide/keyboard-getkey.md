---
title: Use the system key read routine, GetKey.
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "77-80"
printedPages: "67-70"
section: "Use the system key read routine, GetKey."
pageCoverage: "77 from heading Use the system key read routine, GetKey; 78-79 full; 80 until heading Display"
flags:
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
  - "See the Automatic Power Down (APD™) section."
  - "See the following example."
possibleTypos:
  - "Depending what key modifiers"
  - "attempts transfer a variable"
  - "that list the second byte key values"
  - "the key code for DrawF are the two bytes"
  - "; make key reads are"
---

# Use the system key read routine, GetKey.

This method is used when the alpha and second functions on the keyboard are valid inputs to the applications.

- Unlike polling for scan codes which returns only one value for each key on the keyboard, this routine could possibly return up to four different values for the same key. Depending what key modifiers, alpha and second, may have been activated.
- See the Automatic Power Down (APD™) section.
- This method will support silent link activity. Any link activity started by either another unit or a computer will be detected by the system. If the TI GRAPH LINK™ or TI Connect™ attempts transfer a variable to/from the TI-83 Plus, the application will be shut down. See the following example.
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
