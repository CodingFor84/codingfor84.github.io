# Decide what the PDF-to-Markdown skill should look like

Type: grilling
Status: open
Blocked by:

## Question

Agents keep losing formatting when they convert PDFs. Then we spend a lot of time cleaning up.

What should this skill be, so later sessions can convert pages without that mess?

Decide:

1. **What we build**
   - A skill (`SKILL.md` with steps)
   - More detail in `.agents/instructions`
   - A thin skill that just calls better extract tools
   - Or some mix of these

2. **How wide it is**
   - Only for `sdk83pguide`
   - Or one shared process that can also handle other PDFs later (`83psysroutines`, and more), with a small settings file per PDF

3. **How we check the result**
   - Saved example pages we compare against
   - A checklist every conversion must pass
   - Scripts only
   - Or a human looks at the page

4. **What happens to the files we already have**
   - `.github/instructions/pdf-sdk83pguide-conversion.instructions.md`
   - `scripts/pdf-*.sh`
   - We should not keep two copies of the same rules

5. **When is it good enough?**
   - What has to work before we convert large batches of pages?

Use `/grilling` and `/domain-modeling`. This is the first real task after planning. The answer feeds Phase 0/1 of the roadmap.

## Comments

- Rewrote this ticket into plain English so it can be the sample for the writing-plain-english skill. The decisions above are the same as before.
