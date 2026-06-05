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

The display is a major part of the Drivers layer. Applications use a combination of system routines for text, numbers, and direct pixel/ command access.

## Displaying Using System Routines

### Display Utility Routines

Routines for clearing, scrolling, etc.

### Displaying Text

Routines like `PutS`, `PutC`, `VPutS`, `VPutMap` etc.

See Fig. 2.9: Home Screen Display Mapping and Fig. 2.10: Pen Display Mapping for coordinate systems (text vs pixel/pen).

## Formatting Numeric Values for Display

Entry points for formatting reals, complexes, etc. (Fig. 2.11 Command Values?).

## Modifying Display Format Settings

Flags and routines for fixed/float, number of decimals, etc.

## Writing Directly to the Display Driver

Low-level access after setting X/Y coordinates.

- Reading the Display Driver After Setting X or Y Coordinates (p80).

## Contrast Control

Routines to get/set contrast.

## Split Screen Modes

Horizontal and vertical split (graph + text or two graphs).

See also Graphing and Drawing for interaction with graph screen in split modes.

For full list of display related routines and flags (textFlags, plotFlags, etc.), see the System RAM Areas and the include file.
