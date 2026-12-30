---
title: Architecture
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "13"
printedPages: "3"
section: Architecture
pageCoverage: "13 full"
flags:
  - "PDF page 13 also has the Chapter 2 title block (2 TI-83 Plus Specific Information) above Architecture; live H1 is Architecture"
  - "Fig. 2.1 crop used --bbox 100,236,320,255 (letter points, origin top-left). crop_figure --suggest was too narrow for the drawn triangle"
---

# Architecture

Fig. 2.1 represents the TI-83 Plus architecture, which is composed of several layers and elements.

![Fig. 2.1: TI-83 Plus Architecture](images/fig-2-1-ti-83-plus-architecture.svg)

The **Hardware** layer contains the functional components of the unit — the Z80 processor, Random Access Memory (RAM), Flash ROM (also called Flash), Read Only Memory (ROM), and TI BASIC (not included in this guide).

The **Drivers** layer contains assembly language-controlled functions such as the keypad, battery, display, and input/output.

The **Tools and Utilities** layer contains the elements that provide text, drawing tools, and utility routines.

The **Programming** layer contains the user interface — screen, keyboard, and the basic unit functionality. In addition, it provides the capability to load TI BASIC programs (keystroke), assembly programs that execute in RAM, and application programs that execute in Flash ROM.

This chapter explains the Hardware layer, Drivers layer, and Tools and Utilities layer. Chapter 3 explains the Programming layer.

::: info TI-84+ / TI-84+ SE note
Monochrome TI-84+ and TI-84+ SE calculators keep this same four-layer Z80 architecture. At the Hardware and Drivers layers they add 6/15 MHz clock switching, extra RAM and Flash pages, a mini-USB OTG controller, programmable crystal timers, and a Real-Time Clock (RTC).
:::
