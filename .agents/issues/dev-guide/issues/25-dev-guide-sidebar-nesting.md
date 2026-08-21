# Nest the dev-guide sidebar to the PDF TOC

Type: task
Status: resolved
Blocked by:

## Question

The **dev guide** sidebar (`/ti-84-asm/dev-guide/` in `content/.vitepress/config.ts`) is a flat list under **2. TI-83 Plus Specific Information**. That chapter name is useless. Nest the menu closer to the `sdk83pguide.pdf` TOC, and delete the Chapter 2 folder.

This updates ticket [23](./23-verbatim-extract-publish-path.md)’s “one sidebar link per file, grouped by chapter” rule. Still one sidebar row per markdown file. Grouping follows PDF layers, not the old chapter heading.

The tree below is the starting proposal. A human may tweak it in this file before an agent implements.

## Do this

1. **Move Chapter 2 files up one level.** Delete `content/ti-84-asm/dev-guide/ti-83-plus-specific-information/`. Move every child file and the `images/` folder to `content/ti-84-asm/dev-guide/`. Do not rename files unless there is a strong clash (there should not be one). Leave `introduction/`, `application-development-process/`, `development-tools/`, and `glossary.md` where they are. Relative `images/…` links should keep working.

2. **No redirects.** Old URLs under `/ti-84-asm/dev-guide/ti-83-plus-specific-information/` can die. Update `link:` paths in `config.ts`. Grep for the old folder name and fix any leftover references.

3. **Rebuild the sidebar** to the tree below. Drop the “TI-83 Plus Specific Information” heading. Drop the “3.” / “4.” numbers on the other chapter groups.

4. **Collapse:** top-level groups start **open** (`collapsed: false`). Every nested group starts **closed** (`collapsed: true`).

5. **Every group has a `link`.** If the heading has its own markdown file, link there (Hardware Layer, Application Development Process, Development Tools). If the heading only lives at the top of the first child page, link the group to that first child. Keep the first child in the list even when the URLs match — both headings are on that page (Drivers Layer and Keyboard both go to `keyboard`; Tools and Utilities Layer and Error Handlers both go to `error-handlers`). Do not invent a second row that is only the parent heading.

6. **Update** `source-material/verbatim-extracts/sdk83pguide/settings.md` chapter-folder table: Chapter 2 pages now live at `content/ti-84-asm/dev-guide/`, not in `ti-83-plus-specific-information/`. Chapters 3 and 4 keep their folders.

7. **Agents.md** already notes that this section comes from `sdk83pguide.pdf`. If that file still says new pages should match a “chapter group”, change it so new pages match this nested sidebar instead.

## Sidebar tree

Labels are current sidebar text unless noted. New URLs omit `ti-83-plus-specific-information/`.

- **Introduction** → `/ti-84-asm/dev-guide/introduction/`
- **Architecture** → `/ti-84-asm/dev-guide/architecture`
- **Hardware Layer** (link to `hardware-layer`, starts **open**)
  - Z80 RAM Structure
  - Flash ROM Structure
  - **System Development Environment** (link, starts **closed**)
    - **System RAM Areas** (link to `system-flags`; this is the page H1 — sidebar used to say “System Flags”) (starts **closed**)
      - OP1 through OP6 RAM Registers
      - Safe RAM Locations for Application Use
    - System Variables Area
    - **User RAM** (link, starts **closed**)
      - Variable Naming Conventions
      - Accessing User Variables Stored In RAM — (Unarchived)
      - Creating Variables
      - Storing to Variables
      - Recalling Variables
      - Deleting Variables
      - Archiving and Unarchiving
      - Manipulation Routines
      - Resizing AppVar, Program, and Equation Variables
    - Symbol Table Structure
    - **Floating Point Stack (FPS)** (link, starts **closed**)
      - FPS System Routines
- **Drivers Layer** (link to `keyboard` — that page’s H1 is Drivers Layer, starts **open**)
  - **Keyboard** (same URL as parent, starts **closed**)
    - Use the system key read routine, GetKey
  - **Display** (starts **closed**)
    - Formatting Numeric Values for Display
    - Reading the Display Driver After Setting X or Y Coordinates
  - **Graphing and Drawing — What’s the difference?** (starts **closed**)
    - Graphing Routine Specifics
  - Run (Busy) Indicator
  - APD (Automatic Power Down)
  - Link Port
- **Tools and Utilities Layer** (link to `error-handlers` — that page’s H1 is Tools and Utilities Layer, starts **open**)
  - Error Handlers (same URL as parent)
  - Nested Error Handlers (sibling of Error Handlers in the PDF TOC, not a child)
  - Floating-Point Math
  - Miscellaneous Math Functions
  - Complex Math
  - Other Math Functions
  - Function Evaluation
  - Temporary Variables
  - Working with TI Language Localization Applications
  - Entering and Exiting an Application Properly
- **Application Development Process** (link to `application-development-process/programming-layer`, starts **open**)
  - Creating an Application for Debugging — One-Page and Multi-Page Apps
  - Creating a Multiple Page Application
  - Loading the Application into the Simulator
  - Debugging the Application
  - Signing the Application
- **Development Tools** (link to `development-tools/development-tools`, starts **open**)
  - Getting Started
  - Breakpoints
  - CPU View Window
  - Disassembly View Window
  - RAM View Window
  - Memory Map Window
  - Symbol Table
  - IO Buffer Window
  - Loading Applications and RAM Files
  - Key Press Recording and Playback
- **Glossary** → `/ti-84-asm/dev-guide/glossary`

Do not split combined files (for example Disassembly + Flash stay one row). Nest a page under another only when that parent exists as a group in this tree.

## Out of scope

- Rewriting page bodies or splitting/merging markdown
- Matching every PDF TOC indent (no “Utility Routines” group — that heading has no page)
- Character-font appendices (ticket [24](./24-sdk83pguide-character-fonts.md))

## Answer

Implemented 2026-08-21.

- Chapter 2 pages and `images/` now live at `content/ti-84-asm/dev-guide/`. The `ti-83-plus-specific-information/` folder is gone.
- Sidebar in `content/.vitepress/config.ts` matches the tree above (including Drivers Layer → `keyboard` and Tools and Utilities Layer → `error-handlers`).
- `settings.md` chapter-folder table and Agents.md sidebar rule updated. No redirects.

## Comments

- Grilled 2026-08-21. Tree approved. Groups with no file of their own (Drivers Layer, Tools and Utilities Layer) link to the first child page, where that heading already lives. Duplicate parent/child URLs are intentional.
