---
title: Display
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "80-85"
printedPages: "70-75"
section: Display
pageCoverage: "80 from heading Display; 81-84 full; 85 until heading Formatting Numeric Values for Display"
flags:
  - "Home Screen Display Mapping and Pen Display Mapping are black bold Symbol-bullet items, not gold/green/blue or underlined heads. Nested Two bytes of RAM / Font(s) / Text formatting / Entry Points are the same. Shipped as nested bold list items, not H3."
  - "dump_table_grid found no boxed tables on 80-83 or 85 (header/footer rules). PDF 84 Table 1 is the two Note boxes (3 one-column rows including the gap); they are boxes, not tables."
  - "Fig. 2.9 is the pdfimages bitmap (528x180). Caption is page text, not in the bitmap — kept as a markdown line. Not recropped (non-white starts at 0,0; 8px right / 3px bottom). crop_figure --suggest 114,195,337,199 clipped columns 14-15."
  - "Fig. 2.10 is drawn (pdfimages empty on PDF 83). Crop --bbox 108,147,430,196 includes the penRow side box and the Fig. 2.10 caption; caption not restated. --suggest 130,147,407,202 clipped the left rule of the penRow box and picked up the next heading."
  - "5x7 on these pages is Arial ASCII x (no empty custom-font glyph). Left as 5x7, not 5×7."
  - "Page 84 nested bullets are empty glyphs in font JHDOBK+TT10D9o00; wrote Markdown - (did not guess the shape). Pen Display Mapping children use Times New Roman en-dash bullets; also -."
  - "Flag-equate lines hang further right than the option sentence (XML left 270 vs 243). Flattened to the option item text column so they are not a code block."
  - "PDF 85 leftover Formatting Numeric Values for Display omitted"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet"
inTextPageRefs:
  - "See the Graphing and Drawing section also."
  - "See the Run Indicator section"
  - "See the Display Utility Routines section."
  - "See the Formatting Numeric Values for Display section."
  - "See the System Routine Documentation"
possibleTypos:
  - "without updated cursor position (PutMap)"
  - "Positions the cursor and display a numeric value (OutputExpr)"
  - "upper left most pixel"
  - "and display it at the current pen location (DispOP1A)"
---

# Display

There are two methods to access the TI-83 Plus display.

- Using system routines for displaying characters, points, lines, etc.
- Writing directly to the display driver that controls what is displayed (advanced).

::: info Note:
See the Graphing and Drawing section also.
:::

## Displaying Using System Routines

::: warning WARNING:
Most of the TI-83 Plus system display routines will disable interrupts which results in no keyboard scans, run indicator updates, APD, or cursor updates. Applications must re-enable interrupts (**`EI`**), if needed.
:::

## Display Utility Routines

|-|-|
| **`ClrLCD`** | Clears the display. The split screen setting is checked to determine how much of the display to clear. |
| **`ClrLCDFull`** | Clears the entire display while ignoring the split screen setting. |
| **`ClrScrn`** | Clears the display and the text shadow buffer. The split screen setting is checked to determine how much of the display and buffer to clear. |
| **`ClrScrnFull`** | Clears the display and the text shadow buffer while ignoring the split screen setting. |
| **`ClrTxtShd`** | Clears the entire text shadow buffer. |
| **`SaveScreen`** | Copies a bit image of the current display to RAM. |
| **`DisplayImage`** | Displays a bit map image. |
| **`RunIndicOff`** | Disables the run indicator located in the upper right corner of the display. See the Run Indicator section for further information. |
| **`RunIndicOn`** | Enables the run indicator located in the upper right corner of the display. See the Run Indicator section for further information. |

## Displaying Text

The display is made up of 64 rows of 96 pixels. The TI-83 Plus has two sets of routines that display text. The difference between the two sets of routines is how the text position in the display is specified. The following are two distinct mappings of the display, home screen and pen display.

- **Home Screen Display Mapping**

  This mapping corresponds to the positioning of text that the home screen context uses. The display is mapped out to eight rows of 16 characters.

  ![Fig. 2.9: Home Screen Display Mapping](images/fig-2-9-home-screen-display-mapping.png)

  **Fig. 2.9:** Home Screen Display Mapping {.caption}

  - **Two bytes of RAM are used to position text written:**
    - `(curRow)` = row coordinate (0 – 7)
    - `(curCol)` = column coordinate (0 – 15d)
  - **Font**
    - 5 (width) x 7 (height) (pixels) large characters
  - **Text formatting**
    - **Reverse video:**
      Display all text written in reverse video:
      `textInverse`, (`IY` + `textFlags`); default = 0
    - **Auto scroll:**
      If the bottom of the screen is reached:
      `appAutoScroll`, (`IY` + `appFlags`); default = 0
    - **Echo characters to a RAM buffer:**
      ***`textShadow`*** is a RAM buffer of 128 bytes, one byte for each character location. As characters are sent to the display, character font codes will be written to corresponding locations in this buffer. This can be used to restore display contents quickly when using Home Screen Display Mapping text routines:
      **`appTextSave`**, (`IY` + `appFlags`); default = 1
    - **Preclear character space before writing a character:**
      This option is used when text is written to the same location alternating between reverse/normal video:
      **`preClrForMode`**, (`IY` + `newDispF`); default = 0
    - **All of these settings remain until you change them.** Applications need to manage their state, if they are changed.
  - **Entry Points**

    |-|-|
    | **`PutMap`** | Displays a single character without updated cursor position. |
    | **`PutC`** | Displays a single character and advances the cursor position. |
    | **`PutS`** | Displays a zero (0) terminated string stored in RAM and updates the cursor position. |
    | **`PutPS`** | Displays a string stored in RAM with its length being the first byte and updates the cursor position. |
    | **`DispHL`** | Displays the value stored in `HL`. |
    | **`ClrTxtShd`** | Clears the text shadow buffer. |
    | **`EraseEOL`** | Writes spaces from (`curCol`) to end of the line. |
    | **`OutputExpr`** | Positions the cursor and display a numeric value, a string, or an equation. |
    | **`PutTokString`** | Displays a function token’s string. |

    ::: info Note:
    The **`PutS`** routine can be used without first copying strings to RAM by coding a local version of the routine in the application. See the System Routine Documentation for the source code to this routine.
    :::

  See the Display Utility Routines section.
  See the Formatting Numeric Values for Display section.
  See the System Routine Documentation for more details.

- **Pen Display Mapping**

  This mapping is based on individual pixel locations. It is used mainly in the graph context for displaying text on a graph, but is also used in the statistics edit context to display list elements. The display is mapped out to 64 rows of 96 pixels.

  ![Fig. 2.10: Pen Display Mapping](images/fig-2-10-pen-display-mapping.svg)

  - **Two bytes of RAM are used to position text written:**
    - `(penCol)` = column coordinate (0 – 95d)
    - `(penRow)` = row coordinate (0 – 63d)
    The pen location specified represents the upper left most pixel of the character being displayed.
  - **Fonts**
    - 5 (width) x 7 (height) (pixels) large characters.
    - 6/7 pixel high by variable-width small characters.
    - Application defined custom characters.
  - **Text formatting**
    - **Reverse video:**
      Display all text written in reverse video:
      **`textInverse`**, (`IY` + `textFlags`); default = 0
    - **Write to Graph backup buffer:**
      The output can be directed to either the display, or the graph backup buffer, ***`plotSScreen`***.
      **`textWrite`**, (`IY` + `sGrFlags`) = 1 to write to buffer; default = 0
    - **Use 5x7 large font:**
      The default is to use the small variable width font. Set the below flag to use the large 5x7 font.
      **`fracDrawLFont`**, (`IY` + `fontFlags`); default = 0
    - **Erase the line below the character being displayed:**
      This applies to the small variable width font only. Do not set this flag if the row of pixels below the character being displayed is off of the display.
      **`textEraseBelow`**, (`IY` + `textFlags`); default = 0.
    - **Display an application defined custom character:**
      This option is only used with the **`UserPutMap`** routine.
      **`customFont`**, (`IY` + `fontFlags`)
    - **All of these settings remain until you change them.** Applications need to manage their state, if they are changed.
  - **Entry Points**

    |-|-|
    | **`VPutMap`** | Displays either a small variable width or large 5x7 character at the current pen location and updates `penCol`. |
    | **`VPutS`** | Displays a zero (0) terminated string, using either small or large characters and updates `penCol`. |
    | **`VPutSN`** | Displays a string whose length is the first byte using either small or large characters and updates `penCol`. |
    | **`VPutBlank`** | Displays a space character at the current pen location using the small or large font and updates `penCol`. |
    | **`DispOP1A`** | Rounds a floating-point number to the current fix setting and display it at the current pen location. Uses either the small or large characters and updates `penCol`. |
    | **`SStringLength`** | Returns the width in pixels of a string using the small font. |
    | **`SFont_Len`** | Returns the width in pixels of a character using the small font. |
    | **`UserPutMap`** | Displays a character defined by an application at the current pen location and updates `penCol`. |

    ::: info Note:
    The **`VPutS`** and **`VPutSN`** routines can be used without first copying strings to RAM by coding a local version of the routines in the application. See the System Routine Documentation for the source code to these routines.
    :::

    ::: info Note:
    The space character for the small font is only one pixel wide. Applications may want to use two space characters to separate words, in strings to be displayed using the small font.
    :::

    See the Display Utility Routines section.
    See the Formatting Numeric Values for Display section.
    See the System Routine Documentation for more details.
