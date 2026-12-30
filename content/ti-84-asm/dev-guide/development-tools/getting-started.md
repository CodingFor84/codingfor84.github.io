---
title: Getting Started
chapterNumber: 4
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "148-152"
printedPages: "137-141"
section: Getting Started
pageCoverage: "148 from heading Getting Started; 149-151 full; 152 until heading Breakpoints"
flags:
  - "PDF 148 leftover above this file is debugger Installation (belongs to ti-software-simulator-and-debugger.md). PDF 152 leftover from Breakpoints onward is not in this file."
  - "Stopped at Breakpoints on PDF 152. Address Watch Points is also on 152 and is not in this file. Page 152 has no Getting Started body before that heading."
  - "dump_table_grid found no boxed tables on 148-152 (header/footer rules only). Menu trees shipped as nested Markdown lists, not tables."
  - "Home-screen View/Help items sit at XML left 270 (same column as File's dialog names); File items sit at 216. Nested as the same menu-item level."
  - "pdfimages: p148 home screen 454x317 RGB; p149 CPU view 426x238 RGB. crop_figure.py --trim left both unchanged (already flush). p152 Edit Breakpoints 528x301 indexed bitmap is under Breakpoints, not this file."
  - "No Fig. N captions; short alts only, matching debugging-the-application.md."
  - "Keyboard accelerators are Arial, not the keycap font; shipped in backticks with PDF spacing (Ctrl + N vs Alt+F9)."
  - "Ellipses kept as in the PDF: three dots (...) vs U+2026 (…)."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
possibleTypos:
  - "the tool bar icons, which are defined by hovering the cursor over the applicable icon, has selections"
  - "Compare Two Calculator Screen"
  - "GateArray IO Ports Alt+C and OP Table Alt+C"
---

# Getting Started

::: warning Superseded TI-83 Plus SDK tool
This page comes from the original TI-83 Plus Developer Guide and describes the retired Windows TI Flash Debugger. For monochrome TI-84+ testing and debugging, use `ti84emu`, WabbitEmu, or TilEm2 instead.
:::

Click on Start, then Programs, then TI-83 Plus Flash Debugger. The simulator/debugger application presents the following screen.

![Debugger home screen](images/p148-debugger-home.png)

This window is the home screen for the application. Various other windows with selected views are presented which are explained below. The menu selections available from the home screen include:

- **File**
  - **New** — `Ctrl + N`
  - **Open** — `Ctrl + O`
    - Open Selection Dialog box
  - **Recent File** (grayed out)
  - **Exit**
- **View**
  - **Tool Bar** (selected)
  - **Status Bar** (selected)
- **Help**
  - **About TI Flash Debugger**

The tool bar icons, which are defined by hovering the cursor over the applicable icon, has selections for New (File), Open (File), Save (File).

The status bar at the bottom of the window indicates the status of the debugger and simulator. The left side of the status bar indicates the status of the debugger (i.e., Ready). The first box on the right side of the status bar indicates the status of the simulator. In this case, the status of the simulator is halted.

The simulator/debugger uses two files:

`<xyz>.83d` which contains debug information (breakpoints).

`<xyz>.clc` which contains the calculator memory contents, where `<xyz>` is the file name.

The next step is either to create a new debug file or open an existing one. For example purposes, we will create a new debug file. Upon selecting File/New, you must select the calculator model (TI-73, TI-83 Plus, or TI-83 Plus Silver Edition) you wish to simulate. Once you have selected a calculator model, the following CPU view is presented with additional selections on the menu bar and tool bar as noted below.

![CPU view](images/p149-cpu-view.png)

- **File**
  - **New** — `Ctrl + N`
  - **Open** — `Ctrl + O`
    - Open Selection Dialog Box
  - **Close**
  - **Save** — `Ctrl + S`
  - **Save As...**
    - Save As Selection Dialog Box
  - **Recent File** (grayed out)
  - **Exit**

- **Debug**
  - **Go** — `F5` — Starts the debugger
  - **Stop** (grayed out) — Stops the debugger
  - **Step** — `F11` — Allows single instruction stepping
  - **Step Over** — `F10` — Steps over `CALL` and `B_CALL` instructions.
  - **Breakpoints...** — `Alt+F9`
    - Edit Breakpoints Dialog Box
  - **Address Watch Points…** — `Alt+F8`
    - Address Watch Points Dialog Box
  - **Trace Options...** — `Alt+F7`
    - Trace Option Dialog Box
  - **Enable IO Trace**
    - IO Trace Option Dialog Box

- **View**
  - **CPU** — `Alt+0`
  - **Disassembly** — `Alt+1`
  - **Flash** — `Alt+2`
  - **RAM** — `Alt+3`
  - **Flash Monitor** — `Alt+4`
  - **RAM Monitor** — `Alt+5`
  - **Memory Map** — `Alt+6`
  - **Calculator** — `Alt+7`
  - **Symbol Table** — `Alt+8`
  - **GateArray IO Ports** — `Alt+C`
  - **Display** — `Alt+9`
  - **Trace Log** — `Alt+A`
  - **IO Buffer** — `Alt+B`
  - **OP Table** — `Alt+C`
  - **Toolbar** (selected)
  - **Status bar** (selected)
  - **Calc On Top**
  - **Clear Flash Monitor**
  - **Clear RAM Monitor**

- **Window**
  - **Cascade**
  - **Tile**
  - **1 CPU**

- **Load**
  - **Application...** — `Ctrl+F`
    - Load Application (Hex) File Dialog Box
  - **RAM File...** — `Ctrl+R`
    - Load RAM File Dialog Box

- **Link**
  - **Setting** — `Ctrl+L`
    - Link Settings Dialog Box

- **Tools**
  - **Key Press Recording Setup…**
  - **Start Key Press Recording**
  - **End Key Press Recording** (grayed out)
  - **Key Press Playing Setup…**
  - **Start Key Press Playing**
  - **End Key Press Playing** (grayed out)
  - **Mouse Cursor Tracking Enable**
  - **Save Current Calculator Screen**
  - **Display a Calculator Screen**
  - **Compare Two Calculator Screen**

- **Help**
  - **About TI Flash Debugger**
