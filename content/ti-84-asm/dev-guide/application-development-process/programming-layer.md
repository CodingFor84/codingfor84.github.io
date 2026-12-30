---
title: Application Development Process
chapterNumber: 3
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "131-134"
printedPages: "120-122"
section: Programming Layer
pageCoverage: "131-133 full; 134 until heading Creating an Application for Debugging — One-Page and Multi-Page Apps"
flags:
  - "PDF 131 is the Chapter 3 title page (big 3, no printed page number) plus Fig. 3.1; live H1 is Application Development Process"
  - "Fig. 3.1 crop --bbox 90,225,400,467 (letter MediaBox points, origin top-left). --suggest 103,225,373,467 clipped the stacked Library Object Files on the right"
  - "dump_table_grid on 131 reported a 1-cell empty table from flowchart boxes; shipped as cropped SVG, not a table"
  - "pdfimages empty on 131-134; Fig. 3.1 is drawn"
  - "PDF 134 leftover starts at Creating an Application for Debugging — One-Page and Multi-Page Apps (not in this file)"
  - "settings.md and content/.vitepress/config.ts were not updated (explicit instruction)"
---

# Application Development Process

::: warning Superseded PC tools in this section
The calculator programming concepts below (TI-BASIC, RAM assembly, and Flash Apps) still apply to the monochrome TI-84+, but the PC software mentioned on this page (Windows 95, Notepad, `TI-GRAPH LINK`, Zilog Developer Studio, and the TI Simulator/Debugger) is retired. Use any modern code editor with `spasm-ng` or `z88dk` (see [C Programming for TI-84+](/ti-84-c/)), test in `ti84emu`, WabbitEmu, or TilEm2, and transfer programs over USB with TI Connect CE.
:::

The following chart provides an overview of the steps necessary to create a TI-83 Plus application. A simple application is used to walk you through the detailed steps. Use the chart as a general guide. This process assumes that you are running Windows 95 operating system and that you have access to a text editor such as Notepad.

![Fig. 3.1: Application Development Flow](images/fig-3-1-application-development-flow.svg)

## Programming Layer

Chapter 2 covered the Hardware layer, the Driver layer, and the Tools and Utilities layer. The final layer in the TI-83 Plus architecture is the Programming layer.

There are three kinds of programs that can be created for the TI-83 Plus: TI BASIC programs, ASM programs, and Applications. This chapter is primarily concerned with applications. In the following discussion, Z80 refers to the type of microprocessor used by the TI-83 and TI-83 Plus.

### TI-BASIC Programs

These programs were available on the TI-83 and may be known as scripts or keystroke programs. These programs are created using the PC program TI GRAPH LINK™ for TI-83 Plus or directly on the calculator using the [PRGM] New [1:Create New] options. The details for creating this kind of program are provided in the *TI-83 Plus Guidebook*. These programs consist of commands that mimic the calculator keystroke commands, plus some additional keywords for control-flow logic. These programs are loaded into, and run from, the calculator RAM. There must be sufficient free RAM available in order to be able to load a TI BASIC program. This language is interpreted, so these programs do not have to be assembled or compiled before you run them on the calculator. Interpreting the programs, however, causes them to be relatively slow. When these programs execute, if they contain an illegal statement or perform an illegal operation, the interpreter stops the program and displays an error message. The calculator functions normally after such an error.

### ASM Programs

ASM programs were available on the TI-83 and may be known as assembly programs or ASAPs. These programs are written in Z80 assembly language and then adapted to use the calculator’s pre-existing ability to run TI BASIC programs. After the ASM program is assembled, it is converted to a readable text format that can then be downloaded to the calculator in the same way as a TI BASIC program. A special keyword at the start of the program tells the calculator interpreter that it is an ASM program instead of a normal TI BASIC program. The interpreter then converts the program into Z80 machine language and gives it control of the processor. Since these programs have total control over the calculator, they are fast, but any programming errors can be serious, causing the calculator to become unusable until reset. These programs are able to call built-in calculator routines. They run in RAM and are limited in size to 8K.

### Applications

Applications, or apps, are assembly language programs. These programs are different from ASM programs primarily in that they are stored in and run from the Flash ROM, where they are not likely to be erased, and they take no RAM space. Applications only need RAM for any variables they might create. Apps have access to all the same system routines as ASM programs and they can be much larger than ASM programs. Apps must be created on a PC. They have special requirements on content and linking. They must be digitally signed if they are to be distributed. Additionally, a user calculator must have an internal digital certificate in order for the app to run. This is not true if the app is freeware or shareware.

### ASM versus Applications

Assembly programs written to be ASM programs must be modified in order to function correctly as Applications. The major difference is that ASM programs run from RAM, but Applications run from Flash ROM. Therefore, applications cannot be self-modifying, whereas ASMs can. Applications also need additional identification code at the start of the program. They need additional code to handle errors and exceptional events. And, they must be digitally signed if they are to be distributed.

## Development System

::: warning Superseded PC environment
The Windows 95, Zilog Developer Studio, and TI Simulator/Debugger setup in this section is retired. Replace it with `spasm-ng` (or `z88dk`), an emulator (`ti84emu`, WabbitEmu, or TilEm2), and TI Connect CE over USB.
:::

The simulator is for general development use and the steps for setting it up, getting started, and creating a sample application are presented in the following sections.

### Using the Simulator System — Requirements for Getting Started

The following are the requirements to be able to develop TI-83 Plus applications using TI’s simulator development system. The Zilog Developer Studio and TI-83 Plus Simulator/Debugger installation and operations are covered in Chapter 4.

- IBM™ PC compatible computer.
- Windows™ 95 operating system
- The Zilog Developer Studio
- The TI Simulator/Debugger

With the above environment up and running, let us look at creating a sample application.
