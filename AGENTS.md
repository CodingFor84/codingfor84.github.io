# AI Agent Instructions

This repository aims to be a detailed, in-depth documentation website, built in VitePress, covering Texas Instruments TI-84+ calculator programming. While mostly focused on the monochrome TI-84+ (Z80 CPU), it may also include some information on the TI-84+ CE (eZ80 CPU) - but the differences should be clearly noted. Content is written in Markdown (under `content/`) and includes TI-BASIC, Z80 assembly, system OS routines, RAM and Flash memory layouts, hooks, and other TI-OS system behavior.

## Guidelines for Agents

- **KNOW YOUR LIMITATIONS**
    - If you are asked to do something that is outside your capabilities, explain why and suggest a workaround.
    - If you cannot read or view something the way a human would (e.g. a PDF page, webpage, image, video, interactive element, complex table etc.), explain the limitations and suggest how to proceed (e.g. ask for text extraction, a description of the image, or a simplified table).
    - If you are unsure about something, ask for clarification before proceeding.
- *Ask multiple clarifying questions* rather than making assumptions
  - If you have access to an 'ask questions' tool, use that, especially for multiple-choice questions - it greatly reduces keystrokes for me
  - Batch multiple questions together in a single call where possible, to reduce latency and round-trips, unless later questions depend on earlier answers
  - Try to provide a recommended answer for each question, based on your understanding of the spec, the codebase, and best-practices, highlighting it as the first option
  - Consider adding a "Explain the options in more detail" option. If the user selects it, it indicates they need more information to make a decision, so you should explain details and ramifications of each option and then present the question to the user again.
- Write for a 16-year-old: clear, simple words, short sentences. Sound like a regular person, not a scientist or project planner. Brief — but not so brief the reader has to decode you.
- Lead with the point. Use bullets for lists. Bold the start of a bullet when it helps scanning.
- Glossary terms in [`.agents/CONTEXT.md`](.agents/CONTEXT.md) and real TI terms are fine. Explain a term the first time it appears.
- Full writing rules: [`.agents/writing-style.md`](.agents/writing-style.md) and the **write-plain-english** skill.
- Additional agent skills are located in the parent folder at [`../.agents/skills`](../.agents/skills) - refer to these when relevant 

## OS

- When running console commands and writing shell scripts, if the current environment is Windows, do NOT use Bash. Use Python, Node, Powershell, or Windows Command Prompt syntax as appropriate. 
- Pay close attention to escaping and quoting rules for these environments. AI LLMs can be prone to generating Bash syntax by default, or create errors due to not following Windows escaping rules.

## Key files and directories

- `package.json` - contains development scripts and dependencies.
- `content/` - all site pages and the VitePress app content.
- `content/index.md` - home page.
- `content/.vitepress/config.ts` - VitePress site configuration.
- `content/.vitepress/theme/` - theme customizations.
- `content/ti-basic/`, `content/tios-system/`, `content/ti-84-asm/` - main topical sections for calculator programming.
- `content/ti-84-asm/dev-guide/` — **dev guide**. Published verbatim extract of `sdk83pguide.pdf` (TI-83 Plus Developer Guide). If someone says “dev-guide”, “sdk83p”, or “the SDK guide”, they mean this section.
- `source-material/` - converted reference text that can be used for source verification.

## Agent guidance

- If any instruction is unclear, conflicting, confusing, or there multiple ways to interpret something, ask for clarification before proceeding. If possible, use the `askQuestions` tool to do this.
- Focus on editing Markdown content and VitePress configuration, not on building a separate application.
- Preserve the existing site structure and navigation conventions in `content/.vitepress/config.ts`.
- When adding new pages, keep them under the appropriate section directory and add a sidebar item in `content/.vitepress/config.ts` in the same write (PDF order, matching the nested **dev guide** sidebar). A live page with no sidebar row is missing from the menu.
- Use `markdown-it-multimd-table` and the existing custom icon plugins where appropriate; do not replace them without confirming the effect on site rendering.
- The `markdown-it-multimd-table` plugin is used for enhanced table formatting, such as headerless tables and cell merging with `||` syntax. Use this syntax for tables that require it. (Perhaps we should have a guide for this.)
- Avoid changing the original `source-material/` files unless the user specifically asks to update reference text conversions.
- Keep fenced assembly/code examples raw. Do not add inline Markdown formatting inside a fenced code block.

**PDF conversion / verbatim extract:** use the shared **pdf-to-markdown-high-quality** skill (`../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`) and this repo’s [project-specific PDF conversion rules](.agents/instructions/pdf-conversion.md). Settings for `sdk83pguide.pdf` live at `source-material/verbatim-extracts/sdk83pguide/settings.md`.

## Agent skills

### Issue tracker

Issues live as local markdown under `.agents/issues/<feature>/`. See `.agents/issue-tracker.md`.

### Triage labels

Default five-role vocabulary: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `.agents/triage-labels.md`.

### Domain docs

Single-context: `.agents/CONTEXT.md` + `.agents/adr/`. See `.agents/domain.md`.

### Writing

Human-facing writing (chat, issues, new site pages): [`.agents/writing-style.md`](.agents/writing-style.md). Shared skill: `write-plain-english`.
