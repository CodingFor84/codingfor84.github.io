# AI Agent Instructions

Read before you write. Other users or agents may be making changes in the project folder. Whenever you touch a file that you haven't looked at in the immediate step, always re-read the relevant portion. Never assume the file on disk matches what was in memory earlier.

> If user invokes a skill, this is a rigorous workflow you must follow, it's not optional. Skill workflows MUST survive compaction and remain intact *verbatim*, not condensed. Do not work from a compacted summary. **Post-Compaction Rule**: Whenever `<CONTEXT_SUMMARY>` is present in your context (meaning compaction has occurred) and you are instructed to use or continue a skill or slash-command workflow, your **first action** MUST be to call `read_file` on that skill's `SKILL.md` (and any related tickets or work-in-progress files) to restore the full instructions before taking any other step. Never rely on the summarized bullets of a skill in `<CONTEXT_SUMMARY>`.

This repository aims to be a detailed, in-depth documentation website, built in VitePress, covering Texas Instruments TI-84+ calculator programming. While mostly focused on the monochrome TI-84+ (Z80 CPU), it may also include some information on the TI-84+ CE (eZ80 CPU) - but the differences should be clearly noted. Content is written in Markdown (under `content/`) and includes TI-BASIC, Z80 assembly, system OS routines, RAM and Flash memory layouts, hooks, and other TI-OS system behavior.

## Guidelines for Agents

- **KNOW YOUR LIMITATIONS**
    - If you are asked to do something that is outside your capabilities, explain why and suggest a workaround.
    - If you cannot read or view something the way a human would (e.g. a PDF page, webpage, image, video, interactive element, complex table etc.), explain the limitations and suggest how to proceed (e.g. ask for text extraction, a description of the image, or a simplified table).
    - If you are unsure about something, ask for clarification before proceeding.
- *Ask multiple clarifying questions* rather than making assumptions
  - Use the `ask_question` tool (or similar) for all multiple-choice questions - it greatly reduces keystrokes for me
  - Do NOT follow the text-based question format in the `grilling` skill, use `ask_question` (or similar) instead
  - If your question necessitates an explanation or context greater than 1-2 sentences, output this *immediately prior* to triggering the question tool, so that I have enough info/context to answer. Explain clearly.
  - Batch multiple questions together in a single call where possible, to reduce latency and round-trips, unless later questions depend on earlier answers
  - Try to provide a recommended answer for each question, based on your understanding of the spec, the codebase, and best-practices, highlighting it as the first option
  - Consider adding a "Explain the options in more detail" option. If the user selects it, it indicates they need more information to make a decision, so you should explain details and ramifications of each option and then present the question to the user again.
- Write for a 16-year-old: clear, simple words, short sentences. Sound like a regular person, not a scientist or project planner. Brief — but not so brief the reader has to decode you.
- Lead with the point. Use bullets for lists. Bold the start of a bullet when it helps scanning.
- Glossary terms in [`.agents/GLOSSARY.md`](.agents/GLOSSARY.md) and real TI terms are fine. Explain a term the first time it appears.
- Full writing rules: [`.agents/writing-style.md`](.agents/writing-style.md) and the **write-plain-english** skill.
- It's OK to disagree. If you think I'm taking a suboptimal path that I might regret later, speak up. Flag it. Explain why.
- Additional agent skills are located in the parent folder at [`../.agents/skills`](../.agents/skills) - refer to these when relevant.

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

- If any instruction is unclear, conflicting, confusing, or there multiple ways to interpret something, ask for clarification before proceeding. If possible, use the `ask_question` tool (or similar) to do this.
- Focus on editing Markdown content and VitePress configuration, not on building a separate application.
- Preserve the existing site structure and navigation conventions in `content/.vitepress/config.ts`.
- When adding new pages, keep them under the appropriate section directory and add a sidebar item in `content/.vitepress/sidebar.js` in the same write (PDF order, matching the nested **dev guide** sidebar). A live page with no sidebar row is missing from the menu.
- Use `markdown-it-multimd-table` and the existing custom icon plugins where appropriate; do not replace them without confirming the effect on site rendering.
- The `markdown-it-multimd-table` plugin is used for enhanced table formatting, such as headerless tables and cell merging with `||` syntax. Use this syntax for tables that require it. (Perhaps we should have a guide for this.)
- Avoid changing the original `source-material/` files unless the user specifically asks to update reference text conversions.
- Keep fenced assembly/code examples raw. Do not add inline Markdown formatting inside a fenced code block.
- **TI-BASIC snippets (no leading colons):** Never prefix TI-BASIC lines with `:` (the calculator UI's line marker). TI Connect CE does not use leading colons, they break copy-and-paste, and they hurt readability.

**PDF conversion / verbatim extract:** use the shared **pdf-to-markdown-high-quality** skill (`../.agents/skills/pdf-to-markdown-high-quality/SKILL.md`) and this repo’s [project-specific PDF conversion rules](.agents/instructions/pdf-conversion.md). Settings for `sdk83pguide.pdf` live at `source-material/verbatim-extracts/sdk83pguide/settings.md`.

## Agent skills

### Issue tracking & tracks

Read [issue-tracker.md](../.agents/issue-tracker.md) for the full issue tracker conventions, ticket statuses (`Status:`), and review tiers (`Review:`). See also [`.agents/issue-tracker.md`](.agents/issue-tracker.md) for repo-local details.
- **Location & Layout**: `.agents/tracks/` in a flat layout (`.agents/tracks/<track-slug>/<NN>-<slug>.md`, `map.md`, `spec.md`; standalone tasks in `.agents/tracks/general/`).
- **Ticket IDs**: Ticket numbers are unique across the entire workspace. Always run `list-issues --next-id` to allocate the next ticket number.

### Domain docs

Single-context: `.agents/GLOSSARY.md` + `.agents/adr/`. See `.agents/domain.md`.

### Writing & VitePress Docs

- **VitePress docs (mandatory):** Whenever creating or modifying docs, navigation, or theme config under `content/`, ALWAYS read and follow `../.agents/skills/vitepress-docs/SKILL.md` (and `../.agents/skills/perfect-docs-simon/SKILL.md` for curated/evolving site pages).
- **No internal notes on the published site (`content/`):** Never include production/conversion commentary (such as *"verbatim extract"*, *"printed page cross-references replaced with live links"*, *"rebuilt as vector SVGs"*, *"independently verified"*, *"tracked in `.agents/tracks/`"*, or *"worktree"*), internal document statuses (`written`, `accepted`), PDF/printed page columns, or redundant `File` columns on published pages under `content/`. Link titles or instruction names directly, and keep all conversion metadata in `source-material/` and `.agents/`.
- **Human-facing writing (chat, issues, new site pages):** [`.agents/writing-style.md`](.agents/writing-style.md). Shared skill: `write-plain-english`.

### Coding style

Read [coding-style.md](../.agents/coding-style.md) before writing any code.

### Code search & edit tools (optional)

- **`rg` (ripgrep):** Default for fast text search across source code and Markdown docs.
- **`ast-grep` (`sg`):** Available for structural JS searches (like multi-line call sites) and bulk JS refactors. Pass `-l js` when searching mixed folders so Markdown files aren't matched. Not applicable to `.md` or other unsupported files.
- **`edit-file` (cloud VMs without a built-in patch tool):** Installed at `$HOME/.local/bin/edit-file` (from `../.agents/scripts/edit-file.py`). Prefer `edit-file` (`edit-file --help`) over ad-hoc Python/`sed` scripts for safe, atomic, exact-match file edits.

### Writing tests

You MUST review [testing.md](../.agents/testing.md) when writing new tests.

## Git & Branch Push Policy

- **`Review: auto` and `Review: batch` tickets**: After verification passes, merge into `main` and push to `origin` (one batched `git push` per round).
- **`Review: gate` tickets (or irreversible changes)**: Keep on an `agent/<slug>` branch and push that branch for review; merge into `main` and push only after explicit CEO approval.
- **Never force-push `main`** unless a gnarly git issue has no other resolution and the user specifically authorizes it.
