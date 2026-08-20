---
title: Creating Variables
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "46-48"
printedPages: "36-38"
section: Creating Variables
pageCoverage: "46 from heading Creating Variables; 47 full; 48 until heading Storing to Variables"
flags:
  - "PDF 46 leftover Accessing User Variables (Symbol Table pointer bullet and L1 listing) omitted"
  - "PDF 48 leftover Storing to Variables omitted"
  - "dump_table_grid found no boxed tables on 46-48; Create* names shipped as a 4-column headerless Markdown grid from the page picture (rows 2-4 have three names, empty fourth cell)"
  - "Nested en-dashes under the memory-error bullet kept as a nested list; Inputs/Outputs under Routines shipped as hanging tables at the Routines text column"
  - "Symbol bullets written as Markdown -"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "Create_CAT uses U+2018/U+2019 around CAT as in the PDF; FP_5 DB and NoMem opcodes kept at 4 spaces (XML left 270, same as other opcodes). pdftotext -layout shows a narrower gutter on those lines"
inTextPageRefs:
  - "See Deleting Variables section below."
  - "For more information see the Variable Data Structure section earlier in this chapter."
  - "See the Error Handlers section."
  - "See the System Routine Documentation for exact inputs for each routine."
possibleTypos:
  - "multiple versions of the same variable exist leading to"
  - "HL = Number of bytes"
  - "00h,80h,50h,00h,00,00,00,00,00"
---

# Creating Variables

There are two ways that variables can be created.

- Use system routines that create them directly.
- Use system routines that store a value to a variable, creating that variable if it does not already exist.

This section addresses the first method, and the following section deals with the second method.

- Variables can only be created in RAM. Once created, they can be archived to the Flash ROM.
- A variable that already exists, even if archived, should not be recreated without first deleting the current one. See Deleting Variables section below.

  Routines that create variables do not check to see if a variable currently exists before creating it. An application must check by searching the Symbol Table for the variable. See routines **`FindSym`** and **`ChkFindSym`**. If this is not done, multiple versions of the same variable exist leading to unpredictable side effects.
- The graphing equations *always* exist, and therefore must be deleted before recreating them. Always create the equation immediately after deleting it to avoid system crashes.
- Do not create variables with sizes outside of their specified limits. For example, do not create a list with 1000 elements. The system does not check for these types of errors when creating a variable.

  Some system routines will fail and may cause a lock-up condition if bad data is input to them.

  For more information see the Variable Data Structure section earlier in this chapter.
- If there is not enough free memory available to create a variable, a system memory error is generated, and the system’s error context will take over execution.

  This can be avoided in two ways.

  - Use the routine **`MemChk`** to see if there is enough free memory available before attempting to create the variable.
  - Use an error exception handler to trap the memory error (if one is generated).

  To use option one, the size of the Symbol Table entry and the data structure must be computed by the application. Therefore, the easiest is option two.

  See the Error Handlers section.
- **When a variable is created, its data structure is not initialized.** Only the two-byte size field, if one is part of the structure, is initialized to the size the variable was created at. For example, after creating a complex variable, the entire 18 bytes of the data structure contain random values.

  After creating a list with 23 elements, the first two bytes of the data structure are set to the number of elements, `17h 00h`, the number of elements in hex, with the LSB followed by the MSB.

  If created data structures are not initialized by applications before returning to normal system operation, the potential for a lock-up condition is very high.
- Routines for creating variables:

  |-|-|-|-|
  | **`Create0Equ`** | **`CreateEqu`** | **`CreatePair`** | **`CreateStrng`** |
  | **`CreateRList`** | **`CreateCList`** | **`CreateRMat`** | |
  | **`CreateReal`** | **`CreateCplx`** | **`CreatePict`** | |
  | **`CreateAppVar`** | **`CreateProg`** | **`CreateProtProg`** | |


  |-|-|
  | Inputs: | `OP1` = variable name to create. <br> `HL` = Number of bytes, number of elements or a dimension for some. <br> See the System Routine Documentation for exact inputs for each routine. |


  |-|-|
  | Outputs: | Possible memory error, see above. <br> `OP4` = variable name created with its sign byte set to the correct data type <br> `OP1` = random <br> `DE` = pointer to data structure <br> `HL` = pointer to Symbol Table entry |

  For example, create a real list `CAT` with one element and initialize that element to a value of five. Return `CA` = 0 if the variable is created, else `CA` = 1 if there is not enough memory.

  ```asm
  Create_CAT:
      LD      HL,CatName
      B_CALL  Mov9ToOP1       ; OP1 = name
  ;
      AppOnErr NoMem          ; install error handler
  ;
      LD      HL,1            ; 1 element list
      B_CALL  CreateRList     ; ret from call if no mem error
      INC     DE
      INC     DE              ; DE = pointer to start of element 1
      LD      HL,FP_5
      LD      BC,9
      LDIR                    ; set first element = 5
  ;
      AppOffErr               ; remove error handler
  ;
      OR      A               ; CA = 0 if successful
      RET
  CatName:
      DB      ListObj, tVarLst, ‘CAT’, 0
  FP_5:
      DB      00h,80h,50h,00h,00,00,00,00,00
  ;
  ; control comes here if memory error during create
  ;
  NoMem:
      SCF                     ; CA = 1 if not successful
      RET
  ```
