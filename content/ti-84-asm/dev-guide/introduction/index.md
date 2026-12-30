---
title: Introduction
chapterNumber: 1
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "11-12"
printedPages: "1-2"
section: Introduction
pageCoverage: "11-12 full"
flags:
  - "PDF outline nests Conventions / Purpose / Structure under TI-83 Plus Developer Guide; live page uses Introduction as H1 and those three as H2"
  - "B_CALL routine: routine is italic in the PDF"
  - "[operands] is italic in the optional-parameters example"
---

# Introduction

**TI-83 PLUS DEVELOPER GUIDE**

This guide contains information necessary to develop applications for the TI-83 Plus calculator. It addresses basic environmental specifics and development guidelines. This guide covers TI-83 Plus calculator specific information, processes, and development tools.

::: info TI-84+ / TI-84+ SE note
Almost everything in this guide applies directly to the monochrome TI-84+ and TI-84+ Silver Edition, which share the same Z80 architecture and OS conventions. Key differences on the TI-84+ family: switchable 6/15 MHz CPU speed, 48 KB or 128 KB physical RAM (32 KB mapped at once, ~24 KB User RAM), larger Flash ROM (1 MB / 64 pages on TI-84+; 2 MB / 128 pages on TI-84+ SE), a mini-USB OTG port alongside the 2.5 mm link port, programmable crystal timers and a Real-Time Clock (RTC), and OS 2.21–2.55MP.

Using a colour **TI-84 Plus CE** (eZ80 CPU)? See the [Models & TI-84+ CE Guide](/models-and-ce) for what differs and which tools to use.
:::

The TI-83 Plus Developer Guide is one of a set of documents supporting the TI-83 Plus calculator. The set includes:

- TI-83 Plus *Graphing Calculator Guidebook* — Describes how to use the calculator
  (provided with the TI-83 Plus calculator).
- TI-83 Plus *Tutorial* — Provides examples that introduce the developer to application
  creation.
- TI-83 Plus *User Interface Guide* — Provides information on the design and
  construction of the user interface.

To access these guides visit our web site.


## Purpose of this Guide

The types of programs that can be created on the TI-83 Plus calculator include:

- RAM-based TI-BASIC programs
- RAM-based assembly programs
- Flash ROM-based applications

This guide addresses RAM-based assembly programs and Flash ROM-based application development.

## Structure of this Guide

- Chapter 2 provides an in-depth view of the TI-83 Plus physical and logical memory
  structures, and the various drivers, tools, and utilities available to the developer.
- Chapter 3 presents several processes including the application development
  process, the signature process, the testing process, and the release/distribution
  process.
- Chapter 4 provides a view of the various development tools.


## Conventions Used in this Guide

The following conventions were adopted for this guide to help make the material easier to read.

**Program text:** All of the program examples are in a non-proportional font that can be distinguished from the guide text.

```asm
    LD      HL,L1name
    B_CALL  Mov9ToOP1       ; OP1 = list L1 name
;
    B_CALL  FindSym         ; look up list variable in OP1
```

**Syntax:** Program instructions (commands and directives) are in all upper case letters.

**Example:**

```asm
    B_CALL  routine
```

**Optional parameters:** These parameters are enclosed in square brackets. Part of a program instruction may be in italics to describe the type of information.

**Example:**

```asm
[label][:]    operation   [operands]   [; comment]
```

**Program layout:** The program statements appear in columns.

**Example:**

```asm
ThisIsALabel:
    LD      A,5
    B_CALL  SystemRoutine   ; call to a system routine
    DEC     A
    JR      NZ,ThisIsALabel
    RET
```
