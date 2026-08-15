/grill-with-docs Time to nut-out issue 01.

Past attempts at converting an 180+ page PDF into separate markdown files caused lots of issues and having to do lots of cleanup. Not good.

I want a more robust procedure for AI agents to follow that will reduce the issues.

What I'm expecting in the final result after PDF conversion ("the rules"):

- When tracking PDF page numbers, always refer to the PDF page numbers, not the printed page numbers. The only exception is when updating references within the text (eg. "See page 14 for how to...") in which case you may need to keep a map of PDF page numbers to printed page numbers.
- Faithful, word-for-word accuracy, no rephrasing, unless you're 90% sure it's a typo
- Some PDFs are "tagged" and have a metadata structure that can be used to extract the text in a more structured way. If the PDF is tagged, use that to faithfully reproduce the text, otherwise use other methods.
- DON'T just extract a text-only representation of the document: while you may pickup the "gist", you will miss important formatting, images, formulas, etc.
- Headers and footers should be stripped out
- Heading levels must match those from the original document, as close as you can determine
- Bold, italic, monospace font styles should be converted accurately
- Other text styling (color, size, font, etc.) should be stripped out, unless it has specific meaning within the text.
- Code labels, memory addresses, and variable/function names should be wrapped in backticks
- Bullet points should be converted accurately, including nesting of bullets at several layers deep (which sometimes extends across pages)
- Paragraph breaks should remain faithful to original (although this can sometimes be a challenge to detect, to discuss)
- Since markdown does not support indented headings or paragraphs, these should be non-indented. Paragraphs should also have no leading spaces, unless they are meaningful (eg. assembly code).
- Track the context across pages, so that if a bullet point is split across pages, it is still treated as one bullet point. Same for paragraphs, tables, and code blocks.
- Code blocks should be converted accurately, with the language specified after the triple back-ticks. Indenting should remain as faithful to the original as possible. Excess leading spaces should be removed *unless* they're meaningful, such as in assembly (where statements in column 1 have a different meaning to those indented).
- Tables should be converted accurately. 
  - Simple tables (with no spanning columns) should be converted to Markdown tables.
  - Tables that span across pages should be combined into a single final table.
  - If the table has no header row, ask the user whether to use headerless markdown tables, add a header row, or convert to HTML tables instead.
  - More complex tables (especially those involving colspans, rowspans, bullets/paragraphs within a cell) should be converted to HTML tables instead, to maintain the formatting. Or if you think a table could be simplified to a basic Markdown one without any loss in meaning, ask the user what to do.
- Multi-column layouts should be converted to a single column, with the text in the order it appears on the page (left column first, then right column). If the text is not in a logical order, flag for user review.
- If the PDF has a table of contents, it is not necessary to reproduce it in the final Markdown, however it may contain helpful metadata such as section titles, heading levels, page numbers, etc. so may be kept for this purpose. It should be faithful to the original. If the table of contents is split across pages, combined into a single one.
- An index of page numbers at the end of a PDF is not necessary to reproduce in the final Markdown. 
- Hyperlinks should remain pointed to their original locations (except in rare cases where there is blue underlined text that is not a hyperlink, in which case flag it as an anomaly for the user to decide what to do)
- Math formulas should be converted to LaTeX if possible, or an image if not. 
- Vector diagrams should be converted to SVG if possible, or an image if not. Only the vector diagram itself should be converted, not the rest of the surrounding page.
- Raster images should be extracted faithfully (without conversion/compression already in JPG/PNG form), at their original resolution, and saved to a separate folder. Convert to PNG if in some other form. The image should be referenced in the Markdown file with a relative path to that folder.
  - Images that are purely decorative (eg. a border around a page or a table) should be stripped out, unless they are part of a larger diagram that is meaningful.
- Boxed text (eg. notes, warnings, tips, etc.) should be converted to VitePress admonitions, with the appropriate type (eg. `:::note`, `:::warning`, etc.), with a custom title if needed. If the boxed text is split across pages, it should be treated as one box. 
- During conversion, agents should flag any noteworthy issues/anomalies before proceeding onto subsequent steps/pages, and confirm how they should be handled. Will reduce clean-up later.
- Page-references within the text (such as "See page 14 for how to...") should remain as is on first pass, but flag for later update.

There may be a few other rules that we need to add, but this is a good starting point. See also .agents/instructions/pdf-sdk83pguide-conversion.instructions.md for other issues that have been encountered in the past.

PDFs that are entirely image-based (eg. scanned documents) are not a priority for now, but we may need to handle them in the future. For now, we can just flag them as "image-based" and skip them.  However images *within* a PDF that is otherwise text-based should be extracted as described above.

What I think we need:

- A clear "skill" that contains a robust step-by-step process (that we work together on and iteratively improve). Ideally this becomes a skill that can be used on other projects and other developers. The main one should NOT be specific to our use case only. If there are more specifics to the TI docs that need noting, perhaps we store them in another file or skill (although I'm hoping these will be more minimal once the main one is robust).
- The skill should also have clear rules about how to handle various scenarios encountered.

How we might achieve that:

- There will probably need to be a combination of command line tools, scripts (to ease and standardise the tool use), plus some of the agents own judgement. Shouldn't rely on any one of those. Agents should be clearly instructed on how to use the tools, and when to use their own judgement. 
- The skill should be robust enough that it can handle a variety of documentation-style PDFs, and not just the TI docs.
- Skill should not target any one specific AI model (eg. Grok), but should be usable by other models also
- We'll need to decide the process, which may need multiple "passes".
- Will need to consider how to handle the output of each pass, and how to check it for accuracy before proceeding to the next pass. This may involve some human review, or some automated checks, or both.
- Will need to consider context window limits, so that the skill can handle large PDFs without losing context. This may involve breaking the PDF into smaller chunks, or using a memory system to keep track of context across pages.
- May need to require the agent to handle a small number of pages at a time, and then combine the results into a single final output. This has the benefit of finding issues early in the process, BUT it may also introduce issues with context and content split across pages. So will need to consider how to handle that.

There are already several "PDF to markdown" tools and skills out there, but none of the ones I've tested are robust enough to handle the issues we've encountered. Research existing options for ideas, but be careful about relying on them to be the final solution. We may need to create our own robust process that can handle the issues we've encountered.

Issues with existing command line tools:

- Some tools extract only text, losing formatting, images, tables, etc.
- Some tools extract text in a way that is not faithful to the original, such as losing bullet points, changing heading levels, or reflowing text in a way that changes the meaning.
- Tools that extract PDF to HTML *do* often retain some useful formatting information (sometimes), such as color, font size, and font family, but this is often abstracted into CSS classes without semantic HTML tags, so can be difficult to work with. And watch for content that is out-of-order, such as multi-column layouts, tables, and other complex formatting.
- Some tools have issues with multi-column layouts, tables, and other complex formatting

Here are some existing agent skills that may be useful to look at for ideas:

https://www.skills.sh/duc01226/easyplatform/pdf-to-markdown
https://www.skills.sh/pspdfkit-labs/nutrient-skills/pdf-to-markdown
https://www.skills.sh/aliceisjustplaying/claude-resources-monorepo/pdf-to-markdown
https://www.skills.sh/aliceisjustplaying/claude-skill-pdf-to-markdown/pdf-to-markdown
https://www.skills.sh/pamelafox/presentation-skills/pdf-to-markdown
https://www.skills.sh/site/smithery.ai/pdf-to-markdown
https://www.skills.sh/site/modelscope.cn/pdf-to-markdown-converter
https://www.skills.sh/fuzhiyu/researchprojecttemplate/mistral-pdf-to-markdown
https://www.skills.sh/krishagel/geoffrey/pdf-to-markdown
https://www.skills.sh/allenai/asta-plugins/pdf-extraction
https://www.skills.sh/github/awesome-copilot/convert-pdf-to-md
https://www.skills.sh/peng-ym/pdf-to-markdown/pdf-to-markdown
https://www.skills.sh/jay-seol-labor/pdf-to-markdown-skill/pdf-to-markdown
https://www.skills.sh/allenai/asta-plugins/pdf-text-extraction








