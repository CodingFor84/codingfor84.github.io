---
title: Reading the Display Driver After Setting X or Y Coordinates
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "89-93"
printedPages: "79-83"
section: Reading the Display Driver After Setting X or Y Coordinates
pageCoverage: "89 from heading Reading the Display Driver After Setting X or Y Coordinates; 90-92 full; 93 until heading Graphing and Drawing — What’s the difference?"
flags:
  - "PDF 89 starts at this heading; no body leftover above it. Writing to the display driver RAM bullet after the dummy-read listing is included here (it continues onto PDF 90)."
  - "PDF 93 leftover Graphing and Drawing — What’s the difference? (Drawing, Graphing, utility routines) omitted"
  - "dump_table_grid found no boxed tables on 89-93 (header/footer rules plus Note boxes); pdfimages -list empty"
  - "PDF 91 keycaps are font JHDPFN+TT10DEo00, not in settings.md key map. Extracted y (U+0079), } (U+007D), dagger † (U+2020). Page picture is 2nd, up-arrow, down-arrow; shipped as kbd from the PNG, not from the letter codes."
  - "CALL Lcd_busy_2 on PDF 89 kept with capital L as in the PDF (other calls are lcd_busy_2)"
  - "PDF 92 comment in 6th byte uses a Courier superscript th; shipped as 6th inside the asm fence (no HTML inside fences)"
  - "Note boxes are ::: info Note:; PDF has two spaces after Note:"
  - "plotSScreen is bold italic Arial; GetKey is bold Arial; shipped with backticks plus that emphasis"
  - "Symbol-font bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped (headers/footers)"
  - "Curly apostrophe U+2019 kept in system’s"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
inTextPageRefs: []
possibleTypos:
  - "CALL Lcd_busy_2"
  - "the systems contrast RAM value"
  - "the systems contrast value must be updated"
---

# Reading the Display Driver After Setting X or Y Coordinates

A dummy read needs to be done after setting either the x or y coordinate of the driver if one wants to read from the driver. For example, read nine bytes of data from the display starting in LCD row 5, column 1, to `OP1`.

```asm
    LD      A,85h
    CALL    lcd_busy_2
    OUT     (lcdinstport),A     ; set X to row 5
;
    LD      A,07h
    CALL    lcd_busy_2
    OUT     (lcdinstport),A     ; set Y auto increment mode
;
    CALL    lcd_busy_2
    LD      A,21h
    OUT     (lcdinstport),A     ; set Y to column 1
;
    LD      B,9                 ; number of bytes to read
    LD      HL,OP1
    CALL    lcd_busy_2
    IN      A,(lcddataport)     ; dummy read since we changed
                                ; X, Y position
Loop:
    CALL    lcd_busy_2
    IN      A,(lcddataport)     ; read byte, auto increment Y
;
    LD      (HL),A
    INC     HL
    DJNZ    Loop
;
    LD      A,05h
    CALL    Lcd_busy_2
    OUT     (lcdinstport),A     ; set X auto increment mode
```

- Writing to the display driver RAM

  ```asm
      CALL    lcd_busy_2
      OUT     (lcddataport),A     ; write byte to disp
  ```

  For example, write the contents of the graph backup buffer, ***`plotSScreen`***, to the display.

  ```asm
      DI
      LD      HL,plotSScreen
      LD      B,64
      LD      A,07h
      CALL    lcd_busy_2
      OUT     (lcdinstport),A     ; set to y INC mode
      LD      A,7fh               ; first row
  ;
  ; new row
  ;
  loop1:
      PUSH    BC                  ; save number rows left to copy
      INC     A                   ; move to next row
      LD      (curXRow),A         ; save new row
      CALL    lcd_busy_2
      OUT     (lcdinstport),A     ; set new x
      LD      A,20h
      CALL    lcd_busy_2
      OUT     (lcdinstport),A     ; set to first column
      LD      B,12                ; 12 columns
  loop2:
      LD      A,(HL)              ; get source
      INC     HL
      CALL    lcd_busy_2
      OUT     (lcddataport),A     ; write to disp
      DJNZ    loop2               ;
  ;
  ; row done
  ;

      POP     BC                  ; get number rows left
      LD      A,(curXRow)
      DJNZ    loop1               ; decrease number left, jump if
                                  ; not done
  ;
      LD      A,05h
      CALL    lcd_busy_2
      OUT     (lcdinstport),A     ; set to x INC mode
      EI
      RET
  ```

## Contrast Control

Adjusting the contrast setting of the display from an application can be done in two ways.

- Executing the system **`GetKey`** routine will allow normal adjusting of the contrast by the user, using the <kbd>2nd</kbd> <kbd>▲</kbd> and <kbd>▼</kbd> keyboard keys.
- The display driver controls the contrast level of the display. Applications can send a new contrast setting to the display driver.

  Below is an example of how to send a contrast setting command to the display driver.

  ```asm
  ;
  ; accumulator = valid contrast value 18h to 3Fh
  ;
  ; let us set the contrast to its darkest

      LD      A,3Fh
      OR      0C0h                ; or in LCD contrast command
      CALL    lcd_busy_2          ; delay for LCD driver
      OUT     (lcdinstport),A     ; set contrast
      RET
  ```

  ::: info Note:
  Adjusting the contrast in this manner will not affect the systems contrast RAM value. The new contrast setting will only be in effect temporarily. In order to make the new setting permanent the systems contrast value must be updated. The system’s contrast value ranges from 0 to `27h`, and is stored in RAM location `(contrast)`. Display driver setting minus `18h` = `(contrast)`.
  :::

## Split Screen Modes

The TI-83 Plus has three mode settings that define the size of the display, Full screen, Horizontal split and Graph-Table (vertical split). All of the system display writing and graph utility routines adjust for the current split mode setting.

Applications need to be aware of the current split screen setting and take steps to ensure that the current setting will not alter the intended output to the display.

Applications that do not intend to take advantage of a split screen have two ways to avoid problems.

- Temporarily change the screen setting to full screen and then reset it. This option is chosen if an application wants to retain the current split screen setting after completion.

  The current split screen settings are saved in some application defined RAM locations (six bytes in length). Then the setting is changed to full screen mode. The application must restore the original split screen settings back to the input state upon completion. The following routines will save the current split screen setting and restore it.

  ```asm
  setTofull:
      LD      HL,YOffset          ; address of split
                                  ; attributes
      LD      DE,savevals         ; app defined RAM
                                  ; location to save
      LD      BC,5                ; save first 5 bytes
      LDIR                        ; save split
                                  ; attributes
  ;
      LD      A,(IY+sGrFlags)     ; split flags ->
                                  ; ACC
      LD      (DE),A              ; save split flags
                                  ; in 6th byte
  ;
      RES     grfSplit,(IY+sGrFlags)
      RES     vertSplit,(IY+sGrFlags) ; set flags to
                                  ; Full screen
  ;
      B_CALL  SetNorm_Vals        ; screen attributes
                                  ; to full
      SET     grfSplitOverride,(IY+sGrFlags)
      RET
  ;

  rstrYOffset:
      RES     grfSplitOverride,(IY+sGrFlags)
      LD      DE,YOffset
      LD      HL,savevals
      LD      BC,5
      LDIR                        ; restore input
                                  ; screen attributes
      LD      A,(HL)              ; get input split
                                  ; flags
      LD      (IY+sGrFlags),A     ; restore
      RET
  ```

- Change the split screen mode to full screen mode without restoring it back to the input setting.

  ```asm
      B_CALL  ForceFullScreen
  ```

::: info Note:
The `B_CALL` routine was not used in the first option above so that the graph would not be marked dirty. If the split screen mode is not temporarily changed, the graph needs to be marked as dirty so it will reflect the new screen size. Example one restores the input setting, so no regraph is necessary. It is entirely up to the application if causing the regraph is a concern or not.
:::
