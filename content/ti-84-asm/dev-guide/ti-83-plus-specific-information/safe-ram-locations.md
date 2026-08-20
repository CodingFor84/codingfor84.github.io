---
title: Safe RAM Locations for Application Use
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "28-29"
printedPages: "18-19"
section: Safe RAM Locations for Application Use
pageCoverage: "28 from heading Safe RAM Locations for Application Use; 29 until heading System Variables Area"
flags:
  - "B_CALL DelRes is <pre><code> inside a Markdown table cell; fenced code in table cells breaks VitePress"
---

# Safe RAM Locations for Application Use

If the amount of RAM an application needs is not too great, use safe pieces of RAM that exist in the System RAM area. These are chunks of RAM that are not used by system routines except under rare circumstances. They are, therefore, available as scratch RAM for the application.


|-|-|
| **`saveSScreen`**<br>`(86ECh)` | This is 768 bytes used by the system code only if the calculator automatically powers down (APD). This RAM is safe to use as long as an APD™ cannot occur. See the Keyboard and Automatic Power Down™ (APD™) sections. |
| **`statVars`**<br>`(8A3Ah)` | This is the start of 531 bytes of RAM used to store statistical results. If you use this area, do not compute statistics in your ASM program. Make this `B_CALL` to invalidate statistics, as well.<br><pre><code>    B_CALL  DelRes</code></pre> |
| **`appBackUpScreen`**<br>`(9872h)` | This is the start of 768 bytes of RAM not used by the system. It is intended for ASM and applications. Its size is large enough to hold a bit image of the display, but it can be used for whatever you want. |
| **`tempSwapArea`**<br>`(82A5h)` | This is the start of 323 bytes used only during Flash ROM loading. If this area is used, avoid archiving variables. |


::: warning WARNING:
The RAM is safe to use only until the application exits. Data in any of these areas of RAM may be destroyed between successive executions of an application. Therefore, any data that must remain between executions cannot be kept in these areas. This RAM is only for the variables that can be discarded when the application exits.
:::
