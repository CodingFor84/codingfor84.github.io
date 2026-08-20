---
title: Working with TI Language Localization Applications
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "124"
printedPages: "114"
section: Working with TI Language Localization Applications
pageCoverage: "124 full; Entering and Exiting an Application Properly starts on 125"
flags:
  - "Heading confirmed on PDF 124 (TOC printed 114). Entering and Exiting an Application Properly starts at the top of PDF 125; this file stops before that heading"
  - "dump_table_grid found Table 2.25 (14 rows x 3 cols) but merged Language / Main language / Sub Language into the middle cell on most rows. Rebuilt from the page picture + XML left + layout"
  - "Table 2.25 is a simple boxed 3-column grid; shipped as a Markdown table. LANG_* / SUBLANG_* are Arial in the PDF, backticked as identifiers"
  - "pdfimages empty on PDF 124; no figures. pdftoppm reported no display font for Symbol (unused on this page)"
  - "Distiller bold comma after For example not kept as bold"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet"
possibleTypos:
  - "functions commands and strings"
  - "The values are store in RAM"
---

# Working with TI Language Localization Applications

TI has made available applications that change the language used for functions commands and strings, from English to an alternate language. Applications can take advantage of the language setting by being able to modify their output to match the current language setting, if desired. The language setting is stored in two bytes of RAM. The table below matches each language with their corresponding values.

The values are store in RAM locations `localLanguage` and `localLanguage+1`.

| Language | Main language | Sub Language |
| --- | --- | --- |
| English | `LANG_ENGLISH` | `SUBLANG_ENGLISH` |
| Danish | `LANG_DANISH` | `SUBLANG_NEUTRAL` |
| Dutch | `LANG_DUTCH` | `SUBLANG_DUTCH` |
| Finnish | `LANG_FINNISH` | `SUBLANG_NEUTRAL` |
| French | `LANG_FRENCH` | `SUBLANG_FRENCH` |
| German | `LANG_GERMAN` | `SUBLANG_GERMAN` |
| Hungarian | `LANG_HUNGARIAN` | `SUBLANG_NEUTRAL` |
| Italian | `LANG_ITALIAN` | `SUBLANG_ITALIAN` |
| Norwegian | `LANG_NORWEGIAN` | `SUBLANG_NEUTRAL` |
| Polish | `LANG_POLISH` | `SUBLANG_NEUTRAL` |
| Portuguese | `LANG_PORTUGUESE` | `SUBLANG_PORTUGUESE` |
| Spanish | `LANG_SPANISH` | `SUBLANG_SPANISH` |
| Swedish | `LANG_SWEDISH` | `SUBLANG_NEUTRAL` |

**Table 2.25: Language Table**

For example, check if the current language is Spanish:

```asm
    LD      HL,(localLanguage)                     ; H = sublang,
                                                   ; L = main
    LD      DE,LANG_SPANISH + 256*SUBLANG_SPANISH
;
    B_CALL  CpHLDE                                 ; compare, Z = 1
                                                   ; if Spanish
```
