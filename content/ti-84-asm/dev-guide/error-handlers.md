---
title: Error Handlers
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "109-111"
printedPages: "99-101"
section: Error Handlers
pageCoverage: "109 from heading Tools and Utilities Layer; 110 full; 111 until heading Nested Error Handlers"
flags:
  - "PDF 109 leftover Link Port omitted (this file starts at TOOLS AND UTILITIES LAYER)"
  - "PDF 111 leftover Nested Error Handlers omitted (heading at top of the page; no Error Handlers body on 111)"
  - "dump_table_grid found no boxed tables on 109-111 (header/footer rules; page 111 rules are Fig. 2.14, not this section)"
  - "AppOnErr / Label shipped as a headerless two-column Markdown table from the page picture (Arial, not Courier)"
  - "Example one / Example two are Arial bold black body (size 17), not teal headings — shipped as bold run-ins"
  - "Example two Compute 1/X sits on its own line after a short first sentence; shipped as a second paragraph (not a wrap)"
  - "Symbol-font bullets written as Markdown -"
  - "Nested Times-Roman en-dash items written as nested Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "config.ts sidebar not updated (explicit instruction)"
possibleTypos:
  - "If an error occurs while the handler is place"
---

# Tools and Utilities Layer

## Error Handlers

Error exception handlers can be set up to capture any system error that occurs while executing a block of code that an error handler is placed around.

- A macro is used to install the error handler:

  |-|-|
  | **`AppOnErr`** | `Label` |

  If your assembler does not support macros, use the following code:

  ```asm
      LD      HL,Label
      CALL    APP_PUSH_ERRORH
  ```

  - `Label` = Location that the Program Counter (`PC`) is set to if a system error occurs.
  - All registers are destroyed, except the Accumulator.
  - Six pushes are made onto the stack. Make sure all the information that is needed from the stack is removed before installing the error handler.
- A macro is also used to remove the error handler:

  **`AppOffErr`**

  If your assembler does not support macros, use the following code:

  ```asm
      CALL    APP_POP_ERRORH
  ```

  The above is used when the error handler is no longer needed and no system error has occurred.

The Stack Pointer (`SP`) must be at the level it was at immediately following the `AppOnErr`. Do not call a routine to set the error handler and then remove it outside of that routine.

- If an error occurs while the handler is place:

  - The system restores the `SP`, the Floating Point Stack, and the Operator Stack back to their levels when the handler was initiated.
  - The error handler is removed from the stack.
  - The `PC` is set to the `Label` specified when the handler was initiated and execution begins there. The Accumulator contains the error code for the error that tripped the handler.
  - At this point, the Application can:
    - Ignore the error.
    - Display its own error message.
    - Do some clean up and let the system report the error.
    - Modify the error code to remove the GoTo option and have the system report the error with only a Quit option.

**Example one:**

Do not allow the error to be reported by the TI-83 Plus. Compute 1/X and return `CA` = 0 if no error, otherwise return `CA` = 1.

```asm
    AppOnErr My_Err_handle
;
    B_CALL  RclX            ; OP1 = (X)
    B_CALL  FPRecip         ; 1/OP1,
;
; If no error then returns from the call
;
    AppOffErr               ; remove the error handler
    OR      A               ; CA = 0 for no error
    RET
;
; control comes here if X = 0 and generates an error
;
My_Err_handle:
    SCF                     ; CA = 1 for error
    RET
```

**Example two:**

Allow the error to be reported by the TI-83 Plus, but remove the **GoTo** option.

Compute 1/X.

```asm
    AppOnErr My_Err_handle
;
    B_CALL  RclX            ; OP1 = (X)
    B_CALL  FPRecip         ; 1/OP1,
;
; If no error then returns from the call
;
    AppOffErr               ; remove the error handler
    RET
;
; control comes here if X = 0 and generates an error, ACC = error code
;
My_Err_handle:
    RES     7,A             ; bit 7 of error code controls GoTo
                            ; option
    B_JUMP  JError          ; trip the error with no GoTo option
```
