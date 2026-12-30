# Writing in this repo

Follow the shared skill **write-plain-english** (`../../.agents/skills/write-plain-english/SKILL.md`).

This file is only what is special here.

## What it applies to

- Chat replies
- Planning docs: issues, research notes, ADRs, maps
- New site pages under `content/`

## What it does not apply to

- **First-pass PDF conversion.** Keep the original TI wording. Do not “improve” official source text on the first pass.
- Agent-only files that have their own rules (a skill, a script header), unless the user asks

## Glossary

When you name a concept this project already named, use the word in [`.agents/GLOSSARY.md`](GLOSSARY.md).

Examples: **official source**, **faithful conversion**, **offline archive**, **publish**, **curated rewrite**.

Those words are allowed. Still explain one on first use if the page would be confusing without it.

## Site pages

- Same voice as the skill
- Australian English (`en-AU`)
- Converted official pages stay in the source’s English until a later rewrite is asked for
- **No internal notes or workflow metadata:** Never publish conversion notes (e.g., how links or SVGs were built), verification blurbs, internal statuses (`written`), PDF/printed page columns, `.agents/` paths, or redundant `File` columns on live pages under `content/`. Keep production metadata strictly in `source-material/` and `.agents/`.
- **TI-BASIC snippets (no leading colons):** Never prefix lines in TI-BASIC code snippets with `:`. Although the calculator's on-device editor displays a leading colon per line, TI Connect CE does not use them, they break copy-and-paste, and they make code harder to read.
