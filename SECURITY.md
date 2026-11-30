# Security policy

## Supported versions

The project publishes from `main` continuously. There are no maintained release
branches; the latest commit on `main` is the supported version. Release tags mark
reviewed documentation and methodology states, not security support windows.

## Reporting a vulnerability

Please **do not** open a public issue for a security problem.

- Preferred: open a private report through GitHub Security Advisories for
  `rinchen/persecutio` (Security → Report a vulnerability).
- If private reporting is unavailable, open a regular issue that describes the
  area affected **without** exploit details, and ask for a private channel.

Include the affected file or URL, reproduction steps, and impact.

## Response expectations

This is a single-maintainer project. Targets, not guarantees:

| Stage | Target |
|---|---|
| Acknowledgement | 5 business days |
| Initial assessment | 10 business days |
| Fix or mitigation for confirmed high-impact issues | 30 days |

Safety issues involving risk to a named person or community are prioritized
above the normal timeline.

## Scope

In scope:

- the static site and its generated HTML/JavaScript;
- build and fetch scripts in `scripts/`;
- GitHub Actions workflows and their credentials handling;
- dependency vulnerabilities in `requirements.txt`.

Out of scope:

- vulnerabilities in upstream sources or third-party sites we link to;
- the content-accuracy of upstream reports (use the correction process in
  [`GOVERNANCE.md`](GOVERNANCE.md));
- denial-of-service against GitHub Pages or the Nostr gateways.

## Practices

- Dependencies are pinned in `requirements.txt`; Dependabot opens weekly update
  PRs for Python packages and GitHub Actions.
- Actions are pinned to commit SHAs.
- Pages are static HTML/CSS/JS with a restrictive Content-Security-Policy;
  there is no application server, database, login, or user data.
- Scrape caches under `data/fetched/` and `*.bak-*` snapshots are excluded from
  the published artifact.
- Secrets are stored only in GitHub Actions secrets; none are committed.

## Disclosure

Confirmed vulnerabilities are fixed on `main` and noted in the commit message.
There is no bug bounty.
