---
title: Nested Error Handlers
chapterNumber: 2
breadcrumb:
  - "TI83+ Assembly"
source: sdk83pguide.pdf
pdfPages: "111-112"
printedPages: "101-102"
section: Nested Error Handlers
pageCoverage: "111 from heading Nested Error Handlers; 112 until heading Utility Routines"
flags:
  - "PDF 111 leftover Error Handlers omitted (this file starts at Nested Error Handlers; heading at top of the page after the header)"
  - "PDF 112 leftover Utility Routines omitted (heading at top of the page; no Nested Error Handlers body on 112)"
  - "dump_table_grid found no boxed tables on 111 (header/footer plus Fig. 2.14 rules). Page 112 table is Table 2.17 in Utility Routines, not this section"
  - "Fig. 2.14 is drawn (pdfimages empty on PDF 111). Crop --bbox 103,239,439,330 (letter media box) includes the flowchart boxes, arrows, and the Fig. 2.14 caption; caption not restated. --suggest 103,239,439,335 nicked the sentence under the caption"
  - "Distiller bold comma after JErrorNo) not kept as bold"
  - "Extra Distiller spaces after TI-83 Plus stripped"
  - "settings.md progress / page-coverage were not updated (explicit instruction)"
  - "content/.vitepress/config.ts was not updated (explicit instruction); live page has no sidebar row yet"
inTextPageRefs:
  - "See the System Routine Documentation for details on the JError and JErrorNo routines."
possibleTypos:
  - "B_JUMPS"
---

# Nested Error Handlers

Error handlers can be nested inside of each other. The last error handler initiated will be notified of any error that occurs. When the first handler is notified of the error, none of the previous handlers initiated are notified. If the handler ignores the error or handles it on its own, execution continues on with the other handlers still installed.

If that first error handler `B_JUMPS` back to the system error handler, (**`JError`** or **`JErrorNo`**), the error handler that was initiated before the one that was just tripped is now tripped itself.

Fig. 2.14 below shows the flow of the error with three nested error handlers initiated.

![Fig. 2.14: Error Flow](images/fig-2-14-error-flow.svg)

See the System Routine Documentation for details on the `JError` and `JErrorNo` routines.
