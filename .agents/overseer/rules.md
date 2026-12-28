# Overseer Repo-Specific Rules — codingfor84.github.io

*Created: 2026-12-29*

## Repo-Specific VM Tooling (Do Not Add to Global `github-repos` Skill)

These tools are specific to `codingfor84.github.io` and should be installed/verified only when working on this repo (not automatically on every fresh VM for other projects):

| Tool / Asset | Persisted VM Path | Quick Check | Install / Setup |
| --- | --- | --- | --- |
| **`spasm` (`spasm-ng`)** | `$HOME/.local/bin/spasm` | `spasm -H` | Clone `https://github.com/alberthdev/spasm-ng.git` into `$HOME/work/build-spasm-ng`, build with `make NO_APPSIGN=1 -j"$(nproc)"`, and copy `spasm` to `$HOME/.local/bin/spasm` (`chmod +x`). See `tools/z80-toolchain/README.md`. |
| **`rabbitsign`** | `/usr/bin/rabbitsign` | `rabbitsign --version` | `sudo apt-get update -qq && sudo apt-get install -y -qq rabbitsign` |
| **`ti84emu`** | `$HOME/.local/bin/ti84emu` | `ti84emu --version` | `sudo apt-get install -y -qq libpng-dev` then `env -u BASH_ENV make -C tools/ti84emu && make -C tools/ti84emu install`. See `tools/ti84emu/README.md`. |
| **TI-84+ OS v2.55MP ROM** | `$HOME/.local/share/ti84emu/ti84plus.rom` | `ls -lh "$HOME/.local/share/ti84emu/ti84plus.rom"` | **NEVER commit to Git.** Supplied by CEO (`1,048,576` bytes, OS `2.55MP`, Boot Code `1.25`). Stored locally in `$HOME/.local/share/ti84emu/` (`chmod 600`). |

## Repo-Specific Conventions

- **`ti83plus.inc` inclusion**: CEO approved committing `tools/z80-toolchain/inc/ti83plus.inc` with the original Texas Instruments copyright notice intact.
- **Chat file references**: Never use unretrieved `https://github.com/...` links or bare TLD-like filenames (`README.md`, `AGENTS.md`, `smoke-test.sh`, `ti83plus.inc`) in chat replies; always use repo-relative paths with a slash inside backticks (e.g., `` `./AGENTS.md` ``, `` `tools/z80-toolchain/smoke-test.sh` ``).
