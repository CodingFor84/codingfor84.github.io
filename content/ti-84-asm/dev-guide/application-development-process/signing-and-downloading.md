---
title: Signing the Application
chapterNumber: 3
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "146"
printedPages: "134"
section: Signing the Application
pageCoverage: "146 from heading Signing the Application"
flags:
  - "PDF 146 is split. Debugging leftover (Flash-modify intro through step 12) is owned by debugging-the-application.md and is not in this file."
  - "Both teal size-27 heads on this page (Signing the Application and Downloading the Application) are combined here. Live H1 is Signing; Downloading is H2."
  - "Stops before Chapter 4 title Development Tools on PDF 147."
  - "dump_table_grid found no boxed tables on 146 (header/footer rules only)."
  - "pdfimages -list empty on 146; no figures."
  - "pdftotext reported no display font for Symbol (unused on this page)."
  - "XML extra space after applications. before Please dropped (pdftotext has one space)."
  - "check_extract on 146 will be low because the Debugging leftover is still on the page."
  - "settings.md progress / page-coverage were not updated (explicit instruction)."
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet."
---

# Signing the Application

::: warning Superseded TI-83 Plus SDK workflow
This page comes from the original TI-83 Plus Developer Guide and describes retired Windows utilities (`Wappsign`, `TI-GRAPH LINK`, and legacy TI Connect). Sign monochrome TI-84+ Flash Apps (`.8xk`) with `spasm-ng`'s built-in `0104` freeware key, `z88dk-appmake +ti83papp`, or `rabbitsign` (see [RAM Assembly Programs vs. Flash Applications](/ti-84-asm/ram-vs-flash)), and transfer them over USB with TI Connect CE.
:::

Texas Instruments has provided the `Wappsign` (Windows appsign) utility to allow you to easily sign your applications. Please refer to the `Wappsign` User’s Guide for more information.

## Downloading the Application

You can use the TI GRAPH LINK™ program or TI Connect™ to download the app to the calculators.
