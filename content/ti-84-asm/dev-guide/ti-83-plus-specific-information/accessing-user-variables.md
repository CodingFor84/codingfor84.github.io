---
title: Accessing User Variables Stored In RAM — (Unarchived)
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "43-46"
printedPages: "33-36"
section: Accessing User Variables Stored In RAM — (Unarchived)
pageCoverage: "43 from heading Accessing User Variables Stored In RAM — (Unarchived); 44-45 full; 46 until heading Creating Variables"
flags:
  - "PDF 43 leftover User-Named AppVars / AppVar1 OP1 table omitted (belongs to Variable Naming Conventions)"
  - "PDF 46 leftover Creating Variables omitted"
  - "Extra blue H4s Accessing Variables that Are Not Programs or AppVars and Accessing Programs and AppVar Variables flattened to H2; green italic Output from a Variable Search on the Symbol Table also H2"
  - "dump_table_grid on PDF 44 merged +1 through +8 into one header cell and merged the four ? cells; OP1 table rebuilt from the page picture as a 9-column Markdown table"
  - "Symbol/infinity bullets written as Markdown -"
  - "FindSym / ChkFindSym Input and Output are hanging name|meaning tables; extra Input paragraphs stay as prose after the Input table (too long for one cell)"
inTextPageRefs:
  - "See the naming conventions section above."
  - "See Output from a variable search on the Symbol Table section below."
  - "Output from a variable search on the Symbol Table section below."
possibleTypos:
  - "remove none data type bits"
  - "L1name vs label L1Name:"
  - "set DE = to the number of elements"
  - "relook up the variable"
---

# Accessing User Variables Stored In RAM — (Unarchived)

There are two ways to access variables.

- Use system routines that return pointers to them.
- Use system routines that recall the contents of variables.

This section addresses using system routines that return pointers.

Every variable that exists in the user data area has an entry in the variable Symbol Table structure. To access the data for a particular variable, the Symbol Table is searched for the variable’s entry.

Applications can use system routines to search the Symbol Table.

There are two main search routines that are used to find variables in the Symbol Table. The routine you use depends on the type of variable being looked up. Program and AppVar variables have separate search routines from all other data types.

## Accessing Variables that Are Not Programs or AppVars

All of these variables have a type designator (e.g., `tVarLst`) as the first token in their variable name. See the naming conventions section above.

The routine to search the Symbol Table for these variables is **`FindSym`**.

|-|-|
| Input: | `OP1` = name of variable to search for |

The sign byte need not have the correct data type of the variable; the search is done on the name alone.

For example, if an application looks up variable `A`, the data type cannot be known before searching because `A` can be a real or a complex data type.

The same applies to lists, which can be either real or complex.


|-|-|
| Output: | See Output from a variable search on the Symbol Table section below. |

## Accessing Programs and AppVar Variables

This type of variable does not have as part of its name a token that signifies its data type.

The routine to search the Symbol Table for these variables is **`ChkFindSym`**.

|-|-|
| Input: | `OP1` = name of variable to search for |

For this routine, the input name must have the data type in the sign byte set correctly.

If the search is for a program variable having the data type in `OP1` set to `ProgObj`, the search also finds variables of the `ProtProgObj` data type.

For example, if an application wants to look up program `ABC` but does not know whether it is a normal program, `ProgObj`, or a protected program, `ProtProgObj`, using `OP1` as indicated below finds program `ABC` if it exists and is set to either program data type.

| OP1 | +1 | +2 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ProgObj`<br>`05h` | `tA`<br>`41h` | `tB`<br>`42h` | `tC`<br>`43h` | `00` | `?` | `?` | `?` | `?` |



|-|-|
| Output: | Output from a variable search on the Symbol Table section below. |

## Output from a Variable Search on the Symbol Table

The output is the same for both search routines above.

- **Does the variable exist?**

  The carry flag is set if the variable is not found.

  The carry flag is reset if the variable is found.

  **Example:**

  ```asm
      B_CALL  FindSym         ; look up variable in OP1
      JR      C,NotFound      ; jump if it is not created
  ```

- **What data type is the variable?**

  When searching for some variables, the type is not always known.

  `ACC` (accumulator) = data type of the variable

  `OP1` object type is also set to the variable data type.

  ::: info Note:
  Only the lower five bits of both the `ACC` and `OP1` are set. The remaining bits are random and must be masked off to get the correct data type when checking.
  :::

  **Example:** Search for list `L1` to determine if it is a real or complex list.

  ```asm
      LD      HL,L1name
      B_CALL  Mov9ToOP1       ; OP1 = list L1 name
  ;
      B_CALL  FindSym         ; look up list variable in OP1
      JR      C,NotFound      ; jump if it is not created
  ;
      AND     1Fh             ; remove none data type bits
      CP      CListObj
      JR      Z,ComplexList   ; jump if the list was complex
  .
  .
  .
  L1name:
      DB      ListObj, tVarLst, tL1, 0
  ```

- **Is the variable’s data in RAM or archived in Flash ROM?**

  This is important information since variables that are archived need to be unarchived for use by nearly all system routines and also for easier direct access by applications.

  - `B` register = 0 if the variable resides in RAM.

    `DE` register = address in RAM of the first byte of the variable data structure.

    The address returned is valid as long as no memory is created or deleted by archiving, unarchiving, creating, or deleting variables. If any of these actions are taken, it is necessary to relook up the variable and get the new address of the data structure.

  - `B` register does not = 0 if the variable resides in archive.

  ::: info Note:
  An archived variable may need to be unarchived to be used in certain system routines.
  :::

  **Example:** Look up program `ABC`. If it is archived, then unarchive it.

  ```asm
      LD      HL,ProgABC
      B_CALL  Mov9ToOP1       ; OP1 = program ABC name
  ;
      B_CALL  ChkFindSym      ; look up program
      JR      C,NotFound      ; jump if it is not created
  ;
      LD      A,B             ; ACC = archived/unarchived info
      OR      A               ; is it archived?
      JR      Z,NotArchived   ; jump if not
  ;
      B_CALL  Arc_Unarc       ; unarchive the var
  NotArchived:

  ProgABC:
      DB      ProgObj, ‘ABC’, 0
  ```

  **Example:** Search for list `L1` and set `DE` = to the number of elements in the list.
  Assume it is not archived.

  ```asm
      LD      HL,L1Name
      B_CALL  Mov9ToOP1       ; OP1 = list L1 name
  ;
      B_CALL  FindSym         ; look up list variable in OP1
      JR      C,NotFound      ; jump if it is not created
  ;
      EX      DE,HL           ; HL = pointer to data structure
      LD      E,(HL)          ; get the LSB of the number elements
      INC     HL              ; move to MSB
      LD      D,(HL)          ; DE = number elements in L1
  .
  .
  .
  L1Name:
      DB      ListObj, tVarLst, tL1, 0
  ```

- **A pointer to the variable’s Symbol Table entry.**

  The `HL` register = address of the variable’s Symbol Table entry.

  This is returned for both archived and unarchived variables. The Symbol Table entries for all variables reside in RAM.
