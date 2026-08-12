# Shape the PDF→Markdown skill

Type: grilling
Status: open
Blocked by:

## Question

What concrete shape should the robust PDF→Markdown “skill” take for this repo — so agents stop losing formatting and requiring heavy cleanup?

Decide at least:

1. **Artifact form**: agent skill (`SKILL.md` procedure), expanded `.github/instructions`, thin skill wrapping stronger extract tooling, or all three.
2. **Scope**: sdk83pguide-specific vs multi-PDF (sysroutines + future PDFs) with shared pipeline + per-doc profiles.
3. **Verification**: golden page fixtures / eval cases, mandatory checklists, scripts only, or human visual gate.
4. **Relationship to existing assets**: how to absorb `.github/instructions/pdf-sdk83pguide-conversion.instructions.md` and `scripts/pdf-*.sh` without forking two truths.
5. **Success bar**: what “robust enough to run the official conversion stream” means before we schedule large conversion batches.

Invoke `/grilling` and `/domain-modeling`. This is the **first executable mile** after wayfinding; its answer feeds the roadmap’s Phase 0/1.
