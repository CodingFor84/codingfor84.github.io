---
title: Parse, Temporary Variables, and Localization
chapterNumber: 2
sourcePages: "108-114"
breadcrumb:
  - "TI83+ Assembly"
  - "[Developer Guide](/ti-84-asm/dev-guide)"
  - "[TI-83 Plus Specific Information](/ti-84-asm/dev-guide/ti-83-plus-specific-information)"
---

# Parse, Temporary Variables, and Localization

## Function Evaluation

### Parse Routine

The main parser for evaluating expressions/equations.

## Temporary Variables

Temporary variables are created during parsing and execution. Applications that invoke the parser may need to manage or clean up temps.

### Using Temporary Variables

### Managing Temporary Variables

### Deleting Temps and Setting (pTempCnt)

(See Fig. 2.15: TI-83 Plus System RAM for context of pTemp area.)

## Working with TI Language Localization Applications

TI has made available applications that change the language used for functions commands and strings, from English to an alternate language. Applications can take advantage of the language setting by being able to modify their output to match the current language setting, if desired. The language setting is stored in two bytes of RAM. The table below matches each language with their corresponding values. The values are stored in RAM locations localLanguage and localLanguage+1.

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

Table 2.25: Language Table

For example, check if the current language is Spanish:

```asm
                             LD           HL,(localLanguage)                      ; H = sublang,
                                                                                  ; L = main
                             LD           DE,LANG_SPANISH + 256*SUBLANG_SPANISH
         ;
                             B_CALL       CpHLDE                                  ; compare, Z = 1
                                                                                  ; if Spanish
```
