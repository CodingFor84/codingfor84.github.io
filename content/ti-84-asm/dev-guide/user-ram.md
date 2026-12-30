---
title: User RAM
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "32-36"
printedPages: "22-26"
section: User RAM
pageCoverage: "32 from heading User RAM; 33-35 full; 36 until heading Variable Naming Conventions"
flags:
  - "Table 2.9 shipped as cropped SVG (3-row byte-map + drawn arrow from the first DD cell at +2 + caption). An HTML fourth row cannot show that pointer without lying. Crop --bbox 102,462,420,92 includes the Table 2.9 caption, so it is not restated as markdown."
  - "dump_table_grid on PDF 32 jammed 0/+1/T/EXP/DD into the middle cell; row 3 swallowed the caption, T = object type, and Bit/Description. PDF 33 and 35 treat Note boxes as tables and grab the following heading. PDF 34 and 36 have no boxed table. Labeled size/element dumps rebuilt from the page pictures + XML."
  - "Custom font JHDDAG+TT10BCo00 empty glyphs on the EXP minus range; wrote Unicode minus U+2212 as the page picture shows. Prose exponent range of -128 to 127 is a normal hyphen in the XML."
  - "Extra Distiller spaces after TI-83 Plus stripped."
  - "Real/Complex/List/Matrix structures, TI-83 Plus Tokens, and Guidelines for AppVar Usage are purple underlined (H3). Green italic Numeric Based Data Types, Token Based Data Types, Program/Protected/Equation/String structures, Screen Image, Graph Database, and Unformatted AppVar are H2."
  - "GRAPH LINK trademark is custom font JHDDNL+TT10BFo00 (private-use glyph in XML); wrote ™ to match TI Connect™ on the same line and the page picture."
inTextPageRefs:
  - "see Fig. 2.4"
  - "the section on Variable Naming"
  - "See Archiving/Unarchiving"
possibleTypos:
  - "an TI-83 Plus BASIC program"
  - "two byte-size field (Complex List and Matrix)"
  - "other application’s AppVars"
  - "at sometime"
---

# User RAM

User RAM (see Fig. 2.4) is used to store the data structures of variables that are dynamically created. These variables are created by both users and the TI-83 Plus system.

The following sections contain an overall description of TI-83 Plus variable naming conventions, data structures, creation, and accessing.

# Variable Data Structures

## Numeric Based Data Types

This class of data types is built of floating-point numbers, and in some cases, a size field. These data types include Real, Complex, Real List, Complex List, and Matrix.

![Table 2.9: Floating-Point Number Format](images/table-2-9-floating-point-number-format.svg)

`T` = object type where:

| **Bit** | **Description** |
| --- | --- |
| 0 – 4 | 0 if a real variable’s data,<br>`0Ch` if part of a complex variable’s data |
| 5 – 6 | Future use |
| 7 | Mantissa sign — 0 = positive/1 = negative |


|-|-|
| `EXP` = `00h` to `FFh` | `80h` to `FFh` = Exponent of (0) to (128)<br>`7Fh` to `00h` = Exponent of (−1) to (−127) |

`DD` = two digits of the mantissa, two per byte

A floating-point number has a left-justified mantissa (the most significant digit is always the first digit). If the MSD is 0, the TI-83 Plus system assumes it is floating-point 0. A floating-point number has a 14-digit mantissa and an exponent range of -128 to 127. For example:

| **T** | **EXP** | **Mantissa** |
| --- | --- | --- |
| 80 | 82 | 23 45 00 00 00 00 00 = -234.5 |

### Real Data Type Structure

This data type structure is simply a floating-point number with bits 0 – 4 of its sign byte = 0. For example:

```text
80 82 23 45 00 00 00 00 00 = -234.5
```

### Complex Data Type Structure

Complex numbers stored in a variable are two consecutive floating-point numbers, with the first value being the real part and the second value being the imaginary part. Each part of the complex number has bits 0 – 4 of its sign byte = `0Ch`, the complex object value. For example:

```text
8C 82 23 45 00 00 00 00 00
0C 7F 25 00 00 00 00 00 00 = -234.5 + 0.25i
```

::: info Note:
When complex numbers are handled in the `OP1` to `OP6` areas, the real and imaginary parts are not in consecutive RAM locations. They are, however, in consecutive OP registers.
:::

### Real List Data Type Structure

This data type consists of a two-byte size field with the number of elements in the list, followed by a real number for each element in the list. The maximum number of elements is 999. For example, a Real List with two elements, -234.5 and 230 would look like:

|-|-|-|
| size | element number 1 | element number 2 |
| 02 00 | 80 82 23 45 00 00 00 00 00 | 00 82 23 00 00 00 00 00 00 |

The size bytes are stored with the least significant byte first.

### Complex List Data Type Structure

This data type consists of a two byte-size field with the number of elements in the list, followed by a complex number for each element in the list. The maximum number of elements is 999. For example, a complex list with two elements (1,2) and (4,5):

|-|-|-|
| size | element number 1 — real part | element number 1 — imaginary part |
| 02 00 | 0C 80 10 00 00 00 00 00 00 | 0C 80 20 00 00 00 00 00 00 |
| | element number 2 — real part | element number 2 — imaginary part |
| | 0C 80 40 00 00 00 00 00 00 | 0C 80 50 00 00 00 00 00 00 |

### Matrix Data Type Structure

This data type consists of a two byte-size field with the number of columns and rows in the matrix, followed by a real number for each matrix element.

Matrices are stored in row major order, that is, each element of a given row is stored in contiguous RAM. For example, given the following structure:

```text
size bytes                row 1
                          .
                          .
                          .
                          row 2
                          .
                          .
                          .
                          row 3
                          .
                          .
                          .
```

matrix

|-|-|-|
| size | element | |
| 03 02 | 00 80 10 00 00 00 00 00 00 | element (1,1) |
| | 00 80 20 00 00 00 00 00 00 | element (1,2) |
| | 00 80 30 00 00 00 00 00 00 | element (1,3) |
| | 00 80 40 00 00 00 00 00 00 | element (2,1) |
| | 00 80 50 00 00 00 00 00 00 | element (2,2) |
| | 00 80 60 00 00 00 00 00 00 | element (2,3) |

A row or column dimension cannot be 0, and it cannot be greater than 99. If an application creates a matrix with either of these illegal dimensions, the TI-83 Plus system may lock up.

## Token Based Data Types

This class of data types is made up of a size field and tokens that represent TI-83 Plus functions, commands, programming instructions, variable names — essentially anything that can be entered into an TI-83 Plus BASIC program.

### TI-83 Plus Tokens

A token can be comprised of one or two bytes which represents system functions, commands, and variables. Instead of having to store the entire spelling of a function inside a program, the function can be stored as a token that uses only one or two bytes. For most applications, the tokens are only necessary when using variables. This will be explained in the section on Variable Naming.

A list of tokens and their values can be found in the include file, `TI83plus.inc`.

## Program, Protected Program, Equation, New Equation, and String Data Type Structures

All of these data types have the same storage structure — a two-byte size field, the number of bytes for token storage (not the number of tokens), followed by the tokens themselves. For example, if graph equation `Y1` = `LCM(X,5)`, it would be stored as:

| **Size byte** | **Two-byte<br>token<br>LCM** | **(** | **X** | **,** | **5** | **)** |
| --- | --- | --- | --- | --- | --- | --- |
| 07 00 | BB 08 | 10 | 58 | 2B | 35 | 11 |

::: info Note:
New Equation type should be treated like any other equation.
:::

## Screen Image Data Type Structure

There is only one data type for this class of data structures — the `Pict` data type.

This variable’s data is a bit image of a graphic screen minus the bottom row of pixels. It is made up of a two-byte size field, which is always equal to `756d` (`2F4h`) and followed by the 756 bytes. The first byte represents the first eight pixels of the display’s top pixel row. Each successive byte represents the next eight pixels. When the end of a row is reached, the next byte is the first eight pixels of the following row.

**Example:**

|-|-|-|
| size | First 12 bytes is the top row of pixels | |
| F4 02 | 12 34 56 78 09 23 45 98 A3 CB DE 12 | |
| | 70 65 34 98 56 77 09 06 80 C5 4D 00 | Second row of pixels |
| . | | |
| . | | |
| . | | |

## Graph Database Data Type Structure

There is only one data type for this class of data structures — the `GDB` data type.

The variable data is a collection of graph equations, window variables, and mode flags that have been saved.

## Unformatted AppVar Data Type Structure

This data type was created solely for use by applications. It allows you to save and restore a *state* after an application is exited and then re-entered by users.

Since you can put almost anything into an AppVar, the system does not know the format of these variables. The system only shows the amount of memory taken by AppVars. It also allows them to be deleted and to be sent/received through the link port.

The system code does not modify or destroy this memory between one execution of an app and the next.

Users cannot access the contents of an AppVar, but they can delete, archive, and send the contents to another calculator or a computer using TI Connect CE over USB (or the legacy TI Connect™ / TI-83 Plus GRAPH LINK™ software and 2.5 mm cable on older TI-83 Plus units).

### Guidelines for AppVar Usage

- To avoid conflicts with other application’s AppVars, use unique names that tie an AppVar to the application.
- To verify that an application is using an AppVar that is intended for that application, an expected value for the first four bytes of the AppVar should be written when it is created and checked before it is used.

  For example, my application uses AppVars to save some information about different users who have run the application at sometime. When the application is started it will search for all of the AppVars that represent users of the application, and ask the user to choose their AppVar from a list. The application will know which AppVars to display by looking at the first four bytes of the AppVar for a certain set of values. The AppVars that contain the correct first four bytes are assumed to contain user information.
- Applications must make sure that an AppVar that it uses is Unarchived before attempting to modify it. See Archiving/Unarchiving.
