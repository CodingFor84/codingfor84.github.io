---
title: Creating a Multiple Page Application
chapterNumber: 3
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "137-141"
printedPages: "125-129"
section: Creating a Multiple Page Application
pageCoverage: "137 from heading Creating a Multiple Page Application; 138-140 full; 141 until heading Loading the Application into the Simulator"
flags:
  - "PDF 137 leftover Reading a Key Press and Exiting an Application omitted (Hello application)"
  - "PDF 141 leftover Loading the Application into the Simulator omitted (truncated proving-slice heading; not converted here)"
  - "dump_table_grid found no boxed tables on 136-141 (header/footer rules only)"
  - "pdfimages -list empty on 137-140; page 141 bitmap is the Loading screenshot, not this file"
  - "DW / DB entry form is Arial hanging name|meaning (not Courier); shipped as a headerless two-column Markdown table"
  - "Zilog heading is small-caps in the PDF; shipped in title case"
  - "Creating the Project is teal (same face as Building the Application); Adding Files / Project Settings are indented gold under it"
  - "Field assignment lines and the Rebuild All output are Arial, not Courier; shipped as list-item continuations, not asm fences"
  - "Stray bold spaces after New Project and before the step-5 period dropped (Distiller)"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "content/.vitepress/config.ts sidebar not updated (explicit instruction)"
possibleTypos:
  - "Texas Instruments has provide"
  - "the call must be made as follow"
  - "<install directory\\Demo"
---

# Creating a Multiple Page Application

The fundamental change in moving from a one-page application to a multi-page application is the addition of the branch table. The branch table is used by system code to perform the correct paging of physical Flash ROM pages into the logical address space when a call or jump is made to a routine that exists on a page that is not currently mapped.

## Branch Table Entries

The branch table exists only on the first application page, immediately after the header. It is a table of three-byte entries. Each entry is a pointer to a routine that is either called or jumped to from a page of the application other than the page where it exists. A routine that is called or jumped to only from locations on the same page does not need an entry in the table. Each entry has the form:

|-|-|
| `DW` | Address |
| `DB` | Relative App Page |

The Address is the address of the routine on its page. To obtain the address where the routine is defined, make the label public. You will need to refer to your assembler for instructions on how to make and reference a public routine.

The Relative Application Page is the page of the application where the routine resides. In this case, page numbers are relative to the first application page: the first application page is 0, the second is 1, and so on.

## Branch Table Placement

Application execution begins at the address immediately following the header. The branch table is not part of the header, but must be placed immediately after the header. To resolve this conflict, a jump instruction to the start of the application needs to be placed between the end of the header and the start of the table.

Also, the first entry in the branch table must be located at an address which is a multiple of three bytes from the beginning of the page. You may need to add padding bytes before the branch table to ensure this.

## Branch Table Equate File

Whenever a branch table exists, an include file must also be generated that contains equates for the branch table entries. Each equate in the file is the name of the routine in the branch table with an underscore character prefixed to it. The associated value is the byte offset where the routine’s table entry begins.

For example, the routine `showGoodByeP2` exists on the second application page but must be called from the first application page, so it needs an entry in the branch table. The branch table entry for this routine happened to be located at a position 41 times three-bytes from the start of the first application page.

```asm
; Byte offset 41 * 3
    DW      showGoodByeP2        ; Address
    DB      1                    ; Second app page
```

So in the include file the following equate is created.

```asm
    _showGoodByeP2 equ 41*3
```

This include file must be included in any source code that calls or jumps to a routine on another page.

## Making Off-Page Calls and Jumps

When code calls or jumps to a routine on an application page different from the point of the call, this is known as an off-page call or jump. The `B_CALL` and `B_JUMP` macros must be used when making off-page calls and jumps. For example, when the routine `showHelloP2`, which is on the second page, is called from the first page, the call must be made as follow:

```asm
    B_CALL  showHelloP2
```

A call of the form

```asm
    CALL    showHelloP2
```

will not work at all.

When an on-page call, a call to a routine that exists on the same application page as the point of the call, is made, the normal call opcode should be used. `B_CALL` and `B_JUMP` should not be used in this case.

Texas Instruments has provide the AppHeader utility to aid in the creation of multiple page applications. You can download the AppHeader utility and User’s Guide from http://education.ti.com/developers.

## Creating a Zilog Developer Studio Project

Let us go through the use of the Zilog Developer Studio software to build the Hello application presented earlier in this chapter.

### Creating the Project

1. Copy the files from `<install directory\Demo` to `C:\mydemo` directory
2. Start Zilog Developer Studio
3. Select File, and then New Project
4. In the New Project dialog box, set the following fields to the specified values:
   Selection by = Family
   Master = Z180
   Project Target = Z80180
   Project Name = `C:\mydemo\mydemo.zws`

#### Adding Files to the Project

1. Select Project, then Add to project, and then Files…
2. In the Insert files into project dialog box double click on `hello.asm`.

#### Project Settings

1. Select Project, then Settings, and then Linker.
2. In the Linker Options dialog box select the Ranges tab.
3. Click on the New… button.
4. In the New Section Range dialog box set the following fields to the specified values:
   Bounds = Length
   Radix = Hexadecimal
   Section Name = `.text`
   Start Address = `4000`
   Length = `4000`
5. Click OK then click Apply then click OK.

## Building the Application

1. Select Build, and then Rebuild All.
2. The following text should appear in the output window:
   Building…
   hello.asm
   hello.o — 0 error(s), 0 warning(s)
   Linking…
   mydemo.ld — 0 error(s), 0 warning(s)
