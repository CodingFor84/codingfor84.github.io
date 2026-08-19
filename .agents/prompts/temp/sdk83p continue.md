/pdf-to-markdown-high-quality OK, so I now want to begin the full conversion of `source-material/others/sdk83pguide.pdf` into markdown format.

You must:
- Refer to the /pdf-to-markdown-high-quality skill for the conversion process.
- Read `.agents/instructions/pdf-conversion.md` and `source-material/verbatim-extracts/sdk83pguide/settings.md` for instructions specific to this repo and file.
- Some exceptions to those instructions apply, see below. The ones immediately below take precedence over the instructions in the two files mentioned above.

Important notes:
- Create a map of the entire PDF file, first, to understand its structure and content. Or ensure the existing one is up-to-date and accurate. This will help you determine how to split the content into sections for conversion.
- Short segments of this PDF were partially converted during a previous session, under `source-material/verbatim-extracts/sdk83pguide`. You may consider those specific sections already complete - but these need to be moved to the `content` folder (along with their images). Then continue all other sections of the PDF that have not yet been converted.
- There are some existing pages at `content/ti-84-asm/dev-guide/` that were created from an early conversion attempt. These were NOT converted at quite the same level of quality as this conversion will be, so you may want to consider redoing those pages for consistency and quality.
- Sections (ie. final markdown pages) should be 1-5 PDF pages long, approximately (try to stay below 8). Usually split based on H1/H2 headings, but sometimes H3/H4 headings if sections are getting too long. Ask me if unsure.
- Once converted, place markdown files into `content/ti-84-asm/dev-guide/<CHAPTER>/` with filenames that reflect their section titles. 
- For this run we will NOT be previewing files from the standard `source-material/verbatim-extracts` folder nor using the `temp` folder for previewing. Ignore those steps. Files will be previewed via the main VitePress content folder. Ensure final images are placed here also, ready for publishing. You may still use the `source-material/verbatim-extracts` folder for intermediate work, but the final output should be in the `content` folder.
- Update the sidebar menu as you go in `content/.vitepress/config.ts`, ensuring that the new markdown files are linked appropriately, to assist with preview and approval. The sidebar should reflect the structure of the original PDF, with clear navigation between sections.
- Record any important learnings in the above files to ensure future conversions/passes don't get stuck on the same issue.

Use the /grill-with-docs skill to clarify any ambiguities or uncertainties before starting, and again if you encounter any issues during the conversion process.