---
description: "Use when generating, regenerating, or editing TI-OS system routine reference pages, the routine generator, its raw exports, or its source material. Covers the authoritative generation pipeline and preservation rules."
applyTo: "{generate_routine_docs_v3.py,source-material/83psysroutines.txt,source-material/tios-system-raw/**,content/tios-system/**}"
---

# TI-OS Routine Generation

The initial TI-OS routine reference pages have since been manually edited for formatting and readability. Future updates may need manual editing or regeneration depending on the nature of the update.

- The authoritative TI-OS routine generator is `generate_routine_docs_v3.py`.
- The source input for this pipeline is `source-material/83psysroutines.txt`.
- Generation is two-stage:
  1. The raw export stage writes exact per-routine text files to `source-material/tios-system-raw/`.
  2. The Markdown stage converts raw files to `content/tios-system/*.md`.
- Raw export must preserve source content exactly, without normalisation or text cleanup.
- Markdown conversion may normalise problematic conversion artefacts for readability.

## Regeneration Rules

- Keep links out of fenced code blocks.
- Do not overwrite existing Markdown files unless the source has changed and their content needs updating. Ask for clarification if unsure.

## Routine Documentation Generation

Run this command from the repository root:

```sh
python generate_routine_docs_v3.py
```