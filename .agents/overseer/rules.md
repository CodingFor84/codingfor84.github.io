# Overseer Repo-Specific Rules — codingfor84.github.io

*Created: 2026-12-29*

## Repo-Specific VM Tooling (Do Not Add to Global `github-repos` Skill)

These tools are specific to `codingfor84.github.io` and should be installed/verified only when working on this repo (not automatically on every fresh VM for other projects):

| Tool / Asset | Persisted VM Path | Quick Check | Install / Setup |
| --- | --- | --- | --- |
| **`spasm` (`spasm-ng`)** | `$HOME/.local/bin/spasm` | `spasm -H` | Clone `https://github.com/alberthdev/spasm-ng.git` into `$HOME/work/build-spasm-ng`, build with `make NO_APPSIGN=1 -j"$(nproc)"`, and copy `spasm` to `$HOME/.local/bin/spasm` (`chmod +x`). See `CodingFor84/ti84-tools` (`z80-toolchain/README.md`). |
| **`rabbitsign`** | `/usr/bin/rabbitsign` | `rabbitsign --version` | `sudo apt-get update -qq && sudo apt-get install -y -qq rabbitsign` |
| **`ti84emu`** | `$HOME/.local/bin/ti84emu` | `ti84emu --version` | Lives in `CodingFor84/ti84-tools` (`$HOME/work/ti84-tools`): build with `cmake --preset default && cmake --build --preset default && ctest --preset default` (zero external deps). |
| **TI-84+ OS v2.55MP ROM** | `$HOME/.local/share/ti84emu/ti84plus.rom` | `ls -lh "$HOME/.local/share/ti84emu/ti84plus.rom"` | **NEVER commit to Git.** Supplied by CEO (`1,048,576` bytes, OS `2.55MP`, Boot Code `1.25`). Stored locally in `$HOME/.local/share/ti84emu/` (`chmod 600`). |
| **Poppler CLI (`pdfinfo`, `pdftotext`, `pdftohtml`, `pdftoppm`, `pdftocairo`, `pdfimages`)** | `/usr/bin/pdfinfo` (and siblings) | `command -v pdfinfo pdftotext pdftohtml pdftoppm pdftocairo pdfimages` | `sudo apt-get update -qq && sudo apt-get install -y -qq poppler-utils` (used by `../.agents/skills/pdf-to-markdown-high-quality/`). |
| **Python Pillow (`PIL`)** | System Python 3 | `python3 -c "import PIL"` | `pip install pillow` (used by `crop_figure.py --trim`). |

## Repo-Specific Conventions

- **`ti83plus.inc` inclusion**: Moved to `CodingFor84/ti84-tools` (`z80-toolchain/inc/ti83plus.inc`) with the original Texas Instruments copyright notice intact.
- **Verbatim extracts vs. live site (2026-12-29)**: Keep untouched verbatim PDF extracts in `source-material/verbatim-extracts/` as original references; allow `content/` to evolve freely with clean menus, cross-links between pages, and gradual `/perfect-docs-simon` alignment.
- **Mandatory VitePress & docs skills (2026-12-29)**: ALWAYS load and follow `../.agents/skills/vitepress-docs/SKILL.md` (alongside `../.agents/skills/perfect-docs-simon/SKILL.md` for curated pages) whenever creating or modifying docs, navigation, or theme config in `content/`.
- **No internal notes on the published site (2026-12-29)**: Never publish conversion/production notes, verification blurbs, internal document statuses (`written`), PDF/printed page columns, `.agents/` paths, or redundant `File` columns under `content/`. Link titles/statements directly and strip redundant `"Group"` suffixes on category headings.
- **Chat file references**: Never use unretrieved `https://github.com/...` links or bare TLD-like filenames (`README.md`, `AGENTS.md`, `smoke-test.sh`, `ti83plus.inc`) in chat replies; always use repo-relative paths with a slash inside backticks (e.g., `` `./AGENTS.md` ``, `` `tools/z80-toolchain/smoke-test.sh` ``).
