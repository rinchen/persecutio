# Methodology

This document describes what Persecutio publishes, where each kind of content
comes from, how severity is assigned, and what the project does not claim. It is
written so that a reviewer can assess the site without reading the code.

- **Owner:** Joey Stanford ([@rinchen](https://github.com/rinchen))
- **Last reviewed:** 2026-11-30

## 1. Scope and claims

Persecutio documents **reported** persecution of Christians at country level. It
publishes:

- a curated historical background and modern-day summary per country;
- severity bands shown on the map;
- scores and indicators from public indexes where available;
- short attributed excerpts from public reports;
- samples of recent reported incidents with links.

It does **not** claim to be a live incident database, an exhaustive record, an
individual risk assessment, or an ecclesial authority. Country-level severity is
a communication aid, not a measurement of any person's risk.

## 2. Provenance: curated vs. automated

Every part of a country page has a known provenance:

| Content | Provenance | Where it lives |
|---|---|---|
| Historical background, modern-day summary | **Curated by the maintainer** from cited sources | `scripts/collect_data.py` (`COUNTRIES_DATA`) |
| Severity band and map status | **Curated by the maintainer** | `persecution_level`, `status` in `COUNTRIES_DATA` |
| Scores, indexes, demographics | **Automatically fetched and parsed** | `scripts/fetch_*.py` → `data/fetched/` → `data/countries.yml` |
| Report excerpts | **Automatically extracted** from archived public reports, length-capped | `data/archives/` → `scripts/collect_enrich.py` |
| Incident samples | **Automatically filtered** from public feeds | `scripts/rss_news_fetcher.py`, `scripts/christian_persecution.py` |
| Page HTML and map JSON | **Deterministically generated** | `scripts/generate_website_data.py` |

**No generative AI or machine learning is used anywhere in the pipeline.** There
are no language models, embeddings, classifiers, or inference services. Fetching,
parsing, filtering, templating, and ranking are deterministic code. This removes
the AI-specific evaluation criteria (training data, model audits, subgroup model
performance) from scope.

## 3. Sources and cadence

The source registry (`scripts/source_registry.py`) is the single source of truth
for fetch scripts, labels, quality tiers, and footer status.

- **Primary** (a failure aborts generate/deploy): Open Doors, Freedom House, Our
  World in Data, USCIRF, U.S. State Department IRF.
- **Secondary** (enrichment only; never aborts deploy): Catholic and specialist
  wires and NGOs including ACN, Fides, CNA, ACI Prensa, Morning Star News, CSW,
  ICC, Forum 18, MEC, Bitter Winter, Release International, VOM, ChinaAid, HRW,
  Amnesty, Barnabas, CSI, ADF, WEA, Jubilee Campaign, and others.
- **Archived** (snapshotted once, redistributable terms only): State Department
  IRF chapters, USCIRF reports, Open Doors World Watch Research dossiers, V-Dem
  FoRB indicators. Terms are recorded in `data/archives/NOTICE`.

The full used and unused source lists, with quality tiers and reasons, are on
[`about.html`](about.html). Sources are added and removed only through the
decision process in [`GOVERNANCE.md`](GOVERNANCE.md).

## 4. Severity model

Severity is a **curated** five-value band (`Extreme`, `Very High`, `High`,
`Moderate`, `Moderate/High`) plus a map status key (`severe`, `persecution`,
`warning`, `restricted`, `open`). The band is set by the maintainer from
converging sources, primarily the Open Doors World Watch List, USCIRF findings,
and State Department IRF reporting, with Freedom House and V-Dem as context.

The automated pipeline does not derive or change bands. Fetched scores (for
example the Open Doors score) are displayed alongside the band but do not
determine it. Re-banding a country is a reviewed change under
[`GOVERNANCE.md`](GOVERNANCE.md) §5.

## 5. Filtering and merging

- Country names are resolved through `scripts/country_registry.py`, which holds
  display names, aliases, ISO3 codes, and map coordinates. Fetchers derive their
  target lists from the registry rather than hand-maintained subsets.
- News items are kept only when they pass the Christian-persecution filter in
  `scripts/christian_persecution.py`. High-trust feeds still must match harm and
  Christian/religious markers. Trafficking content is kept only when Christians
  or religious persons are the victims.
- Excerpts are length-capped and shown with attribution and a link. Full
  articles and all-rights-reserved material are never rehosted.
- Duplicate source IDs within a section are rejected; pages with no modern
  source are a hard error.

## 6. Known limitations

- **Underreporting in closed countries.** North Korea, Eritrea, Afghanistan, and
  similar contexts produce little independent reporting. Low counts do not mean
  low persecution.
- **English-language skew.** Most wired sources publish in English; the site is
  English-only. Spanish and French sources (ACI Prensa, Info Chrétienne) partly
  offset this, but coverage is uneven.
- **Aggregated "Christian" data.** Open Doors and similar indexes aggregate
  Christians across traditions. Catholic-specific experience can be
  under-represented even though ACN, Fides, CNA, and ACI Prensa are wired as
  A/B-tier sources.
- **Definitional differences.** Sources define persecution, harassment, and
  incidents differently; counts are not directly comparable across sources.
- **Date lag.** Annual reports lag events by months; incident samples are a
  sample, not a census.
- **English-only interface.** There is no translated UI. This is a deliberate
  single-maintainer constraint, not a claim that English is sufficient for the
  communities described. **Revisit trigger:** a volunteer translator or partner
  organization able to maintain a translation, reviewed annually.
- **Single maintainer.** See [`GOVERNANCE.md`](GOVERNANCE.md) §7 for continuity
  limits.

## 7. Coverage bias

The source mix over-represents countries with active English-language
persecution reporting and under-represents contexts where Christians are a small
minority and reporting is dangerous. Catholic-majority and Orthodox-majority
contexts are better covered than some indigenous and migrant communities.
Mitigations:

- multiple independent sources per country, with convergence rather than a
  single index;
- archived V-Dem FoRB indicators for a second, non-NGO measurement;
- archived State Department and USCIRF country chapters for baseline context;
- explicit unused-source documentation, so gaps are visible rather than silent.

The project does not claim representativeness. It claims attributable,
source-linked reporting.

## 8. Validation

- **Internal:** the test suite (`tests/`) checks citation resolvability, source
  registry consistency, page structure, filters, parsers, and the primary-source
  gate; CI runs it on every push and pull request.
- **Cross-source concordance:** `scripts/concordance_report.py` measures
  agreement between independent severity sources and writes
  `data/validation/concordance.json`. The result is descriptive, not a pass/fail
  threshold. Run of 2026-11-30:

  | Comparison | n | Spearman ρ | Expected | Reading |
  |---|---|---|---|---|
  | Curated band vs Open Doors score | 49 | +0.55 | positive | Bands track the primary index |
  | Open Doors vs Freedom House PR+CL | 48 | +0.47 | positive | Independent indexes agree moderately |
  | Open Doors vs V-Dem FoRB | 47 | −0.43 | negative | Higher freedom ↔ higher OD score, as expected |
  | Open Doors vs USCIRF CPC | 49 | +0.52 | positive | Designations align with severity |
  | Open Doors vs OHCHR recommendations | 49 | −0.31 | positive | Inconclusive: OHCHR counts track review cycles, not harm |

  The OHCHR comparison is reported rather than dropped because the inverse
  result is informative about that indicator, not about persecution levels.
- **External:** no third-party audit, peer review, or red-team assessment has
  been completed. Requests to partner or specialist reviewers are recorded here
  when made:

| Recipient | Scope | Date sent | Status |
|---|---|---|---|
| SIT (Trinitarian Order) | Factual read of country summaries | pending | not yet requested |

A reviewer who accepts is named here with the scope and date. A refusal is
recorded as well. Until then, external validation remains an open condition.

## 9. Change log

| Date | Change |
|---|---|
| 2026-11-30 | Initial methodology documented; provenance split, limitations, coverage bias, validation status recorded. |
