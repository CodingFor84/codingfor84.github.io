# Overseer Goals — codingfor84.github.io

*Initialized: 2026-12-29 (pinned to `codingfor84.github.io@5c55666`)*

## Core Purpose

Build and maintain a detailed, in-depth VitePress documentation website (`codingfor84.github.io`) for **Texas Instruments TI-84+ (monochrome Z80)** calculator programming — covering TI-BASIC, Z80 assembly, TI-OS system routines, RAM/Flash memory layouts, hooks, and system behavior — designed to work equally well for **both human developers and AI agents**.

## Strategic Goals

1. **Faithful Official Source Conversions**: Maintain complete, high-fidelity Markdown conversions of authoritative Texas Instruments primary documents (`sdk83pguide.pdf` → `content/ti-84-asm/dev-guide/`, `83psysroutines.pdf` → `content/tios-system/`, and future official references) that meet the coverage + fidelity gate.
2. **Offline-First Archiving & Selective Community Publishing**: Preserve endangered community resources (such as `tibasicdev`, WikiTI hooks, and selected OmniMaga/Cemetech material) in `source-material/archives/<source>/`, publishing curated rewrites or integrations only when justified and compliant with licensing/attribution rules.
3. **Clear, Sequenced Content Roadmap**: Complete the `site-content-expansion` roadmap (`.agents/tracks/site-content-expansion/roadmap.md`) so content streams, site information architecture, and priorities are locked before large conversion/publishing waves.
4. **Dual Human + Agent Usability**: Keep pages scannable, written in clear everyday language (per `.agents/writing-style.md`, `.agents/GLOSSARY.md`, and `write-plain-english`), accurately structured in VitePress navigation (`content/.vitepress/sidebar.js`), and cleanly organized in git so both readers and local coding agents can navigate them effortlessly.

## Explicit Non-Goals

- Building a separate web application outside VitePress content and theme configuration.
- Treating TI-84+ CE (eZ80) documentation as equal first-class scope alongside monochrome TI-83+/84+ (CE differences may be included only when clearly labeled).
- Bulk-mirroring community forums or hosting third-party calculator programs on the live site.
- Mutating original reference dumps under `source-material/` unless deliberately requested (new archives go under `source-material/archives/<source>/`).
- Treating the `tibasicdev` GitHub HTML mirror as the primary archival source (full original-site archive is primary; GitHub mirror is secondary/gap-fill only).

## Key Technical & Product Constraints

- **Site Stack**: VitePress (`content/`), `markdown-it-multimd-table` (patched via `patch-package`), `vitepress-plugin-group-icons`, Node 22+.
- **PDF Conversion Pipeline**: Use shared `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md` + `.agents/instructions/pdf-conversion.md` + per-book `settings.md`; convert in the waiting room (`source-material/verbatim-extracts/<book>/`) before moving to `content/`.
- **Licensing Posture**: Non-commercial site; host official TI PDFs with credit; commit community archives only where license permits (stricter-license files stay local-only and logged in `flagged.md`).
- **Git Push Policy (2026-12-29)**: `Review: auto` and `Review: batch` verified work merges and pushes to `main`; `Review: gate` work stays on `agent/<slug>` branches until explicit CEO `"Approved"`. Never force-push `main`.
- **Issue Tracker**: Local Markdown tracks under `.agents/tracks/` (run `list-issues --format md` as the single source of truth).

## What Success Looks Like

- Every official TI reference section on the site passes the coverage + fidelity gate with zero stub placeholders or missing diagrams.
- Key community knowledge is safely archived offline and selectively published with clean attribution and coherent site navigation.
- `npm run build` passes cleanly with zero broken internal links or unindexed live pages.
