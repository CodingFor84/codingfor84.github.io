# Overseer Goals — codingfor84.github.io

*Updated: 2026-12-29 (pinned to `codingfor84.github.io@8fc1ac0`)*

## Core Purpose & Audience Hierarchy (CEO Clarified 2026-12-29)

1. **Primary / Immediate Goal (Agent-First Coding Reference)**: Build a single, thorough, grep-friendly reference repository enabling **AI agents** to code accurately in **Z80 assembly, C, and TI-BASIC** targeting the **monochrome TI-84+** calculator specifically.
2. **Secondary Goal (Human-Friendly Reference Site)**: Turn all of that collated reference material into a clean, well-structured **VitePress documentation website** (`codingfor84.github.io`) with fast live search for human developers.

## Core Reference Pillars (Monochrome TI-84+ Focus)

To enable safe, accurate Z80 / C / TI-BASIC development, the reference repo must cover:

1. **CPU instructions & registers** (Z80 instruction set, flags, registers, timing)
2. **RAM locations** (system RAM areas, safe RAM, flags, memory map)
3. **System OS routines** (officially documented `83psysroutines` + any undocumented routines encountered)
4. **System hooks** (typically undocumented in official sources; WikiTI primary)
5. **RAM vs Flash assembly programs** (structural differences, execution model, and limitations of each)
6. **Assembly tools** (assemblers, linkers, signing/packaging, build workflows)
7. **C compilation tools targeting Z80** (toolchains, setup, examples, caveats)
8. **TI-BASIC & standard calculator functions** (callable via calculator UI, TI-BASIC programs, or assembly)
9. **Emulators for testing** (running and verifying programs; potentially forking/customizing WabbitEmu to be agent-friendly)
10. **eZ80 compatibility notes** (not primary focus, but note key differences—especially ensuring Z80 programs run accurately / port cleanly with eZ80 differences in mind)

## Strategic Approach

- **Collate scattered web & official sources into one repo**: Faithful conversions of official TI PDFs (`sdk83pguide.pdf`, `83psysroutines.pdf`, `z80_cpu_user_manual.pdf`) plus offline-first archives and selective curated rewrites of high-value community resources (`tibasicdev`, WikiTI, OmniMaga/Cemetech).
- **Preempt agent-coding friction early**: Design file layout, naming, indexes, and quick-reference tables so agents can `rg` / grep accurately without hallucinating addresses, flags, or tool invocations; harden additional friction as agent coding begins.

## Explicit Non-Goals

- Building a separate web application outside VitePress content and theme configuration.
- Treating TI-84+ CE (eZ80) documentation as equal first-class scope alongside monochrome TI-83+/84+.
- Bulk-mirroring community forums or hosting third-party calculator programs on the live site.
- Mutating original reference dumps under `source-material/` unless deliberately requested (new archives go under `source-material/archives/<source>/`).
- Treating the `tibasicdev` GitHub HTML mirror as the primary archival source (full original-site archive is primary; GitHub mirror is secondary/gap-fill only).

## Key Technical & Product Constraints

- **Site Stack**: VitePress (`content/`), `markdown-it-multimd-table` (patched via `patch-package`), `vitepress-plugin-group-icons`, Node 22+.
- **PDF Conversion Pipeline**: Use shared `../.agents/skills/pdf-to-markdown-high-quality/SKILL.md` + `.agents/instructions/pdf-conversion.md` + per-book `settings.md`; convert in the waiting room (`source-material/verbatim-extracts/<book>/`) before publishing to `content/`.
- **Site Architecture & Verbatim Originals (CEO Confirmed 2026-12-29)**: Keep untouched verbatim PDF extracts preserved under `source-material/verbatim-extracts/` as the original reference, while letting `content/` evolve freely with clean navigation, rich cross-links between pages (for both agents and humans), and gradual alignment with `/perfect-docs-simon`.
- **Repo Separation Boundary (CEO Clarified 2026-12-29)**: Keep actual TI-84 coding projects in their own separate repo(s) — NOT inside `codingfor84.github.io` (which is the public agent/human reference guide). Emulator/toolchain tools (`tools/ti84emu/`, `tools/z80-toolchain/`) may also split out into a sibling repo later once decided.
- **Licensing Posture**: Non-commercial site; host official TI PDFs with credit; commit community archives only where license permits (stricter-license files stay local-only and logged in `flagged.md`).
- **Git Push Policy (2026-12-29)**: `Review: auto` and `Review: batch` verified work merges and pushes to `main`; `Review: gate` work stays on `agent/<slug>` branches until explicit CEO `"Approved"`. Never force-push `main`.
- **Issue Tracker**: Local Markdown tracks under `.agents/tracks/` (run `list-issues --format md` as the single source of truth).
