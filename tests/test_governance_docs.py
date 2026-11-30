"""Governance, methodology, and documentation invariants.

These tests keep the public accountability documents and the site in sync. They
do not require network access or a fetch run.
"""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from source_registry import SOURCES  # noqa: E402

DOCS = {
    "GOVERNANCE.md": [
        "## 1. What this project is",
        "## 2. Owner and scope of accountability",
        "## 3. Relationship to SIT and the Trinitarian Order",
        "## 4. Decision states",
        "## 5. Automated updates and human review",
        "## 6. Corrections and appeals",
        "## 7. Maintenance and continuity",
    ],
    "METHODOLOGY.md": [
        "## 1. Scope and claims",
        "## 2. Provenance: curated vs. automated",
        "## 3. Sources and cadence",
        "## 4. Severity model",
        "## 5. Filtering and merging",
        "## 6. Known limitations",
        "## 7. Coverage bias",
        "## 8. Validation",
    ],
    "DEPLOYMENT.md": [
        "## 1. Requirements",
        "## 2. Local build",
        "## 3. Fork and publish",
        "## 5. What is published",
        "## 7. Independent deployment test",
    ],
    "SECURITY.md": [
        "## Supported versions",
        "## Reporting a vulnerability",
        "## Response expectations",
    ],
    "CONTRIBUTING.md": [
        "## Local workflow",
        "## Review and merge",
    ],
}


class TestGovernanceDocs(unittest.TestCase):
    def test_docs_exist_with_required_sections(self):
        for name, headings in DOCS.items():
            path = ROOT / name
            self.assertTrue(path.is_file(), f"missing {name}")
            text = path.read_text(encoding="utf-8")
            for heading in headings:
                self.assertIn(heading, text, f"{name} missing section: {heading}")

    def test_about_links_documents_and_names_owner(self):
        about = (ROOT / "about.html").read_text(encoding="utf-8")
        self.assertIn('id="governance-methodology"', about)
        self.assertIn("Joey Stanford", about)
        for name in (
            "GOVERNANCE.md",
            "METHODOLOGY.md",
            "DEPLOYMENT.md",
            "SECURITY.md",
            "CONTRIBUTING.md",
            "docs/corrections.md",
            "docs/decisions.md",
        ):
            self.assertIn(name, about, f"about.html does not link {name}")
        self.assertIn("not</strong> an official publication", about)

    def test_about_lists_every_registry_source(self):
        about = (ROOT / "about.html").read_text(encoding="utf-8")
        missing = [
            s.key
            for s in SOURCES
            if s.label not in about and s.title not in about
        ]
        self.assertEqual(missing, [], f"About page missing registry sources: {missing}")

    def test_decision_and_correction_logs_parse(self):
        for name, header in (
            ("docs/decisions.md", "| Date |"),
            ("docs/corrections.md", "| Date filed |"),
        ):
            path = ROOT / name
            self.assertTrue(path.is_file(), f"missing {name}")
            text = path.read_text(encoding="utf-8")
            self.assertIn(header, text, f"{name} missing table header")

    def test_issue_template_is_valid(self):
        path = ROOT / ".github" / "ISSUE_TEMPLATE" / "correction.yml"
        self.assertTrue(path.is_file())
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, dict)
        body = data.get("body") or []
        ids = {item.get("id") for item in body if isinstance(item, dict)}
        for required in ("page", "claim", "correction", "source", "urgency"):
            self.assertIn(required, ids, f"correction form missing field {required}")

    def test_concordance_report_schema(self):
        path = ROOT / "data" / "validation" / "concordance.json"
        self.assertTrue(path.is_file(), "run scripts/concordance_report.py")
        data = json.loads(path.read_text(encoding="utf-8"))
        self.assertIn("generatedAt", data)
        self.assertIn("method", data)
        metrics = data.get("metrics") or []
        self.assertGreaterEqual(len(metrics), 3)
        for metric in metrics:
            self.assertIn("id", metric)
            self.assertIn("n", metric)
            self.assertIn(metric.get("expectedDirection"), {"positive", "negative"})
            rho = metric.get("spearman")
            if rho is not None:
                self.assertGreaterEqual(rho, -1.0)
                self.assertLessEqual(rho, 1.0)

    def test_browse_fallback_exists(self):
        path = ROOT / "browse" / "index.html"
        self.assertTrue(path.is_file(), "browse/index.html missing — run generate")
        html = path.read_text(encoding="utf-8")
        self.assertIn("does not require JavaScript", html)
        self.assertIn("Data updated", html)
        self.assertGreaterEqual(html.count('href="/persecutio/countries/'), 50)

    def test_pages_show_provenance_and_server_timestamp(self):
        page = (ROOT / "countries" / "nigeria.html").read_text(encoding="utf-8")
        self.assertIn("provenance-note", page)
        self.assertIn("curated from the cited sources", page)
        self.assertIn("Data updated", page)
        self.assertNotIn("Loading data freshness", page)


if __name__ == "__main__":
    unittest.main()
