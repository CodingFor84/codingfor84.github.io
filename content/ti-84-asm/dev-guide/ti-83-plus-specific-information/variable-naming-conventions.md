---
title: Variable Naming Conventions
chapterNumber: 2
sourcePages: "26-33"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Variable Naming Conventions

The OP registers are used to input variable names for many system routines.
They are used here to illustrate variable naming conventions.

Every variable name is a nine-byte entry that is moved in and out of system routines.
All of the utility routines that move floating-point numbers in RAM can be used to move variable names.

## Variable Name Format

The general format of variable names is illustrated here using OP1.

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T | Variable Name |  |  |  |  |  |  |  |

Table 2.10: Variable Name Format

T = object type where:

| Bit Flag | Description |
| --- | --- |
| 0 - 4 | Object Type |
| 5 | Future use |
| 6 | Future use |
| 7 | Future use |

* See also: Symbol Table Structure

Every variable name has associated with it an object (data) type, which is always stored in the first byte of the variable name format.

| Object Type Value | Object Type | Object Type Equate |
| --- | --- | --- |
| 00h | Real | RealObj |
| 01h | List | ListObj |
| 02h | Matrix | MatObj |
| 03h | Equation | EquObj |
| 04h | String | StrngObj |
| 05h | Program | ProgObj |
| 06h | Protected Program | ProtProgObj |
| 07h | Picture | PictObj |
| 08h | Graph Database | GDBObj |
| 0Bh | New EQU Obj | NewEquObj |
| 0Ch | Complex Obj | CplxObj |
| 0Dh | Complex List Obj | CListObj |
| 14h | Application Obj | AppObj |
| 15h | AppVar Obj | AppVarObj |
| 17h | Group Obj | GroupObj |

Note: To check the type of a variable name in OP1, use the system routine CkOP1Real, which places the type value from OP1 into the accumulator.

```asm
B_CALL          CkOP1Real        ; type of OP1 to ACC
CP              CListObj         ; see if complex list
```

## Variable Name Spellings

There are two classes of variable names for the TI-83 Plus -- predefined and user defined. All variables are comprised of TI-83 Plus tokens, which are part of the include file, TI83plus.inc.

## Predefined Variable Names

These variable's names are fixed by the TI-83 Plus and can only have a predetermined data type.

### Variables: A - Z and Theta

These variables can only be of type RealObj or CplxObj.

They are all spelled with one token, tA to tTheta, followed by two zeros.

Example: Real Variable A

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RealObj | tA | 00 | 00 | ? | ? | ? | ? | ? |

00h       41h

Example: Complex Variable

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CplxObj | tTheta | 00 | 00 | ? | ? | ? | ? | ? |

0Ch       5Bh

### List Variables: L1 - L6

These variables can be either ListObj or CListObj.

They are all spelled with two tokens followed by one zero.

The first token of the name is tVarLst, which labels it as a list variable name. The second token signifies which predefined list name it is, tL1 - tL6.

Example: Complex List Variable L3

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CListObj | tVarLst | tL3 | 00 | ? | ? | ? | ? | ? |

0Dh     5Dh         02h

Note: Lists can also be user-defined, see section entitled User-Defined Variable Names in this chapter.

### Matrix Variables: [A] - [J]

These variables can only be type MatObj.

They are all spelled with two tokens followed by one zero.

The first token of the name is tVarMat, which labels it as a matrix variable name. The second token signifies which predefined matrix name it is, [A] - [J].

Example: Matrix Variable [J]

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MatObj | tVarMat | tMatJ | 00 | ? | ? | ? | ? | ? |

02h      5Ch        09h

### Equation Variables: Y1 - Y0, X1t - X6t, Y1t - X1t, r1 - r6, u(n), v(n), w(n)

These variables can be type EquObj or NewEquObj.

They are all spelled with two tokens followed by one zero.

The first token of the name is tVarEqu, which labels it as an equation variable name.
The second token signifies which predefined equation name it is:

tY1 - tY0                   for Y1 - Y0

tX1T - tX6T                 for X1t - X6t

tY1T - tY6T                 for Y1t - Y6t

tR1 - tR6                   for r1 - r6

tun                         for u(n)

tvn                         for v(n)

twn                         for W(n)

Example: Function Equation Variable Y6

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EquObj | tVarEqu | tY6 | 00 | ? | ? | ? | ? | ? |

03h        5Eh                   05h

Example: Parametric Equation Variable Y6t

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EquObj | tVarEqu | tY6T | 00 | ? | ? | ? | ? | ? |

03h                         5Eh      2Bh

Example: Polar Equation Variable r1

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EquObj | tVarEqu | tR1 | 00 | ? | ? | ? | ? | ? |

03h                         5Eh  40h

Example: Sequence Equation Variable w(n)

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EquObj | tVarEqu | twn | 00 | ? | ? | ? | ? | ? |

03h                     5Eh  82h

### String Variables: Str1 - Str0

These variables can only be type StrngObj.

They are all spelled with two tokens followed by one zero.

The first token of the name is tVarStrng, which labels it as a string variable name.
The second token signifies which predefined string name it is, tStr1 - tStr0.

Example: String Variable Str5

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| StrngObj | tVarStrng | tStr5 | 00 | ? | ? | ? | ? | ? |

04h                     AAh

### Picture Variables: Pic1 - Pic0

These variables can only be type PictObj.

They are all spelled with two tokens followed by one zero.

The first token of the name is tVarPict, which labels it as a picture variable name.
The second token signifies which predefined picture name it is, tPic1 - tPic0.

Example: Picture Variable Pic0

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PictObj | tVarPict | tPic0 | 00 | ? | ? | ? | ? | ? |

07h    60h    09h

### Graph Database Variables: GDB1 - GDB0

These variables can only be type GDBObj.

They are all spelled with two tokens followed by one zero.

The first token of the name is tVarGDB, which labels it as a graph database variable name.
The second token signifies which predefined graph database name it is, tGDB1 - tGDB0.

Example: Graph Database Variable GDB0

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GDBObj | tVarGDB | tGDB0 | 00 | ? | ? | ? | ? | ? |

08h                     60h  09h

### Variable: Ans

This is a special variable that can be a string or any numeric data type. This variable should not be used for long-term storage since the system updates it automatically.

It is spelled with one token, tAns followed by two zeros.

Example: Matrix Variable Ans

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MatObj | tAns | 00 | 00 | ? | ? | ? | ? | ? |

02h  72h

## User-Defined Variable Names

The TI-83 Plus allows open naming for some data types. Listed below are the naming rules that these variables have in common. The restriction on the length of the name varies by data type and is detailed for each data type.

- All variable names must start with a token in the range tA - tTheta (A - Z or Theta).
- All subsequent tokens can be a token in the range of tA - tTheta (A - Z or Theta) or t0 - t9 (0 - 9).
- Do not use lowercase or international character tokens.

### User-Named Lists

These variables can be either ListObj or CListObj.

They are all spelled with the token tVarLst followed by up to a five-token name for the list. List names are zero (0) terminated.

Example: Real List Variable LST1

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ListObj | tVarLst | tL | tS | tT | t1 | 00 | ? | ? |

01h     5Dh    4Ch 53h 54h 31h

Example: Complex List Variable LIST1

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| CListObj | tVarLst | tL | tI | tS | tT | t1 | 00 | ? |

0Dh     5Dh    4Ch 49h 53h 54h 31h

Note: There are lists with predefined names also. See the section entitled Predefined Variable Names.

### User-Named Programs

These variables can be either ProgObj or ProtProgObj.

Unlike other variable names detailed so far, these do not have a leading token to signify that they are a program name.

The sign byte of a program name must be set to one of the program types.

Program names can be up to eight tokens in length. If less than eight tokens, the name must be zero (0) terminated.

Example: Program Variable ABC

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ProgObj | tA | tB | tC | 00 | ? | ? | ? | ? |

05h    41h 42h 43h

### User-Named AppVars

These variables must be type AppVarObj.

Like program names, these variables do not have leading tokens to signify that they are AppVar names.

The sign byte of AppVar names must be set correctly.

AppVar names can be up to eight tokens in length. If less than eight tokens, the name must be zero (0) terminated.

Example: AppVar Variable AppVar1

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AppVarObj | tA | tP | tP | tV | tA | tR | t1 | 00 |

15h
41h 50h 50h 56h 41h 52h 31h
