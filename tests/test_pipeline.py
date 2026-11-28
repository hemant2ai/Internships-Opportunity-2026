"""Unit tests and dataset integrity checks for Internships-Opportunity-2026."""

from __future__ import annotations

import csv
import json
import tempfile
import unittest
from datetime import date
from pathlib import Path

from filter import filter_data, sort_rows
from stats import compute_stats
from sync_live import infer_country, infer_mode, sync_live_opportunities
from updater import FIELDNAMES, compute_status, normalize_row, run_update

REPO_ROOT = Path(__file__).resolve().parents[1]


class TestDatasetIntegrity(unittest.TestCase):
    def test_master_csv_schema_and_valid_urls(self) -> None:
        csv_path = REPO_ROOT / "Internships.csv"
        self.assertTrue(csv_path.exists())
        with csv_path.open("r", newline="", encoding="utf-8") as fh:
            reader = csv.DictReader(fh)
            self.assertEqual(reader.fieldnames, FIELDNAMES)
            rows = list(reader)

        self.assertGreater(len(rows), 0)
        for idx, row in enumerate(rows, start=2):
            self.assertTrue(row["Organization"], f"Row {idx} missing Organization")
            self.assertTrue(row["Role/Title"], f"Row {idx} missing Role/Title")
            self.assertTrue(
                row["Application Link"].startswith(("http://", "https://")),
                f"Row {idx} has invalid Application Link: {row['Application Link']}",
            )
            self.assertIn(row["Status"], {"Active", "Rolling", "TBD", "Expired", "Unknown"})


class TestUpdaterAndFilters(unittest.TestCase):
    def test_compute_status_dates_and_keywords(self) -> None:
        ref = date(2026, 6, 1)
        self.assertEqual(compute_status("2026-06-15", today=ref), "Active")
        self.assertEqual(compute_status("2026-05-01", today=ref), "Expired")
        self.assertEqual(compute_status("Rolling", today=ref), "Rolling")
        self.assertEqual(compute_status("TBD", today=ref), "TBD")

    def test_filter_and_sort(self) -> None:
        rows = [
            {
                "Organization": "Beta",
                "Role/Title": "AI Intern",
                "Industry": "AI",
                "Location": "Bengaluru",
                "Country": "India",
                "Mode": "Hybrid",
                "Deadline": "2026-12-10",
                "Posted Date": "2026-11-01",
                "Application Link": "https://example.com/1",
                "Status": "Active",
                "Source": "Curated",
            },
            {
                "Organization": "Alpha",
                "Role/Title": "SWE Intern",
                "Industry": "Tech",
                "Location": "New York",
                "Country": "USA",
                "Mode": "Onsite",
                "Deadline": "2026-01-01",
                "Posted Date": "2025-12-01",
                "Application Link": "https://example.com/2",
                "Status": "Expired",
                "Source": "Curated",
            },
        ]
        open_only = filter_data(rows, status="open")
        self.assertEqual(len(open_only), 1)
        self.assertEqual(open_only[0]["Organization"], "Beta")

        india_rows = filter_data(rows, country="india", show_expired=True)
        self.assertEqual(len(india_rows), 1)

        sorted_org = sort_rows(rows, sort_by="org")
        self.assertEqual([r["Organization"] for r in sorted_org], ["Alpha", "Beta"])

    def test_run_update_writes_csv_json_and_readme(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            csv_path = root / "Internships.csv"
            json_path = root / "data" / "internships.json"
            readme_path = root / "README.md"

            csv_path.write_text(
                "Organization,Role/Title,Industry,Location,Country,Mode,Deadline,Posted Date,Application Link\n"
                "DRDO,Research Intern,Defense,Bengaluru,India,Onsite,2026-12-31,2026-11-01,DRDO CAIR recruitment page\n",
                encoding="utf-8",
            )
            readme_path.write_text(
                "<!-- LIVE_STATS:START -->\nold\n<!-- LIVE_STATS:END -->\n"
                "<!-- LIVE_TABLE:START -->\nold\n<!-- LIVE_TABLE:END -->\n",
                encoding="utf-8",
            )

            summary = run_update(
                csv_path=csv_path,
                json_path=json_path,
                readme_path=readme_path,
                today=date(2026, 11, 28),
            )
            self.assertEqual(summary["total"], 1)
            payload = json.loads(json_path.read_text(encoding="utf-8"))
            self.assertEqual(payload["opportunities"][0]["Application Link"], "https://www.drdo.gov.in")
            self.assertEqual(payload["opportunities"][0]["Status"], "Active")
            self.assertIn("DRDO", readme_path.read_text(encoding="utf-8"))

            stats = compute_stats(csv_path)
            self.assertEqual(stats["total"], 1)
            self.assertEqual(stats["open"], 1)


class TestLiveSync(unittest.TestCase):
    def test_sync_matches_intern_titles_and_deduplicates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sources_path = Path(tmp) / "sources.json"
            sources_path.write_text(
                json.dumps(
                    {
                        "greenhouse_boards": [
                            {"slug": "stripe", "organization": "Stripe", "industry": "Fintech"}
                        ],
                        "lever_boards": [
                            {"slug": "palantir", "organization": "Palantir", "industry": "Data & AI"}
                        ],
                        "ashby_boards": [
                            {"slug": "perplexity", "organization": "Perplexity", "industry": "AI Search"}
                        ],
                        "arbeitnow": {"enabled": True, "url": "https://arbeitnow.test/api", "max_items": 10},
                    }
                ),
                encoding="utf-8",
            )

            def fake_fetch(url: str) -> object:
                if "greenhouse" in url:
                    return {
                        "jobs": [
                            {
                                "title": "Software Engineering Intern",
                                "absolute_url": "https://stripe.com/jobs/1",
                                "location": {"name": "San Francisco, CA"},
                                "updated_at": "2026-11-20T10:00:00Z",
                            },
                            {
                                "title": "Backend Engineer, Internationalisation",
                                "absolute_url": "https://stripe.com/jobs/2",
                                "location": {"name": "Dublin, Ireland"},
                            },
                        ]
                    }
                if "lever" in url:
                    return [
                        {
                            "text": "Deployment Strategist, Internship",
                            "hostedUrl": "https://jobs.lever.co/palantir/123",
                            "categories": {"location": "London, UK"},
                            "workplaceType": "hybrid",
                            "createdAt": 1786469891368,
                        }
                    ]
                if "ashbyhq" in url:
                    return {
                        "jobs": [
                            {
                                "title": "Search ML Engineer Intern",
                                "jobUrl": "https://jobs.ashbyhq.com/Perplexity/456",
                                "location": "San Francisco, CA",
                                "workplaceType": "Hybrid",
                                "isRemote": True,
                                "isListed": True,
                                "publishedAt": "2026-11-25T10:00:00Z",
                            },
                            {
                                "title": "Hidden Intern Role",
                                "jobUrl": "https://jobs.ashbyhq.com/Perplexity/999",
                                "location": "San Francisco, CA",
                                "isListed": False,
                            },
                        ]
                    }
                return {
                    "data": [
                        {
                            "title": "AI Research Intern",
                            "company_name": "Acme AI",
                            "location": "Berlin, Germany",
                            "remote": True,
                            "url": "https://arbeitnow.test/jobs/1",
                            "tags": ["AI"],
                        }
                    ]
                }

            existing = [
                normalize_row(
                    {
                        "Organization": "Stripe",
                        "Role/Title": "Software Engineering Intern",
                        "Application Link": "https://stripe.com/jobs/1",
                        "Deadline": "Rolling",
                    }
                )
            ]
            merged, added, warnings = sync_live_opportunities(existing, sources_path, fetch_fn=fake_fetch)
            self.assertEqual(warnings, [])
            self.assertEqual(added, 3)
            self.assertEqual(len(merged), 4)
            self.assertEqual(merged[1]["Source"], "Live: Lever")
            self.assertEqual(merged[1]["Country"], "UK")
            self.assertEqual(merged[1]["Mode"], "Hybrid")
            self.assertEqual(merged[2]["Source"], "Live: Ashby")
            self.assertEqual(merged[2]["Country"], "USA")
            self.assertEqual(merged[2]["Mode"], "Hybrid")
            self.assertEqual(merged[3]["Country"], "Germany")
            self.assertEqual(merged[3]["Mode"], "Remote")
            self.assertEqual(infer_country("Bengaluru, India"), "India")
            self.assertEqual(infer_mode("Hybrid - London"), "Hybrid")


if __name__ == "__main__":
    unittest.main()
