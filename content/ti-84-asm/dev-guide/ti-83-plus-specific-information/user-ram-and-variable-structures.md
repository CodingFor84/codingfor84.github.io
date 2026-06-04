---
title: User RAM and Variable Structures
chapterNumber: 2
sourcePages: "22-33"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# User RAM and Variable Structures

## User RAM

User RAM (see Fig. 2.4) is used to store the data structures of variables that are dynamically created. These variables are created by both users and the TI-83 Plus system.

The following sections contain an overall description of TI-83 Plus variable naming conventions, data structures, creation, and accessing.

## Variable Data Structures

The source divides variable data into several families.

### Numeric Based Data Types

This class of data types is built of floating-point numbers, and in some cases, a size field. These data types include Real, Complex, Real List, Complex List, and Matrix.

| 9 Bytes |  |
| --- | --- |
| `0` `+1` `+2` `+3` `+4` `+5` `+6` `+7` `+8` | `T EXP DD DD DD DD DD DD DD` |

Table 2.9: Floating-Point Number Format

T = object type where:

| Bit | Description |
| --- | --- |
| 0 - 4 | 0 if a real variable's data, 0Ch if part of a complex variable's data |
| 5 - 6 | Future use |
| 7 | Mantissa sign -- 0 = positive/1 = negative |

EXP = `00h` to `FFh`

`80h` to `FFh` = Exponent of (0) to (128)

`7Fh` to `00h` = Exponent of (-1) to (-127)

DD = two digits of the mantissa, two per byte

### Real Data Type Structure

This data type structure is simply a floating-point number with bits 0 - 4 of its sign byte = 0. For example:

80 82 23 45 00 00 00 00 00 = -234.5

### Complex Data Type Structure

Complex numbers stored in a variable are two consecutive floating-point numbers, with the first value being the real part and the second value being the imaginary part. Each part of the complex number has bits 0 - 4 of its sign byte = 0Ch, the complex object value. For example:

8C 82 23 45 00 00 00 00 00
0C 7F 25 00 00 00 00 00 00 = -234.5 + 0.25i

Note: When complex numbers are handled in the OP1 to OP6 areas, the real and imaginary parts are not in consecutive RAM locations. They are, however, in consecutive OP registers.

## Variable Naming Conventions

Variable Name Spellings and Predefined Variable Names are covered in the source after the data-structure description.

Key subsections that should remain separately reviewable in the final conversion include:

- Variable Name Spellings
- Predefined Variable Names
- User-Defined Variable Names
- Programs, lists, application variables, matrices, and string naming patterns

## First-Pass Scope

This page is intentionally narrower than the full source chapter so the variable-structure rules can be reviewed before the later pages on creating, storing, recalling, deleting, archiving, and manipulating variables are converted.
