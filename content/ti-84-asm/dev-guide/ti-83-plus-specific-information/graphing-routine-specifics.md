---
title: Graphing Routine Specifics
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "98-101"
printedPages: "88-91"
section: Graphing Routine Specifics
pageCoverage: "98 from heading Graphing Routine Specifics; 99-100 full; 101 until heading Run (Busy) Indicator"
flags:
  - "PDF 98 body starts at heading Graphing Routine Specifics; no Drawing leftover on this page"
  - "PDF 101 leftover from heading Run (Busy) Indicator omitted (heading at top of the page; no Graphing body on 101)"
  - "dump_table_grid found no boxed tables on 98-101 (header/footer rules only); hanging name|meaning lists rebuilt from page PNGs + XML"
  - "Fig. 2.13 is drawn (pdfimages empty on PDF 98). Crop --bbox 96,218,337,244 (letter media box) includes the four corner labels, the box, and the Fig. 2.13 caption; caption not restated. --suggest 96,184,337,290 included the paragraph above the figure and the sentence below the caption"
  - "Entry Points (Cpoint / Cline, Regraph / HorizCmd, ZooDefault / ZmDecml, SetFuncM / SetSeqM) and System flags lists shipped as headerless -|- tables"
  - "plotSScreen is bold italic Arial; Regraph in the PDspGrph meaning is bold Arial; shipped with backticks plus that emphasis"
  - "ZmInt / ZmSquare / ZmDecml deltas are Symbol-font U+2206 (∆); shipped as ∆X / ∆Y"
  - "Symbol-font bullets written as Markdown -; nested System flags / Entry Points are Times New Roman en-dashes, also -"
  - "Extra Distiller spaces after TI-83 Plus stripped (headers/footers). Distiller bold spaces after WINDOW, split screen, Split Screen, plotSScreen, line, and X ,or Y stripped"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet"
inTextPageRefs:
  - "see the Split Screen section of this document"
  - "See the System Routine Documentation for further information."
possibleTypos:
  - "either the X ,or Y window settings are changed"
---

# Graphing Routine Specifics

The following section covers graph WINDOW settings, graphing in a split screen, and graphing routines and system flags.

## Graph WINDOW Settings

Fig. 2.13 below shows how the graph window is bounded by the current WINDOW settings.

![Fig. 2.13: Graph WINDOW Setting](images/fig-2-13-graph-window-setting.svg)

Graphing routine parameters (points) can be defined outside of the WINDOW settings. Those settings only define what is currently viewed in the display.

## Graphing in a Split Screen

If either Horizontal or Vertical (G-T) split screen is the current mode, the graphing routines will be limited to the section of the display designated for graphing by the mode setting.

For more information about disabling any split screen, see the Split Screen section of this document.

## Graphing Routines and System Flags

The graphing routines are grouped by common attributes into four groups. See the System Routine Documentation for further information.

- Routines that do not automatically display or redraw the current graph screen. These routines will draw over the existing contents of the display.

  - System flags

    |-|-|
    | `plotLoc`, (`IY` + `plotFlags`) | 0 = draws affect both the display and the Graph backup buffer, ***`plotSScreen`***. <br> 1 = draws affect the display only. |
    | `bufferOnly`, (`IY` + `plotFlag3`) | 1 = draws affect the graph backup buffer ***`plotSScreen`*** only. |

  - Entry Points

    |-|-|
    | **`Cpoint`** | Darkens, lightens, or reverses a graph coordinate point defined in `OP1`/`OP2`. |
    | **`CpointS`** | Darkens, lightens, or reverses a graph coordinate point defined in `FPS1`/`FPST`. |
    | **`Cline`** | Darkens a line between two graph coordinate points defined in `OP1`/`OP2` and `OP3`/`OP4`. |
    | **`ClineS`** | Darkens a line between two graph coordinate points defined in `FPS3`/`FPS2` and `FPS1`/`FPST`. |
    | **`UCLineS`** | Erases a line between two graph coordinate points defined in `FPS3`/`FPS2` and `FPS1`/`FPST`. |
    | **`DarkPnt`** | Darkens a graph coordinate point defined in `OP1`/`OP2`. |
    | **`DrawCirc2`** | Draws a circle given the center, a graph coordinate point in `FPS2`/`FPS1`, and the radius in `FPST`. |

- Routines that will automatically display or redraw the current graph screen before executing. If the graph does not need to be redrawn, the contents of the graph backup buffer, ***`plotSScreen`***, are copied to the display.

  - System flags

    |-|-|
    | `bufferOnly`, (`IY` + `plotFlag3`) | 1 = draws affect the graph backup buffer ***`plotSScreen`*** only. |

  - Entry Points

    |-|-|
    | **`Regraph`** | Graphs any selected equations in the current graph mode, and also any selected statplots. |
    | **`PDspGrph`** | Tests if the graph of the current mode needs to be redrawn. If so, call the **`Regraph`** routine, otherwise copies ***`plotSScreen`*** to the display. |
    | **`PointCmd`** | Darkens, lightens, or reverses a graph coordinate point defined in (`FPS2`, `FPS1`). |
    | **`LineCmd`** | Darkens a line between two graph coordinate points defined in (`FPS3`, `FPS2`) and (`FPS1`, `FPST`). |
    | **`UnLineCmd`** | Erases a line between two graph coordinate points defined in (`FPS3`, `FPS2`) and (`FPS1`, `FPST`). |
    | **`DrawCmd`** | Graphs an equation variable in `FPST`. |
    | **`InvCmd`** | Graphs an equation variable in `FPST` along the Y-axis instead of the X-axis. |
    | **`CircCmd`** | Draws a circle given the center, a graph coordinate point in (`FPS2`, `FPS1`), and the radius in `FPST`. |
    | **`VertCmd`** | Draws a vertical line at the X value in `FPST`. |
    | **`HorizCmd`** | Draws a horizontal line at the Y value in `FPST`. |

- WINDOW zooming routines, which automatically display or redraw the current graph screen, will not redraw after changing the window settings.

  - Entry Points

    Change the WINDOW settings such that:

    |-|-|
    | **`ZooDefault`** | The default settings are set, (-10,10) for both the X and Y ranges. |
    | **`ZmFit`** | All selected functions are fully visible in the display. |
    | **`ZmInt`** | `∆X` and `∆Y` = 1.0 given a new center (`OP1`, `OP5`). |
    | **`ZmPrev`** | The settings that were set before the latest zoom. |
    | **`ZmSquare`** | `∆X` = `∆Y`, either the X ,or Y window settings are changed. |
    | **`ZmStats`** | All selected statplots are fully visible in the display. |
    | **`ZmTrig`** | Appropriate for graphing trig functions dependent upon the current trig mode. |
    | **`ZmUsr`** | The settings that were saved by the last `ZoomSto` executed. |
    | **`ZmDecml`** | (0,0) is in the center and `∆X` and `∆Y` = .1. |

- Routines that change the current graph mode.

  - Entry Points

    |-|-|
    | **`SetFuncM`** | Switches to function mode. |
    | **`SetParM`** | Switches to parametric mode. |
    | **`SetPolM`** | Switches to polar mode. |
    | **`SetSeqM`** | Switches to sequence mode. |
