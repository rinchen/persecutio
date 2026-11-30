# CDCF self-assessment

Self-assessment against the [CDCF Project Vetting Criteria v0.2](https://catholicdigitalcommons.org/governance/project-governance/project-vetting-criteria)
(draft, 2026). This is the maintainer's own reading, not a CDCF determination.

**Date:** 2026-11-30
**Project:** Persecutio — static Christian-persecution documentation site
**Owner:** Joey Stanford ([@rinchen](https://github.com/rinchen))
**AI/ML:** none. Deterministic fetching, parsing, filtering, and templating only.

## Gate 1 — Incubation

| Criterion | Verdict | Evidence | Residual gap |
|---|---|---|---|
| C1 Mission alignment and canonical scope | **Meets** | Documents persecution of Christians in 70 countries; assists SIT and the Trinitarian Third Order; no sacramental simulation or ecclesial claim; [GOVERNANCE.md](../GOVERNANCE.md) §3 | Ecumenical source mix; Catholic-specific data can be under-represented (disclosed) |
| C2 Human accountability architecture | **Meets on ownership; partial on independence** | Named owner and scope: [GOVERNANCE.md](../GOVERNANCE.md) §2; correction path §6; decision log [docs/decisions.md](decisions.md) | Appeals are self-reviewed; disclosed |
| C3 Transparency of scope and operation | **Meets** | [METHODOLOGY.md](../METHODOLOGY.md): provenance split, sources, severity model, filters, limitations; used/unused tables in [about.html](../about.html) | — |
| C4 Independent validation | **Conditional-go** | Internal tests; cross-source concordance in [data/validation/concordance.json](../data/validation/concordance.json); [METHODOLOGY.md](../METHODOLOGY.md) §8 | No third-party audit or peer review yet; SIT factual read pending |
| C5 Vulnerable populations | **Meets** | Coverage-bias and limitation analysis: [METHODOLOGY.md](../METHODOLOGY.md) §6–7; English-only limitation with revisit trigger; no-JS browse fallback | No translated UI; no formal accessibility audit |
| C6 Deployment governance specification | **Meets** | [GOVERNANCE.md](../GOVERNANCE.md): owner, decision states, escalation, review triggers, correction/appeal process | Appeal independence limited (disclosed) |

## Gate 2 — Graduation

| Criterion | Verdict | Evidence | Residual gap |
|---|---|---|---|
| C7 Documentation for independent deployment and data stewardship | **Meets** | [DEPLOYMENT.md](../DEPLOYMENT.md) with a clean-clone dry run; [SECURITY.md](../SECURITY.md); license matrix in [about.html](../about.html) and `data/archives/NOTICE`; no personal data collected | Deployment requires a developer for a fork; documented |
| C8 Governance, maintenance, and subsidiarity | **Partial** | [CONTRIBUTING.md](../CONTRIBUTING.md); [SECURITY.md](../SECURITY.md); daily CI, Dependabot, pinned actions; MIT and static, so any level can fork and configure | **Single maintainer, no successor, no continuity plan.** Disclosed in [GOVERNANCE.md](../GOVERNANCE.md) §7. Staleness timestamp and fork path are the mitigations |

## Honest summary

The project closes the documentation, transparency, and deployment gaps. Two
limitations remain and are disclosed rather than hidden:

1. **No independent appeal reviewer.** The maintainer reviews appeals about the
   maintainer's decisions, with a published 30-day decision and correction log.
2. **No continuity.** Nobody else works on the project. If the maintainer is
   unavailable, the site may go stale or break; the code and content are MIT and
   documented so anyone can fork.

External validation (C4) is a tracked condition, not a claim.
