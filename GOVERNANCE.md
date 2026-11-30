# Governance

This document defines who is accountable for Persecutio, how content decisions
are made, how corrections and appeals are handled, and what happens if the
maintainer is unavailable. It is the authoritative governance specification for
the project. It is intentionally short enough for one maintainer to follow.

- **Status:** active
- **Owner:** Joey Stanford ([@rinchen](https://github.com/rinchen))
- **Last reviewed:** 2026-11-30

## 1. What this project is

Persecutio is a static website that documents reported persecution of Christians
by country. It aggregates publicly available reports and feeds, quotes short
attributed excerpts, and generates country pages and map data. It does not
collect personal data, does not profile individuals, and does not make decisions
about people.

## 2. Owner and scope of accountability

The maintainer is the single accountable person for the project. That
accountability covers:

- which sources are selected, trusted, and published;
- accurate attribution, links, and excerpt fidelity;
- the correctness of the build and publication pipeline;
- acknowledging and resolving corrections within the commitments below.

The maintainer is **not** accountable for:

- the accuracy or completeness of upstream reports;
- facts the cited sources do not report;
- exhaustively covering every country or every incident;
- any use third parties make of the published material.

Upstream claims remain the responsibility of the cited source. Persecutio is
accountable for representing those claims faithfully and for correcting its own
errors promptly.

## 3. Relationship to SIT and the Trinitarian Order

Persecutio is an **independent personal project** built to assist
[SIT: Solidarietà Internazionale Trinitaria](https://www.trinitari.org/sit/),
the Trinitarian Order's international solidarity ministry, and the Trinitarian
Third Order. It is **not** an official publication of SIT, the Trinitarian
Order, or any diocese or parish. Those bodies have not commissioned, reviewed,
or endorsed its content. Nothing on the site speaks with ecclesial authority.

## 4. Decision states

Every substantive change is a gate decision recorded in
[`docs/decisions.md`](docs/decisions.md) using one of four states:

| State | Meaning | Requirement |
|---|---|---|
| `go` | Accepted and published | Evidence links recorded; no open objection |
| `conditional-go` | Accepted with a tracked condition | Condition and review date recorded |
| `no-go` | Rejected | Reason recorded so it is not re-litigated blindly |
| `defer` | Not now | Trigger that would reopen it recorded |

The states apply to:

- adding or removing a source;
- adding or removing a country;
- changing a severity band or the severity model;
- adding material to `data/archives/`;
- adding a partner, donation, or action link.

Routine automated refreshes (news items, indicators, excerpts) are not gate
decisions. They are covered by section 5.

## 5. Automated updates and human review

The daily workflow fetches sources, regenerates pages, runs tests, and commits
the result. Severity bands (`persecution_level`) are **curated by hand** in
`scripts/collect_data.py`; the automated pipeline cannot change them. Primary
source failure aborts generation and deploy (`scripts/check_primary_status.py`).

The maintainer reviews the daily commit. The following changes require explicit
manual review before publication and must not be shipped by an unattended run:

- adding or removing a country;
- adding, removing, or re-tiering a source;
- any change to a severity band or the severity model;
- adding redistributable material to `data/archives/`;
- any removal, legal, or safety request;
- any correction to a published claim.

## 6. Corrections and appeals

Anyone may contest published content.

1. **File** a correction using the
   [correction form](https://github.com/rinchen/persecutio/issues/new?template=correction.yml)
   or a regular GitHub issue. Include the page, the claim, and a source.
2. **Acknowledge** within 5 business days.
3. **Decide** within 30 calendar days: correct, annotate, or decline with
   reasons.
4. **Record** the outcome in [`docs/corrections.md`](docs/corrections.md).

**Disclosed limitation:** there is no independent appeal reviewer. The
maintainer reviews appeals about the maintainer's own decisions. The safeguards
are the published 30-day decision, the public correction log, and the audit trail
in git. This is weaker than independent review and is disclosed rather than
hidden.

Safety-related requests (risk to a named person or community) are prioritized
and may be acted on before the normal timeline.

## 7. Maintenance and continuity

- **Maintenance model:** one maintainer, public issue tracker, no CLA.
- **Unattended operation:** the scheduled GitHub Actions workflow continues to
  fetch, generate, test, and deploy while the repository, Actions, and required
  credentials remain valid. It does not require the maintainer to be online.
- **Failure mode:** if the maintainer is unavailable, upstream changes or
  credential expiry can break the pipeline. Pages may then go stale or stop
  updating. There is **no designated successor and no continuity plan**; nobody
  else currently works on the project.
- **Staleness signal:** country pages and the browse list show the data
  generation timestamp. No timestamp update means the pipeline has not
  completed.
- **Continuation path:** the code and curated content are MIT-licensed and the
  deployment is documented in [`DEPLOYMENT.md`](DEPLOYMENT.md). Anyone may fork
  and continue the project. A fork is a legitimate continuation, not a
  replacement requiring permission.

This is a real, disclosed limitation. It is recorded as a partial gap in
[`docs/cdcf-self-assessment.md`](docs/cdcf-self-assessment.md) rather than
papered over with a nominal backup.

## 8. Records and review

- Decisions: [`docs/decisions.md`](docs/decisions.md)
- Corrections: [`docs/corrections.md`](docs/corrections.md)
- Method and limitations: [`METHODOLOGY.md`](METHODOLOGY.md)
- Deployment: [`DEPLOYMENT.md`](DEPLOYMENT.md)
- Security: [`SECURITY.md`](SECURITY.md)
- Contribution process: [`CONTRIBUTING.md`](CONTRIBUTING.md)

This document is reviewed at least annually, and whenever the maintainer,
hosting, or source model changes.
