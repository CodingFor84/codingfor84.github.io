---
title: Symbol Table Structure
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "61-65"
printedPages: "51-55"
section: Symbol Table Structure
pageCoverage: "61-65 full; Floating Point Stack (FPS) starts on 66"
inTextPageRefs:
  - "See Naming Conventions"
possibleTypos:
  - "Prog's, List AppVar and Group (missing comma after List)"
  - "an TI-83 Plus"
  - "the lists data structure"
  - "TempProjObj vs typical TempProgObj"
  - "groupprogobj (lowercase) vs AppVarObj style"
  - "movetonext in JR vs label Movetonext:"
---

# Symbol Table Structure

This structure contains an entry for each variable that is created. It contains information about a variable’s type, name, and location in RAM or in the archive. The Symbol Table begins in high memory at the end of the hardware stack and grows towards low memory (backwards).

![Fig. 2.6: Symbol Table Structure](images/fig-2-6-symbol-table-structure.svg)

The Symbol Table is divided into two sections by data type.

The first byte of the Symbol Table for Real, Cplx, Mat, Pict, GDB, and EQU is at address `symTable` and ends at address (`progPtr-1`).

The first byte of the Symbol Table for Prog’s, List AppVar and Group is at address (`progPtr`) and ends at (`pTemp-1`).

`symTable` is a fixed address and never changes.

(`progPtr`) and (`pTemp`) are not fixed addresses.

For example, load the current start address of the Program/List/AppVar/Group Symbol Table into register `HL`.

```asm
    LD      HL,(progPtr)
```

The Symbol Table is split by the structure of the entries.

Each entry is written from high memory to low memory (backwards).

### Program, AppVar, Group

Start of Entry

<table>
<thead>
<tr>
<th>-14</th>
<th>-13</th>
<th>-12</th>
<th>-11</th>
<th>-10</th>
<th>-9</th>
<th>-8</th>
<th>-7</th>
<th>-6</th>
<th>-5</th>
<th>-4</th>
<th>-3</th>
<th>-2</th>
<th>-1</th>
<th>0</th>
</tr>
</thead>
<tbody>
<tr>
<td colspan="8">Variable Name<br>8 characters max</td>
<td>NL</td>
<td>Page</td>
<td>DAH</td>
<td>DAL</td>
<td>Ver</td>
<td>T2</td>
<td>T</td>
</tr>
</tbody>
<caption>Table 2.13: Program, AppVar, Group</caption>
</table>

### Lists

Start of Entry

<table>
<thead>
<tr>
<th>-13</th>
<th>-12</th>
<th>-11</th>
<th>-10</th>
<th>-9</th>
<th>-8</th>
<th>-7</th>
<th>-6</th>
<th>-5</th>
<th>-4</th>
<th>-3</th>
<th>-2</th>
<th>-1</th>
<th>0</th>
</tr>
</thead>
<tbody>
<tr>
<td>F</td>
<td colspan="5">Variable Name<br>5 characters max</td>
<td>tVarLst<br>5Dh</td>
<td>NL</td>
<td>Page</td>
<td>DAH</td>
<td>DAL</td>
<td>Ver</td>
<td>T2</td>
<td>T</td>
</tr>
</tbody>
<caption>Table 2.14: Lists</caption>
</table>

### Real, Cplx, Mat, EQU, GDB, Pict

Start of Entry

<table>
<thead>
<tr>
<th>-8</th>
<th>-7</th>
<th>-6</th>
<th>-5</th>
<th>-4</th>
<th>-3</th>
<th>-2</th>
<th>-1</th>
<th>0</th>
</tr>
</thead>
<tbody>
<tr>
<td>00</td>
<td>Second token of name</td>
<td>First token of name</td>
<td>Page</td>
<td>DAH</td>
<td>DAL</td>
<td>Ver</td>
<td>T2</td>
<td>T</td>
</tr>
</tbody>
<caption>Table 2.15: Real, Cplx, Mat, EQU, GDB, Pict</caption>
</table>

- T = object type where:

  | Bit | Flag |
  | --- | --- |
  | 0–4 | Object Type |
  | 5 | Graph equation selected |
  | 6 | Variable used during graphing |
  | 7 | Link transfer flag |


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

- T2 = Reserved for future use.
- Ver = Version number.
  - Each variable’s Symbol Table entry contains a byte field for its version.
  - The version of a variable determines its scope of compatibility with future upgrades of the TI-83 Plus.
  - A future TI-83 Plus release may create a new data type that the earlier releases do not know how to handle. This variable’s version number would be set higher than the version number of the previous code released.
  - If a new variable type is sent to an TI-83 Plus running an earlier version of product code, the variable would not be accepted by the earlier product code since the variable’s version number is higher than that of the product code.
- DAL = Data structure pointer’s low (LSB) byte.
- DAH = Data structure pointer’s high (MSB) byte.
- PAGE = ROM page the data structure resides on if archived, if it resides in RAM, unarchived, this byte is zero (0).
- NL = Name length of the variable.

  ::: info Note:
  For lists include the byte `tVarLst` in the length.
  :::

- F = Formula number attached to a list.
  - Lists can have a formula attached to them that is executed every time the list is accessed. The result of the execution is stored into the lists data structure.
  - If this value is 0, there is no formula.
  - This value is used to generate a unique name for the formula attached to a particular list variable.
  - The Symbol Table entry for one of these formulas would be:

    <table>
    <thead>
    <tr>
    <th>-8</th>
    <th>-7</th>
    <th>-6</th>
    <th>-5</th>
    <th>-4</th>
    <th>-3</th>
    <th>-2</th>
    <th>-1</th>
    <th>0</th>
    </tr>
    </thead>
    <tbody>
    <tr>
    <td>00</td>
    <td>F#</td>
    <td>?<br>3Fh</td>
    <td>Page</td>
    <td>DAH</td>
    <td>DAL</td>
    <td>Ver</td>
    <td>T2</td>
    <td>EquObj</td>
    </tr>
    </tbody>
    <caption>Table 2.16: Formula Example</caption>
    </table>

- Variable names — See Naming Conventions.

**Example:** A routine that traverses both sections of the Symbol Table.

```asm
Traverse_symTable:
    LD      HL,symTable     ; HL = pointer to first symbol entry
    LD      D,0
    LD      BC,(pTemp)      ; BC = pointer to byte after the end
                            ; of the Symbol Table
loop:
    OR      A
    SBC     HL,BC           ; current - end, if CA then done with
                            ; search
    RET     C               ; return if no more syms to check
    RET     Z               ; return if no more to check
;
    ADD     HL,BC           ; restore current search pointer
    LD      A,(HL)          ; get symbol entry type
    AND     1Fh             ; mask off variable type
;
    LD      E,6             ; DE = offset to NL or first byte of
                            ; name
    SBC     HL,DE           ; (HL) = NL or first byte of name
;
    LD      E,3             ; DE = offset to next entry if not a
                            ; program/list/group/AppVar
    CP      AppVarObj       ; current entry an AppVar
    JR      Z,movetonext    ; yes, get NL to find next entry
;
    CP      ProgObj         ; current entry a program
    JR      Z,movetonext    ; yes, get NL to find next entry
;
    CP      ProtProgObj     ; current entry a program
    JR      Z,movetonext    ; yes, get NL to find next entry
;
    CP      TempProjObj     ; current entry a program
    JR      Z,movetonext    ; yes, get NL to find next entry
;
    CP      groupprogobj    ; current entry a group var
    JR      Z,movetonext    ; yes, get NL to find next entry
;
    DEC     HL              ; (HL) = tVarLst if a list
    LD      A,(HL)
    INC     HL              ; fix
    CP      tVarLst         ; current entry a list
    JR      NZ,movetonext1  ; no
Movetonext:
    LD      E,(HL)          ; DE = length of name
    INC     E               ; DE = length of name + 1
;
; move HL to next symbol table entry sign digit
;
Movetonext1:
    OR      A
    SBC     HL,DE           ; HL = next symbol table entry address
    JR      loop
```
