# AI Agent Instructions

This repository is a VitePress documentation website for Texas Instruments TI-84+ calculator programming.

## What this project is

- A static documentation site built with VitePress.
- Content is written in Markdown under `content/`.
- The site is a coding reference for TI-84+ routines, TI-BASIC, and TI-OS system behavior.

## Key files and directories

- `package.json` - contains development scripts and dependencies.
- `content/` - all site pages and the VitePress app content.
- `content/index.md` - home page.
- `content/.vitepress/config.ts` - VitePress site configuration.
- `content/.vitepress/theme/` - theme customizations.
- `content/.vitepress/ti-basic.tmLanguage2.json` - custom syntax highlighting for TI-BASIC/8XP.
- `content/ti-basic/`, `content/tios-system/`, `content/ti-84-asm/` - main topical sections for calculator programming.
- `source-material/` - converted reference text that can be used for source verification.

## Development commands

- `npm run dev` — start local VitePress dev server for editing and previewing Markdown pages.
- `npm run build` — build the static site.
- `npm run serve` — serve the built site locally.
- `npm run build-and-serve` — build and then serve the site.

## TI-OS Routine Generation Workflow

- The current authoritative TI-OS routine generator is `generate_routine_docs_v3.py`.
- The source input for this pipeline is `source-material/83psysroutines.txt`.
- Generation is two-stage:
	1. Raw export stage writes exact per-routine text files to `source-material/tios-system-raw/`.
	2. Markdown stage converts raw files to `content/tios-system/*.md`.
- Raw export is intended to preserve source content exactly (no normalization or text cleanup in raw files).
- Markdown conversion may normalize problematic conversion artifacts for readability.

### Regeneration rules

- Prefer fixing conversion issues in `generate_routine_docs_v3.py` and re-running generation, instead of hand-editing generated routine pages.
- Do not re-introduce a standalone post-processing linker pass; routine cross-linking is integrated in the generator.
- Keep links out of fenced code blocks.
- Do not overwrite these manually maintained files in `content/tios-system/`:
	- `index.md`
	- `Bit_VertSplit.md`
	- `CheckSplitFlag.md`
	- `ClearRow.md`
	- `ClrLCD.md`

### Routine doc generation command

- Run from repo root:
	- `python generate_routine_docs_v3.py`

### Validation after regeneration

- Build docs to confirm there are no rendering/build regressions:
	- `npm run build`
- If shell policy blocks npm execution in PowerShell, use `cmd /c npm run build`.

## Agent guidance

- If any instruction is unclear, conflicting, confusing, or there multiple ways to interpret something, ask for clarification before proceeding. If possible, use the `askQuestions` tool to do this.
- Focus on editing Markdown content and VitePress configuration, not on building a separate application.
- Preserve the existing site structure and navigation conventions in `content/.vitepress/config.ts`.
- When adding new pages, keep them under the appropriate section directory and update sidebar/navigation items if needed.
- Use `markdown-it-multimd-table` and the existing custom icon plugins where appropriate; do not replace them without confirming the effect on site rendering.
- The `markdown-it-multimd-table` plugin is used for enhanced table formatting, such as headerless tables and cell merging with `||` syntax. Use this syntax for tables that require it.
- Avoid changing the original `source-material/` files unless the user specifically asks to update reference text conversions.

## Notes

- There is no existing `.github/copilot-instructions.md`; this file is the primary source of AI guidance for this repository.
- The site is configured for AU English (`lang: 'en-AU'`) and uses `dark` appearance by default.
