---
title: Creating an Application for Debugging — One-Page and Multi-Page Apps
chapterNumber: 3
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "134-137"
printedPages: "122-125"
section: Creating an Application for Debugging — One-Page and Multi-Page Apps
pageCoverage: "134 from heading Creating an Application for Debugging — One-Page and Multi-Page Apps; 135-136 full; 137 until heading Creating a Multiple Page Application"
flags:
  - "PDF 134 body starts at Creating an Application for Debugging — One-Page and Multi-Page Apps (printed 122). Header/footer only above that heading."
  - "Stopped at Creating a Multiple Page Application on PDF 137 (printed 125). That teal size-27 head sits after Exiting an Application / the B_JUMP listing. Gold Branch Table Entries is below it and is not in this file."
  - "Teal size-27 siblings A Brief Overview of Certificates and Application Signing and Creating Applications that Fit On One Page shipped as H2. Gold size-24 The Hello Application and all blue size-21 Hello children (Accessing System Resources through Exiting an Application) also shipped as H2 per task (colored heads → H2)."
  - "Heading wrap uses the body em dash (—) from XML/page picture, not the pdftotext hyphen."
  - "dump_table_grid found no boxed tables on 134-137 (header/footer rules only)."
  - "pdfimages -list empty on 134-137; no figures."
  - "pdftotext reported no display font for Symbol (unused on these pages)."
  - "Extra Distiller spaces after TI-83 Plus stripped (none in body; footer only)."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "Creating multi-page is a little more complicated"
  - "system routine entry point definition needed"
  - "These routines can not be called"
---

# Creating an Application for Debugging — One-Page and Multi-Page Apps

In the section that discusses memory maps, you saw that there are up to ten 16K Flash ROM pages available for storing applications. This storage area is also used for archived calculator variables, so as the archive grows, fewer pages are actually available for apps. In theory it is possible to create an app that takes up all 10 pages and is 160K in size. However, most apps will surely be smaller and this is desirable to conserve memory and download time.

::: info TI-84+ / TI-84+ SE note
The 10-page (160 KB) archive cap applies only to the original TI-83 Plus. A monochrome TI-84+ provides ~480 KB (~30 pages) of shared app and archive space, and a TI-84+ SE provides ~1.5 MB (~94–96 pages).
:::

Apps are always allocated in whole pages. It is not possible for an app to share a page with another app or archived variables. If an app only uses 40 bytes it is still allocated the whole 16K Flash ROM page. And if an app requires 16K+1 bytes, it is allocated exactly two 16K Flash ROM pages. For this reason we say that apps are a 1-Page App or a Multi-Page App. Creating multi-page is a little more complicated than 1-page apps, so we will begin with 1-page apps.

## A Brief Overview of Certificates and Application Signing

::: warning Superseded signing utility
The `Wappsign` utility and TI's commercial signing service in this section are retired. Sign monochrome TI-84+ Flash Apps with the `0104` freeware key using `spasm-ng`, `z88dk-appmake +ti83papp`, or `rabbitsign` (see [RAM Assembly Programs vs. Flash Applications](/ti-84-asm/ram-vs-flash)).
:::

In normal calculator usage, an application is installed in a calculator by downloading it from a PC or another calculator via the link cable. When the app is received, it is examined by the operating system loader for a valid digital signature. All Flash apps to be distributed must be digitally signed before they will be accepted by the operating system. Applications can be signed as freeware or authenticated applications. Freeware applications can run on any TI-83 Plus or Silver Edition calculator (as well as monochrome TI-84+ and TI-84+ SE calculators, which use the same `0104` freeware signing key). The `0104.key` file and `Wappsign` utility are provided with the SDK and can be used to sign applications as freeware. Authenticated applications require a certificate on the calculator and must be signed by TI.

## Creating Applications that Fit On One Page

::: warning Superseded assembler toolchain
Zilog Developer Studio (`ZDS`) in this section is retired. Assemble Z80 Flash Apps with `spasm-ng` (or compile C with `z88dk`; see [C Programming for TI-84+](/ti-84-c/)).
:::

Applications are written in Z80 Assembly language. While there are C to Z80 cross compilers, TI recommends the use of assembly language for efficiency and memory space reasons. The format of the source code depends on the assembler/linker package that you use. With the package TI recommends (`ZDS`), App source code is plain ASCII text. There is no special editor required. You can use any editor (such as Notepad) that can save the file as plain ASCII. The required source code syntax also varies by assembler. The examples and discussions provided by TI conform to the requirements of the Zilog Developer Studio (`ZDS`) assembler and linker.

`ZDS` uses a file naming convention of `*.asm` for all source files containing executable statements and `*.inc` for all include files.

## The Hello Application

TI has provided a sample application called Hello. The source for this application is in the file `hello.asm`. Open this file in a text editor and look at it to get a general idea of the main structural elements. The following sections address these elements.

## Accessing System Resources

The program begins by including the `TI83plus.inc` file. This file is provided by TI. This file includes constant definitions, macros, and system routine entry point definition needed to use system resources.

## Application Headers

The most unique thing about the TI-83 Plus application source code is the long set of data that begins the file. This data is known as the application header. The application header contains information used by the calculator operating system when the user tries to run the application. The operating system uses this information to determine the app name and whether a user is permitted to use it. A valid header must be present as the first data in the source file, prior to any executable statement, in order for the app to run properly.

## Header Creation

The header in the `hello.asm` file can be used for any single page application.

## Calling System Routines

On the TI-83 Plus there are a number of built-in system routines available for an application to use. These routines can not be called directly using the standard Z80 call instruction. In order to call a system routine, you must use a statement of the form:

```asm
    B_CALL  routine
```

In this example, `routine` is the name of any system routine. `B_CALL` is a macro defined in the system include file.

## Accessing System Variables

Certain fixed locations in RAM are defined for system code usage. The contents of these locations typically affect some standard system behavior. System routines sometimes use the variables, so they are in effect parameters to the system calls. To access one of these variables, you use its symbolic name (e.g., `curRow`). The variable names are defined in the system include file, `TI83plus.inc`.

## Defining a String

Many system routines operate on null-terminated strings, which are a series of characters followed by the byte `00h`. The assembler supports null-terminated string creation through use of the directive `.asciz`. This permits you to type the string in readable text instead of defining each byte separately. Each character of the string is translated to its ASCII code and stored at the current location and a null character is then appended. In our example, we define a label that points to the first character of the string so that we can point to the string in our system calls.

## Erasing the Screen

To erase the screen, the example does the system call.

```asm
    B_CALL  ClrLCDFull      ; Clear the screen
```

## Printing Text to the Screen

To print text to the screen, the example uses the system call.

```asm
    B_CALL  PutS            ; Print the hello string from RAM
```

This routine prints a null-terminated string in large text to the screen. It expects you to have already set up the screen row and column where it should start printing the string. The screen rows range from 0 (Top) to 7 (Bottom), and the columns range from 0 (Left) to 15 (Right). You set these values in the system variable `curRow` and `curCol` prior to the call. The **`PutS`** routine expects Z80 register `HL` to contain the address of the first character of the string. It requires that this string be in RAM.

## Copying the String

To copy a string from Flash ROM, where it is defined in your program, into RAM, where the system routine **`PutS`** can use it, you can use the system routine **`StrCopy`**. This routine expects the address of the source string to be in `HL` and the address of the first RAM destination character to be in `DE`. It expects a null-terminated string. The example copies the string Hello into the `OP1` area in RAM (see next paragraph).

## System RAM Registers

The calculator system code performs many operations on floating-point values. It uses a floating-point format that requires up to 11 bytes in certain situations. Since floating-point operations are so common, it defines six 11-byte areas that it uses frequently for storing such numbers. It gives these RAM areas the name `OP1`, `OP2`, `OP3`, `OP4`, `OP5`, and `OP6`. In our example, the system routines **`StrCopy`** and **`PutS`** do not use or modify these areas, so we use six of the eleven `OP1` RAM bytes to temporarily store our string in RAM. In this case, we are just using `OP1`, since changing those locations is harmless; the fact that `OP1` may be used at some later time to pass floating-point data does not matter.

## Reading a Key Press

The system routine **`GetKey`** waits for a user to press a key on the calculator keypad. The example (found in the `hello.asm` file) uses this fact to implement a pause so that you can read the string it printed.

## Exiting an Application

When an application is ready to quit and return control back to the calculator operating system so that normal calculator features will again be available, it must perform the following system call:

```asm
    B_JUMP  JForceCmdNoChar ; Exit the application
```
