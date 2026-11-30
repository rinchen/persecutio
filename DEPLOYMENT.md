# Deployment guide

This guide is written for someone who is **not** the project author. It covers a
local build and a fork-to-live deployment on GitHub Pages. The Nostr mirror is
optional; the site works without it.

- **Owner:** Joey Stanford ([@rinchen](https://github.com/rinchen))
- **Last verified:** 2026-11-30

## 1. Requirements

- Python 3.12+
- Git
- A GitHub account (for publishing)
- No database, application server, or cloud account

Dependencies are pinned in `requirements.txt`: `pyyaml`, `openpyxl`, `pypdf`,
`defusedxml`, `pytest`.

## 2. Local build

```bash
git clone https://github.com/rinchen/persecutio.git
cd persecutio
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

# Optional: refresh external feeds (writes data/fetched/, gitignored)
.venv/bin/python scripts/fetch_opendoors.py
.venv/bin/python scripts/fetch_freedom_house.py
# ...or run every fetch script listed in .github/workflows/update.yml

# Build and verify
.venv/bin/python scripts/collect_data.py
.venv/bin/python scripts/generate_website_data.py
.venv/bin/python -m pytest tests
```

Generated outputs:

- `data/countries.yml`, `data/sources.yml`
- `countries/*.html`, `browse/index.html`
- `assets/data/geojson.json`, `assets/data/search.json`, `assets/data/meta.json`

Serve locally over HTTP (opening `index.html` with `file://` will not load JSON):

```bash
python3 -m http.server 8000
# open http://localhost:8000/persecutio/
```

The generated pages link to `/persecutio/…` because the live site is a GitHub
project site. To preview from the repository parent, name the directory
`persecutio`, or symlink it:

```bash
mkdir -p /tmp/site && ln -sfn "$PWD" /tmp/site/persecutio
python3 -m http.server 8000 --directory /tmp/site
```

## 3. Fork and publish

1. Fork the repository (or push a copy to a new repository you control).
2. If your repository is not named `persecutio`, update the base path:
   - `scripts/generate_website_data.py`: `/persecutio/` prefixes in `PAGE` and
     the links it emits;
   - the same prefix in `index.html`, `about.html`, `faq.html`, `act.html`,
     `assets/js/*.js` if present.
   - Alternatively keep the repository name `persecutio` and publish at
     `https://<user>.github.io/persecutio/` with no changes.
3. **Settings → Actions → General → Workflow permissions:** allow read and write.
4. **Settings → Pages → Build and deployment:** Source = *Deploy from a branch*,
   Branch = `gh-pages`, folder = `/` (root). Do not select “GitHub Actions”.
5. Run **Actions → Update Persecutio → Run workflow** once, or push a change that
   touches a site path. The workflow fetches sources, builds, tests, commits data
   updates, and deploys to `gh-pages`.
6. If `gh-pages` does not exist yet, the deploy step creates it. Set the Pages
   source only after the first successful deploy.

The daily schedule runs at 06:00 UTC. Only **primary** fetch failures abort
before deploy. Secondary failures are warnings.

## 4. Secrets and optional services

| Secret | Required | Purpose |
|---|---|---|
| `GITHUB_TOKEN` | automatic | Commit data updates and deploy Pages |
| `NBUNK_SECRET` | no | Sign and publish the Nostr/nsite mirror |

To run **without Nostr**, disable or delete
`.github/workflows/nostr-deploy.yml`. No other workflow depends on it.

To run with Nostr, follow the comments in that workflow and `README.md`; the
bunker secret is a `nbunksec1…` credential from `nsyte ci`. Keep the bunker app
awake and connected to the relays embedded in the credential.

## 5. What is published

The Pages artifact is staged from public site files only:

```
index.html about.html faq.html act.html LICENSE countries/ browse/ assets/
```

Never published: `data/fetched/` scrape caches, `*.bak-*` snapshots, `scripts/`,
`tests/`, `data/archives/` binaries. The staging steps in
`.github/workflows/update.yml`, `pages.yml`, and `preview.yml` enforce this list;
keep them in sync if you add a public directory.

## 6. Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Map empty, JSON 404 | Opened via `file://` or wrong base path | Serve over HTTP; check the `/persecutio/` prefix |
| “Primary data source fetches failed” | A required feed failed or returned cached/partial | Re-run later; inspect the fetch log. Do not bypass the gate |
| Country page count mismatch | A page failed to generate or geojson is stale | Re-run `generate_website_data.py`; check the failing slug |
| Missing sections on a page | Empty curated content or missing source IDs | Fix the country entry in `collect_data.py` |
| Pages deploy skipped | Source set to “GitHub Actions” instead of `gh-pages` | Change Settings → Pages to the `gh-pages` branch |
| Preview broken on a fork PR | Previews are same-repo only | Serve locally |

## 7. Independent deployment test

A clean-copy dry run was performed against this guide on **2026-11-30**:

- Copy without `.git`, `.venv`, or `data/fetched/` → fresh venv → install →
  `collect_data.py` → `generate_website_data.py` → `pytest`: **passed** (163
  tests). Fetching feeds is optional for a build: collect falls back to the
  committed archive extracts and prior source statuses.
- No steps required knowledge outside this document.
- The `/persecutio/` base path and the optional Nostr workflow were the only
  points needing care; both are documented above.

Repeat this test whenever the pipeline, workflows, or hosting changes, and update
the date. The test is part of the graduation criteria in
[`docs/cdcf-self-assessment.md`](docs/cdcf-self-assessment.md).
