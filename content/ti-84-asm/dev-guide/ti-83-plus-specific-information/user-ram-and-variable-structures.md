---
title: User RAM and Variable Structures
chapterNumber: 2
sourcePages: "22-26"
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

A 9-byte floating-point format is used:

| 0 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T | EXP | DD | DD | DD | DD | DD | DD | DD |

Table 2.9: Floating-Point Number Format

T = object type where:

| Bit | Description |
| --- | --- |
| 0–4 | 0 if a real variable’s data, 0Ch if part of a complex variable’s data |
| 5–6 | Future use |
| 7 | Mantissa sign — 0 = positive/1 = negative |

EXP = `00h` to `FFh`  
`80h` to `FFh` = Exponent of (0) to (128)  
`7Fh` to `00h` = Exponent of (-1) to (-127)  

DD = two digits of the mantissa, two per byte. First byte of mantissa noted in diagram.

A floating-point number has a left-justified mantissa (the most significant digit is always the first digit). If the MSD is 0, the TI-83 Plus system assumes it is floating-point 0. A floating-point number has a 14-digit mantissa and an exponent range of -128 to 127. For example:

```
T     EXP Mantissa
80 82      23 45 00 00 00 00 00 = -234.5
```

### Real Data Type Structure

This data type structure is simply a floating-point number with bits 0 – 4 of its sign byte = 0. For example:

80 82 23 45 00 00 00 00 00 = -234.5

### Complex Data Type Structure

Complex numbers stored in a variable are two consecutive floating-point numbers, with the first value being the real part and the second value being the imaginary part. Each part of the complex number has bits 0 – 4 of its sign byte = 0Ch, the complex object value. For example:

```
8C 82 23 45 00 00 00 00 00
0C 7F 25 00 00 00 00 00 00 = -234.5 + 0.25i
```

::: info Note
When complex numbers are handled in the OP1 to OP6 areas, the real and imaginary parts are not in consecutive RAM locations. They are, however, in consecutive OP registers.
:::

### Real List Data Type Structure

This data type consists of a two-byte size field with the number of elements in the list, followed by a real number for each element in the list. The maximum number of elements is 999. For example, a Real List with two elements, -234.5 and 230 would look like:

```
size    | element number 1               | element number 2
02 00 80 82 23 45 00 00 00 00 00 00 82 23 00 00 00 00 00 00
```

The size bytes are stored with the least significant byte first.

### Complex List Data Type Structure

This data type consists of a two byte-size field with the number of elements in the list, followed by a complex number for each element in the list. The maximum number of elements is 999. For example, a complex list with two elements (1,2) and (4,5):

```
size     | element number 1 — real part    | element number 1 — imaginary part
02 00 0C 80 10 00 00 00 00 00 00 0C 80 20 00 00 00 00 00 00

         | element number 2 — real part    | element number 2 — imaginary part
         0C 80 40 00 00 00 00 00 00 0C 80 50 00 00 00 00 00 00
```

### Matrix Data Type Structure

This data type consists of a two byte-size field with the number of columns and rows in the matrix, followed by a real number for each matrix element.

Matrices are stored in row major order, that is, each element of a given row is stored in contiguous RAM. For example, given the following structure:

```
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
         matrix
         size     | element
         03 02 00 80 10 00 00 00 00 00 00             element (1,1)
               00 80 20 00 00 00 00 00 00             element (1,2)
               00 80 30 00 00 00 00 00 00             element (1,3)
               00 80 40 00 00 00 00 00 00             element (2,1)
               00 80 50 00 00 00 00 00 00             element (2,2)
               00 80 60 00 00 00 00 00 00             element (2,3)
```

A row or column dimension cannot be 0, and it cannot be greater than 99. If an application creates a matrix with either of these illegal dimensions, the TI-83 Plus system may lock up.

## Variable Naming Conventions

See the separate page on Variable Naming Conventions for details on predefined names (A-Z, lists L1-L6, matrices, equations, strings, pictures, GDBs, Ans) and user-defined naming rules for lists, programs, and AppVars.
