---
title: Creating a Zilog Developer Studio Project
chapterNumber: 3
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "139-141"
printedPages: "127-129"
section: Creating a Zilog Developer Studio Project
pageCoverage: "139 from heading Creating a Zilog Developer Studio Project; 140 full; 141 until heading Loading the Application into the Simulator"
flags:
  - "PDF 139 leftover AppHeader paragraph omitted (Creating a Multiple Page Application)"
  - "PDF 141 leftover Loading the Application into the Simulator omitted"
  - "Zilog heading is small-caps in the PDF; shipped in title case"
  - "Creating the Project is teal (same face as Building the Application); Adding Files / Project Settings are indented gold under it"
  - "Field assignment lines and the Rebuild All output are Arial, not Courier; shipped as list-item continuations, not asm fences"
  - "Stray bold spaces after New Project and before the step-5 period dropped (Distiller)"
  - "Includes Building the Application (PDF H3 under this H2)"
possibleTypos:
  - "<install directory\\Demo"
---

# Creating a Zilog Developer Studio Project

::: warning Superseded TI-83 Plus SDK workflow
This page comes from the original TI-83 Plus Developer Guide and walks through the retired Windows Zilog Developer Studio (ZDS) IDE. Build monochrome TI-84+ assembly programs and Flash Apps with `spasm-ng` (see [RAM Assembly Programs vs. Flash Applications](/ti-84-asm/ram-vs-flash)) or compile C with `z88dk` (see [C Programming for TI-84+](/ti-84-c/)).
:::

Let us go through the use of the Zilog Developer Studio software to build the Hello application presented earlier in this chapter.

## Creating the Project

1. Copy the files from `<install directory\Demo` to `C:\mydemo` directory
2. Start Zilog Developer Studio
3. Select File, and then New Project
4. In the New Project dialog box, set the following fields to the specified values:  
   Selection by = Family  
   Master = Z180  
   Project Target = Z80180  
   Project Name = `C:\mydemo\mydemo.zws`

### Adding Files to the Project

1. Select Project, then Add to project, and then Files…
2. In the Insert files into project dialog box double click on `hello.asm`.

### Project Settings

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

   ```text
   Building…
   hello.asm
   hello.o — 0 error(s), 0 warning(s)
   Linking…
   mydemo.ld — 0 error(s), 0 warning(s)
   ```
