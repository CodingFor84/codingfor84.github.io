---
title: Display
chapterNumber: 2
sourcePages: "71-84"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Display

There are two methods to access the TI-83 Plus display.

- Using system routines for displaying characters, points, lines, etc.
- Writing directly to the display driver that controls what is displayed (advanced).

::: info Note
See the Graphing and Drawing section also.
:::

## Displaying Using System Routines

**WARNING:** Most of the TI-83 Plus system display routines will disable interrupts which results in no keyboard scans, run indicator updates, APD, or cursor updates. Applications must re-enable interrupts (EI), if needed.

### Display Utility Routines

| Routine | Description |
| --- | --- |
| `ClrLCD` | Clears the display. The split screen setting is checked to determine how much of the display to clear. |
| `ClrLCDFull` | Clears the entire display while ignoring the split screen setting. |
| `ClrScrn` | Clears the display and the text shadow buffer. The split screen setting is checked to determine how much of the display and buffer to clear. |
| `ClrScrnFull` | Clears the display and the text shadow buffer while ignoring the split screen setting. |
| `ClrTxtShd` | Clears the entire text shadow buffer. |
| `SaveScreen` | Copies a bit image of the current display to RAM. |
| `DisplayImage` | Displays a bit map image. |
| `RunIndicOff` | Disables the run indicator located in the upper right corner of the display. See the Run Indicator section for further information. |
| `RunIndicOn` | Enables the run indicator located in the upper right corner of the display. See the Run Indicator section for further information. |

### Displaying Text

The display is made up of 64 rows of 96 pixels. The TI-83 Plus has two sets of routines that display text. The difference between the two sets of routines is how the text position in the display is specified. The following are two distinct mappings of the display, home screen and pen display.

#### Home Screen Display Mapping

This mapping corresponds to the positioning of text that the home screen context uses. The display is mapped out to eight rows of 16 characters.

(See Fig. 2.9: Home Screen Display Mapping — the 8x16 character grid.)

- Two bytes of RAM are used to position text written:
  - `(curRow)` = row coordinate (0 – 7)
  - `(curCol)` = column coordinate (0 – 15d)
- Font
  - 5 (width) x 7 (height) (pixels) large characters
- Text formatting
  - Reverse video: Display all text written in reverse video: `textInverse, (IY + textFlags)` (default = 0)
  - Auto scroll: If the bottom of the screen is reached...

(Additional details on the pen display mapping (Fig. 2.10), `VPutS`/`VPutMap` etc. coordinate system, and specific text routines follow the same structure in the source.)

## Formatting Numeric Values for Display

Entry points for formatting reals, complexes, etc. (see the command values and related routines; Fig. 2.11 in source for reference).

## Modifying Display Format Settings

Flags and routines for fixed/float, number of decimals, etc. (see `fmtFlags`, `fmtReal`/`fmtSci` etc. in the system flags and display sections).

## Writing Directly to the Display Driver

Low-level access after setting X/Y coordinates.

- Reading the Display Driver After Setting X or Y Coordinates.

## Contrast Control

Routines to get/set contrast (user can also adjust with y} / † in some contexts; see `GetKey` interaction).

## Split Screen Modes

Horizontal and vertical split (graph + text or two graphs).

See also Graphing and Drawing for interaction with graph screen in split modes.

For the full list of display related routines (PutS, PutC, VPutS, VPutMap, PxlOn/Off/Change/Test, Line, etc.) and flags (textFlags, plotFlags, graphFlags, etc.), see the System RAM Areas table, the include file TI83plus.inc, and the System Routine Documentation.

**Note on images:** Fig. 2.9 (Home Screen Display Mapping), Fig. 2.10 (Pen Display Mapping), and related contrast/split diagrams are referenced in the source on these pages. Use the pdf-render.sh + pdf-crop-diagram.sh workflow to produce clean embeds (similar to Fig. 2.7, 2.6 etc.).
