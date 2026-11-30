# Decision log

Substantive content and source decisions, recorded in the states defined in
[`GOVERNANCE.md`](../GOVERNANCE.md) §4: `go`, `conditional-go`, `no-go`, `defer`.

Keep entries short. One row per decision is enough unless the reasoning needs a
paragraph.

| Date | Decision | State | Rationale | Evidence |
|---|---|---|---|---|
| 2026-11-30 | Adopt written governance and methodology documents | `go` | Make ownership, review triggers, corrections, and limitations public and auditable; address CDCF Gate 1 criteria C2, C3, C6. | [`GOVERNANCE.md`](../GOVERNANCE.md), [`METHODOLOGY.md`](../METHODOLOGY.md) |
| 2026-11-30 | Disclose single-maintainer continuity limit instead of naming a backup | `go` | No second maintainer exists; a nominal successor would misrepresent capacity. Staleness signal and fork path documented. | [`GOVERNANCE.md`](../GOVERNANCE.md) §7 |
| 2026-11-30 | Publish cross-source concordance as descriptive evidence, not a CI threshold | `go` | Provides independent-source agreement data without making the nightly build brittle to legitimate variation. | `scripts/concordance_report.py`, `data/validation/concordance.json` |
| 2026-11-30 | Defer external audit / peer review | `defer` | No reviewer engaged yet; request to SIT recorded as pending. Reopens when a named reviewer accepts. | [`METHODOLOGY.md`](../METHODOLOGY.md) §8 |
| 2026-11-30 | Keep UI English-only | `conditional-go` | One maintainer cannot maintain translations. Condition: revisit when a volunteer translator or partner provides sustained capacity. | [`METHODOLOGY.md`](../METHODOLOGY.md) §6 |
