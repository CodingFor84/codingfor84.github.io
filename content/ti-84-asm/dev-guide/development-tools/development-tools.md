---
title: Development Tools
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "147-148"
printedPages: "137"
section: Development Tools
pageCoverage: "147 full; 148 until heading Getting Started"
possibleTypos:
  - "Now lets look"
flags:
  - "PDF 147 is the Chapter 4 title page (big 4, no printed page number); live H1 is Development Tools"
  - "Distiller small-caps DEVELOPMENT ARCHITECTURE / Z80 DEVELOPMENT SYSTEM / INSTALLATION / TI SOFTWARE SIMULATOR AND DEBUGGER shipped as title case (TOC / drop-cap pattern)"
  - "http://www.zilog.com is body-color in XML (plain text); http://www.zilog.com/support/sd.html is blue (font 5) and is a markdown link"
  - "PDF 148 leftover starts at Getting Started (screenshot + File menu are not in this file)"
  - "dump_table_grid on 147-148 found no boxed table (title rules / header-footer rules only)"
  - "pdfimages has one bitmap on 148 (debugger home screen); it sits under Getting Started, so it is not extracted here"
  - "check_extract on 147-148 will be low because Getting Started leftover is on 148"
  - "Two Installation headings: ZDS install is H2 (blue drop-cap); debugger install is H3 (teal, nested under TI Software Simulator and Debugger)"
  - "settings.md and content/.vitepress/config.ts were not updated (explicit instruction)"
---

# Development Tools

## Development Architecture

The TI development architecture is based on the TI simulator/debugger using the Zilog Developer Studio software. In the following sections, we will address the TI simulator/debugger and the related tools used to develop applications for the TI-83 Plus calculator.

## Z80 Development System

Zilog Developer Studio is a programming suite made by Zilog to compile assembly code for its microprocessors, including the Z80 used in many Texas Instruments graphing calculators. ZDS may have several advantages in that it is graphical, has a built-in editor, and most importantly, it is free. You may wish to consult Zilog’s web site at http://www.zilog.com for more information. This documentation is currently written for version 3.62 of ZDS.

## Installation

ZDS is easily obtained for free from Zilog’s web site. A link to download the current version is present on their software downloads page at [http://www.zilog.com/support/sd.html](http://www.zilog.com/support/sd.html). Download the installer and run it. Follow the instructions to install the ZDS suite. This will install the software on your computer and place a link to it in your Start menu. Now lets look at the simulator/debugger.

## TI Software Simulator and Debugger

### Introduction

The TI-83 Plus simulator provides the capability to simulate the TI-83 Plus calculator to allow debugging of applications. The following is a detailed description of the various menu options, screens, and operations.

### Installation

To install the TI Flash Debugger, run the installation file that has been furnished with the SDK package.
