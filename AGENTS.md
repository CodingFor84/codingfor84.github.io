# AI Agent Instructions

This repository is a VitePress documentation website for Texas Instruments TI-84+ calculator programming.

## General guidelines

- Be concise. Responses are billed per token, so avoid unnecessary verbosity.

## What this project is

- A static documentation site built with VitePress.
- Content is written in Markdown under `content/`.
- The site is a coding reference for the Texas TI-84+ calculator, including system OS routines, TI-BASIC, and TI-OS system behavior.

## OS

- The development OS for this site is Windows 10.
- When running console commands and writing shell scripts, do NOT use Bash. Use Python, Node, Powershell, or Windows Command Prompt syntax as appropriate. 
- Pay close attention to escaping and quoting rules for these environments. AI LLMs can be prone to generating Bash syntax by default, or create errors due to not following Windows escaping rules.

## Key files and directories

- `package.json` - contains development scripts and dependencies.
- `content/` - all site pages and the VitePress app content.
- `content/index.md` - home page.
- `content/.vitepress/config.ts` - VitePress site configuration.
- `content/.vitepress/theme/` - theme customizations.
- `content/ti-basic/`, `content/tios-system/`, `content/ti-84-asm/` - main topical sections for calculator programming.
- `source-material/` - converted reference text that can be used for source verification.

## TI-OS Routine Generation Workflow

(This was used for initial generation of TI-OS routine reference pages which have since been manually edited for formatting and readability. Future updates may need manual editing or regeneration depending on the nature of the update.)

- The current authoritative TI-OS routine generator is `generate_routine_docs_v3.py`.
- The source input for this pipeline is `source-material/83psysroutines.txt`.
- Generation is two-stage:
	1. Raw export stage writes exact per-routine text files to `source-material/tios-system-raw/`.
	2. Markdown stage converts raw files to `content/tios-system/*.md`.
- Raw export is intended to preserve source content exactly (no normalization or text cleanup in raw files).
- Markdown conversion may normalize problematic conversion artifacts for readability.

### Regeneration rules

- Keep links out of fenced code blocks.
- Do not overwrite these manually maintained files in `content/tios-system/`:
	- `index.md`

### Routine doc generation command

- Run from repo root:
	- `python generate_routine_docs_v3.py`

## Agent guidance

- If any instruction is unclear, conflicting, confusing, or there multiple ways to interpret something, ask for clarification before proceeding. If possible, use the `askQuestions` tool to do this.
- Focus on editing Markdown content and VitePress configuration, not on building a separate application.
- Preserve the existing site structure and navigation conventions in `content/.vitepress/config.ts`.
- When adding new pages, keep them under the appropriate section directory and update sidebar/navigation items if needed.
- Use `markdown-it-multimd-table` and the existing custom icon plugins where appropriate; do not replace them without confirming the effect on site rendering.
- The `markdown-it-multimd-table` plugin is used for enhanced table formatting, such as headerless tables and cell merging with `||` syntax. Use this syntax for tables that require it.
- Avoid changing the original `source-material/` files unless the user specifically asks to update reference text conversions.
- For PDF-to-Markdown conversion work, preserve the source page order, indentation, list nesting, and note/callout structure from the PDF renderings; do not flatten those into generic prose during the first pass.
- Keep fenced assembly/code examples raw. Do not add inline Markdown formatting inside a fenced code block.

## Notes

- There is no existing `.github/copilot-instructions.md`; this file is the primary source of AI guidance for this repository.
- The site is configured for AU English (`lang: 'en-AU'`) and uses `dark` appearance by default.
