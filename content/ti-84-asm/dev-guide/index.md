---
title: TI-83 Plus Developer Guide
breadcrumb:
  - "TI83+ Assembly"
chapterNumber: 0
---

# TI-83 Plus Developer Guide

This is the working home for the converted TI-83 Plus developer documentation.

The guide is being rebuilt as a set of smaller Markdown pages so the original structure stays usable while still fitting the site’s navigation model and context limits.

## Current Sections

- [Introduction](./introduction)
- [TI-83 Plus Specific Information](./ti-83-plus-specific-information/) (full Chapter 2 – memory model, drivers, math utilities, error handling, app entry/exit, etc.; see the sub-index for the complete list of pages)

## Notes

- Chapter numbering is preserved in page metadata for cross-reference generation.
- Each page carries breadcrumb metadata for parent navigation only.
- Chapter 1 (Introduction) added as single short MD file.
- Ch2 completed with logical splits (Symbol Table, FPS, per-driver areas, Error Handlers, Math Utils summary, Parse/Temps/Localization, App Entry/Exit). Many Figs still need cropped images (use pdf-render.sh + pdf-crop-diagram.sh on the relevant reader pages; see individual MDs and images/ dir). Hard function tables summarized or listed by category (full details in the companion System Routine Documentation + TI83plus.inc).
- Scripts used throughout (and one bug in pdf-render.sh duplicate flags fixed before bulk work).
- Poppler used for targeted page text (`pdftotext -f/-l`) + page renders as images (stored in images/, embedded relatively). See AGENTS.md for full learnings, extraction approach, and workarounds.
- Context-specific sidebar added in config.ts (appears only under /ti-84-asm/dev-guide/).
