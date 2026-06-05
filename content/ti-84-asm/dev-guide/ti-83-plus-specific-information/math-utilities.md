---
title: Math Utilities
chapterNumber: 2
sourcePages: "102-108"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Math Utilities

This section covers the Floating-Point Math, Miscellaneous Math, Complex Math, and Other Math Functions available in the Tools and Utilities layer.

## Floating-Point Math

Basic FP operations (add, sub, mul, div, etc.). Many routines operate on the OP registers or FPS.

## Miscellaneous Math Functions

Including trig, hyperbolic, powers, logs, etc.

## Floating-Point Math Functions that Output Complex Results

Some functions can produce complex results depending on inputs/mode.

## Complex Math

Dedicated routines for complex arithmetic.

## Other Math Functions

Additional math helpers.

## Function Evaluation

### Parse Routine

The equation parser / evaluator.

See the tables in the source (2.17–2.20 or so) for the lists of specific functions.

Because these are extensive tables of routine names, applications will usually use the equates from TI83plus.inc and call via B_CALL or RST. For a complete reference of every entry point, parameters, and side effects, see the separate System Routine Documentation that accompanies this guide.

Key categories are listed here for quick scanning; full details are in the include file and routine docs.
