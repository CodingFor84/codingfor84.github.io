---
title: Variable Naming Conventions
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "36-43"
printedPages: "26-33"
section: Variable Naming Conventions
pageCoverage: "36 from heading Variable Naming Conventions; 37-42 full; 43 until heading Accessing User Variables Stored In RAM — (Unarchived)"
flags:
  - "dump_table_grid merges several OP1 byte-maps and surrounding sentences on PDF 37-43 (Table 2.10 dump also swallowed the caption and T = object type). One HTML byte-map per diagram, rebuilt from the page pictures"
  - "Green italic subheads are H2; purple underlined type groups are H3; bold Example lines are not headings"
  - "Split leftover on PDF 36 (data structures / AppVar) and PDF 43 (Accessing User Variables) will lower the check_extract word ratio"
  - "XML Symbol font for theta; written as θ"
  - "Extra Distiller spaces after TI-83 Plus dropped"
inTextPageRefs:
  - "See also: Symbol Table Structure"
  - "see section entitled User-Defined Variable Names in this chapter"
  - "See the section entitled Predefined Variable Names"
possibleTypos:
  - "These variable’s names"
  - "Equation Variables: Y1 – Y0, X1t – X6t, Y1t – X1t (list below is Y1t – Y6t)"
  - "twn for W(n) vs heading w(n)"
  - "TC / 43h in Program Variable ABC (other name tokens use tC style)"
  - "tVarGDB 60h (same hex as tVarPict 60h)"
  - "predefined and user defined (later user-defined)"
---

# Variable Naming Conventions

The `OP` registers are used to input variable names for many system routines. They are used here to illustrate variable naming conventions.

Every variable name is a nine-byte entry that is moved in and out of system routines. All of the utility routines that move floating-point numbers in RAM can be used to move variable names.

The general format of variable names is illustrated here using `OP1`.

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td>T</td>
<td colspan="8">Variable Name</td>
</tr>
</tbody>
<caption>Table 2.10: Variable Name Format</caption>
</table>


`T` = object type where:

| Bit | Flag |
| --- | --- |
| 0 – 4 | Object Type |
| 5 | Future use |
| 6 | Future use |
| 7 | Future use |

\* See also: Symbol Table Structure

Every variable name has associated with it an object (data) type, which is always stored in the first byte of the variable name format.

| Object Type Value | Object Type | Object Type Equate |
| --- | --- | --- |
| `00h` | Real | `RealObj` |
| `01h` | List | `ListObj` |
| `02h` | Matrix | `MatObj` |
| `03h` | Equation | `EquObj` |
| `04h` | String | `StrngObj` |
| `05h` | Program | `ProgObj` |
| `06h` | Protected Program | `ProtProgObj` |
| `07h` | Picture | `PictObj` |
| `08h` | Graph Database | `GDBObj` |
| `0Bh` | New EQU Obj | `NewEquObj` |
| `0Ch` | Complex Obj | `CplxObj` |
| `0Dh` | Complex List Obj | `CListObj` |
| `14h` | Application Obj | `AppObj` |
| `15h` | AppVar Obj | `AppVarObj` |
| `17h` | Group Obj | `GroupObj` |

::: info Note:
To check the type of a variable name in `OP1`, use the system routine **`CkOP1Real`**, which places the type value from `OP1` into the accumulator.

```asm
    B_CALL  CkOP1Real       ; type of OP1 to ACC
    CP      CListObj        ; see if complex list
```
:::

## Variable Name Spellings

There are two classes of variable names for the TI-83 Plus — predefined and user defined. All variables are comprised of TI-83 Plus tokens, which are part of the include file, `TI83plus.inc`.

## Predefined Variable Names

These variable’s names are fixed by the TI-83 Plus and can only have a predetermined data type.

### Variables: A – Z and θ

These variables can only be of type `RealObj` or `CplxObj`.

They are all spelled with one token, `tA` to `tTheta`, followed by two zeros.

**Example: Real Variable A**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>RealObj</code><br><code>00h</code></td>
<td><code>tA</code><br><code>41h</code></td>
<td><code>00</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

**Example: Complex Variable θ**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>CplxObj</code><br><code>0Ch</code></td>
<td><code>tTheta</code><br><code>5Bh</code></td>
<td><code>00</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

### List Variables: L1 – L6

These variables can be either `ListObj` or `CListObj`.

They are all spelled with two tokens followed by one zero.

The first token of the name is `tVarLst`, which labels it as a list variable name. The second token signifies which predefined list name it is, `tL1` – `tL6`.

**Example: Complex List Variable L3**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>CListObj</code><br><code>0Dh</code></td>
<td><code>tVarLst</code><br><code>5Dh</code></td>
<td><code>tL3</code><br><code>02h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

::: info Note:
Lists can also be user-defined, see section entitled User-Defined Variable Names in this chapter.
:::

### Matrix Variables: [A] – [J]

These variables can only be type `MatObj`.

They are all spelled with two tokens followed by one zero.

The first token of the name is `tVarMat`, which labels it as a matrix variable name. The second token signifies which predefined matrix name it is, `[A]` – `[J]`.

**Example: Matrix Variable [J]**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>MatObj</code><br><code>02h</code></td>
<td><code>tVarMat</code><br><code>5Ch</code></td>
<td><code>tMatJ</code><br><code>09h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

### Equation Variables: Y1 – Y0, X1t – X6t, Y1t – X1t, r1 – r6, u(n), v(n), w(n)

These variables can be type `EquObj` or `NewEquObj`.

They are all spelled with two tokens followed by one zero.

The first token of the name is `tVarEqu`, which labels it as an equation variable name. The second token signifies which predefined equation name it is:

|-|-|-|
| `tY1` – `tY0` | for | `Y1` – `Y0` |
| `tX1T` – `tX6T` | for | `X1t` – `X6t` |
| `tY1T` – `tY6T` | for | `Y1t` – `Y6t` |
| `tR1` – `tR6` | for | `r1` – `r6` |
| `tun` | for | `u(n)` |
| `tvn` | for | `v(n)` |
| `twn` | for | `W(n)` |

**Example: Function Equation Variable Y6**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>EquObj</code><br><code>03h</code></td>
<td><code>tVarEqu</code><br><code>5Eh</code></td>
<td><code>tY6</code><br><code>05h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

**Example: Parametric Equation Variable Y6t**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>EquObj</code><br><code>03h</code></td>
<td><code>tVarEqu</code><br><code>5Eh</code></td>
<td><code>tY6T</code><br><code>2Bh</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

**Example: Polar Equation Variable r1**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>EquObj</code><br><code>03h</code></td>
<td><code>tVarEqu</code><br><code>5Eh</code></td>
<td><code>tR1</code><br><code>40h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

**Example: Sequence Equation Variable w(n)**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>EquObj</code><br><code>03h</code></td>
<td><code>tVarEqu</code><br><code>5Eh</code></td>
<td><code>twn</code><br><code>82h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

### String Variables: Str1 – Str0

These variables can only be type `StrngObj`.

They are all spelled with two tokens followed by one zero.

The first token of the name is `tVarStrng`, which labels it as a string variable name. The second token signifies which predefined string name it is, `tStr1` – `tStr0`.

**Example: String Variable Str5**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>StrngObj</code><br><code>04h</code></td>
<td><code>tVarStrng</code><br><code>AAh</code></td>
<td><code>tStr5</code><br><code>04h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

### Picture Variables: Pic1 – Pic0

These variables can only be type `PictObj`.

They are all spelled with two tokens followed by one zero.

The first token of the name is `tVarPict`, which labels it as a picture variable name. The second token signifies which predefined picture name it is, `tPic1` – `tPic0`.

**Example: Picture Variable Pic0**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>PictObj</code><br><code>07h</code></td>
<td><code>tVarPict</code><br><code>60h</code></td>
<td><code>tPic0</code><br><code>09h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

### Graph Database Variables: GDB1 – GDB0

These variables can only be type `GDBObj`.

They are all spelled with two tokens followed by one zero.

The first token of the name is `tVarGDB`, which labels it as a graph database variable name. The second token signifies which predefined graph database name it is, `tGDB1` – `tGDB0`.

**Example: Graph Database Variable GDB0**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>GDBObj</code><br><code>08h</code></td>
<td><code>tVarGDB</code><br><code>60h</code></td>
<td><code>tGDB0</code><br><code>09h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

### Variable: Ans

This is a special variable that can be a string or any numeric data type. This variable should not be used for long-term storage since the system updates it automatically.

It is spelled with one token, `tAns` followed by two zeros.

**Example: Matrix Variable Ans**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>MatObj</code><br><code>02h</code></td>
<td><code>tAns</code><br><code>72h</code></td>
<td><code>00</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

## User-Defined Variable Names

The TI-83 Plus allows open naming for some data types. Listed below are the naming rules that these variables have in common. The restriction on the length of the name varies by data type and is detailed for each data type.

- All variable names must start with a token in the range `tA` – `tTheta` (`A` – `Z` or `θ`).
- All subsequent tokens can be a token in the range of `tA` – `tTheta` (`A` – `Z` or `θ`) or `t0` – `t9` (`0` – `9`).
- Do not use lowercase or international character tokens.

### User-Named Lists

These variables can be either `ListObj` or `CListObj`.

They are all spelled with the token `tVarLst` followed by up to a five-token name for the list. List names are zero (0) terminated.

**Example: Real List Variable LST1**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>ListObj</code><br><code>01h</code></td>
<td><code>tVarLst</code><br><code>5Dh</code></td>
<td><code>tL</code><br><code>4Ch</code></td>
<td><code>tS</code><br><code>53h</code></td>
<td><code>tT</code><br><code>54h</code></td>
<td><code>t1</code><br><code>31h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

**Example: Complex List Variable LIST1**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>CListObj</code><br><code>0Dh</code></td>
<td><code>tVarLst</code><br><code>5Dh</code></td>
<td><code>tL</code><br><code>4Ch</code></td>
<td><code>tI</code><br><code>49h</code></td>
<td><code>tS</code><br><code>53h</code></td>
<td><code>tT</code><br><code>54h</code></td>
<td><code>t1</code><br><code>31h</code></td>
<td><code>00</code></td>
<td>?</td>
</tr>
</tbody>
</table>

::: info Note:
There are lists with predefined names also. See the section entitled Predefined Variable Names.
:::

### User-Named Programs

These variables can be either `ProgObj` or `ProtProgObj`.

Unlike other variable names detailed so far, these do not have a leading token to signify that they are a program name.

The sign byte of a program name must be set to one of the program types.

Program names can be up to eight tokens in length. If less than eight tokens, the name must be zero (0) terminated.

**Example: Program Variable ABC**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>ProgObj</code><br><code>05h</code></td>
<td><code>tA</code><br><code>41h</code></td>
<td><code>tB</code><br><code>42h</code></td>
<td><code>TC</code><br><code>43h</code></td>
<td><code>00</code></td>
<td>?</td>
<td>?</td>
<td>?</td>
<td>?</td>
</tr>
</tbody>
</table>

### User-Named AppVars

These variables must be type `AppVarObj`.

Like program names, these variables do not have leading tokens to signify that they are AppVar names.

The sign byte of AppVar names must be set correctly.

AppVar names can be up to eight tokens in length. If less than eight tokens, the name must be zero (0) terminated.

**Example: AppVar Variable AppVar1**

<table>
<thead>
<tr>
<th>OP1</th>
<th>+1</th>
<th>+2</th>
<th>+3</th>
<th>+4</th>
<th>+5</th>
<th>+6</th>
<th>+7</th>
<th>+8</th>
</tr>
</thead>
<tbody>
<tr>
<td><code>AppVarObj</code><br><code>15h</code></td>
<td><code>tA</code><br><code>41h</code></td>
<td><code>tP</code><br><code>50h</code></td>
<td><code>tP</code><br><code>50h</code></td>
<td><code>tV</code><br><code>56h</code></td>
<td><code>tA</code><br><code>41h</code></td>
<td><code>tR</code><br><code>52h</code></td>
<td><code>t1</code><br><code>31h</code></td>
<td><code>00</code></td>
</tr>
</tbody>
</table>
