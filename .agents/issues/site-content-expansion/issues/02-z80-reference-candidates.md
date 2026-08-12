# Research Z80 assembly reference candidates

Type: research
Status: resolved
Blocked by:

## Question

Which high-quality sources exist for **Z80 assembly commands/opcodes** suitable for a monochrome TI-83+/84+ docs site, and what are the trade-offs for integrate-vs-link-out?

Investigate and compare (non-exhaustive starting set):

- Zilog official Z80 documentation / CPU user manuals
- WikiTI and other TI-community opcode pages
- z80-heaven, RGBDS/GB-oriented refs (note CPU subset differences)
- Any TI-specific instruction timing/undocumented-op notes relevant to calculators

For each candidate, capture: license/reuse signals, completeness (official set vs undocumented), TI-84+ relevance, structure (tables vs prose), and recommendation lean (host locally / curated subset / link-out).

Write findings to `.agents/issues/site-content-expansion/research/z80-reference-candidates.md` with citations to primary sources. Resolve this ticket with a short recommendation summary pointing at that file.

## Answer

Full comparison: [research/z80-reference-candidates.md](../research/z80-reference-candidates.md).

**Summary lean:** do **not** wholesale-host a complete Z80 encyclopedia. **Link out** to Zilog UM0080 (official prose), ClrHome table (hex grid; MIT `opcode-table.json` if we ever generate tables), WikiTI (flags/undoc depth; no clear content license → no dump), Sean Young undoc PDF (GFDL). **Publish** only a **curated TI-flavoured subset** (mnemonics + T-states + flags + calc caveats: IY, RST/`B_CALL`, 6/15 MHz, wait states). **Archive offline** useful PDFs/JSON/wiki snapshots. **Reject RGBDS/gbz80** as TI Z80 truth (SM83 subset). Decision of exact host shape → grilling ticket 12.
