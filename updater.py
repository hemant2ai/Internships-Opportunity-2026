"""Centralized dataset updater: validates links, computes statuses, syncs live feeds,
exports JSON for the web portal, and refreshes README.md live counters & table."""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path

from sync_live import sync_live_opportunities

REPO_ROOT = Path(__file__).resolve().parent
CSV_PATH = REPO_ROOT / "Internships.csv"
JSON_PATH = REPO_ROOT / "data" / "internships.json"
README_PATH = REPO_ROOT / "README.md"
SOURCES_PATH = REPO_ROOT / "sources.json"

FIELDNAMES = [
    "Organization",
    "Role/Title",
    "Industry",
    "Location",
    "Country",
    "Mode",
    "Deadline",
    "Posted Date",
    "Application Link",
    "Status",
    "Source",
]

STATS_START = "<!-- LIVE_STATS:START -->"
STATS_END = "<!-- LIVE_STATS:END -->"
TABLE_START = "<!-- LIVE_TABLE:START -->"
TABLE_END = "<!-- LIVE_TABLE:END -->"

# Fix legacy non-URL text entries cleanly without losing the listing.
KNOWN_URL_FIXES = {
    "DRDO CAIR recruitment page": "https://www.drdo.gov.in",
}


def compute_status(deadline: str, today: date | None = None) -> str:
    """Compute standardized status from ``Deadline``."""
    ref = today or datetime.now(timezone.utc).date()
    value = (deadline or "").strip()
    if not value or value.upper() == "TBD":
        return "TBD"
    if value.lower() == "rolling":
        return "Rolling"
    try:
        deadline_date = datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return "Unknown"
    return "Expired" if deadline_date < ref else "Active"


def normalize_row(row: dict[str, str], today: date | None = None) -> dict[str, str]:
    """Normalize schema columns, clean links, and recalculate ``Status``."""
    cleaned = {col: str(row.get(col) or "").strip() for col in FIELDNAMES}
    link = cleaned["Application Link"]
    if link in KNOWN_URL_FIXES:
        cleaned["Application Link"] = KNOWN_URL_FIXES[link]
    cleaned["Status"] = compute_status(cleaned["Deadline"], today=today)
    if not cleaned["Source"]:
        cleaned["Source"] = "Curated"
    return cleaned


def load_csv(csv_path: Path = CSV_PATH) -> list[dict[str, str]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        return [dict(row) for row in reader if any(str(v or "").strip() for v in row.values())]


def write_csv(rows: list[dict[str, str]], csv_path: Path = CSV_PATH) -> None:
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDNAMES)
        writer.writeheader()
        for row in rows:
            writer.writerow({col: row.get(col, "") for col in FIELDNAMES})


def write_json(rows: list[dict[str, str]], json_path: Path = JSON_PATH, today: date | None = None) -> None:
    json_path.parent.mkdir(parents=True, exist_ok=True)
    ref = today or datetime.now(timezone.utc).date()
    status_counts = Counter(r["Status"] for r in rows)
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "as_of_date": ref.isoformat(),
        "total": len(rows),
        "open_count": status_counts["Active"] + status_counts["Rolling"] + status_counts["TBD"],
        "status_counts": dict(status_counts),
        "opportunities": rows,
    }
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def _replace_marker_block(text: str, start_marker: str, end_marker: str, replacement: str) -> str:
    pattern = re.compile(
        rf"{re.escape(start_marker)}.*?{re.escape(end_marker)}",
        re.DOTALL,
    )
    block = f"{start_marker}\n{replacement}\n{end_marker}"
    if pattern.search(text):
        return pattern.sub(block, text, count=1)
    return text


def _escape_md(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def update_readme(rows: list[dict[str, str]], readme_path: Path = README_PATH, today: date | None = None) -> None:
    if not readme_path.exists():
        return
    ref = today or datetime.now(timezone.utc).date()
    status_counts = Counter(r["Status"] for r in rows)
    open_count = status_counts["Active"] + status_counts["Rolling"] + status_counts["TBD"]
    live_count = sum(1 for r in rows if r["Source"].startswith("Live:"))
    countries_count = len({r["Country"] for r in rows if r["Country"]})

    stats_md = (
        f"- **Last Synced:** {ref.isoformat()} (UTC)\n"
        f"- **Total Tracked:** {len(rows)} opportunities across **{countries_count}** regions/countries\n"
        f"- **Open / Accepting Applications:** {open_count} "
        f"(`{status_counts['Active']}` dated active, `{status_counts['Rolling']}` rolling, `{status_counts['TBD']}` TBD)\n"
        f"- **Live-Synced Feed Entries:** {live_count} (auto-updated via Greenhouse, Lever, Ashby & Arbeitnow public APIs)"
    )

    open_rows = [r for r in rows if r["Status"] in {"Active", "Rolling", "TBD"}]
    open_rows.sort(key=lambda r: (0 if r["Status"] == "Active" else 1, r["Deadline"], r["Organization"].lower()))
    preview = open_rows[:25]

    lines = [
        "| Organization | Role | Location | Mode | Deadline | Status | Source | Apply |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in preview:
        link = r["Application Link"]
        apply_cell = f"[Apply]({link})" if link.startswith(("http://", "https://")) else "See Portal"
        lines.append(
            f"| {_escape_md(r['Organization'])} | {_escape_md(r['Role/Title'])} | "
            f"{_escape_md(r['Location'])} | {_escape_md(r['Mode'])} | "
            f"{_escape_md(r['Deadline'])} | `{r['Status']}` | {_escape_md(r['Source'])} | {apply_cell} |"
        )
    if len(open_rows) > len(preview):
        lines.append(f"\n*Showing {len(preview)} of {len(open_rows)} open listings. Browse & filter all {len(rows)} entries in the [Interactive Web Portal](https://hemant2ai.github.io/Internships-Opportunity-2026/) or [`Internships.csv`](Internships.csv).*")

    content = readme_path.read_text(encoding="utf-8")
    content = _replace_marker_block(content, STATS_START, STATS_END, stats_md)
    content = _replace_marker_block(content, TABLE_START, TABLE_END, "\n".join(lines))
    readme_path.write_text(content, encoding="utf-8")


def run_update(
    *,
    csv_path: Path = CSV_PATH,
    json_path: Path = JSON_PATH,
    readme_path: Path = README_PATH,
    sources_path: Path = SOURCES_PATH,
    sync_live: bool = False,
    today: date | None = None,
) -> dict[str, object]:
    rows = [normalize_row(r, today=today) for r in load_csv(csv_path)]
    added = 0
    warnings: list[str] = []

    if sync_live:
        rows, added, warnings = sync_live_opportunities(rows, sources_path=sources_path)
        rows = [normalize_row(r, today=today) for r in rows]

    write_csv(rows, csv_path=csv_path)
    write_json(rows, json_path=json_path, today=today)
    update_readme(rows, readme_path=readme_path, today=today)

    return {
        "total": len(rows),
        "added": added,
        "warnings": warnings,
        "status_counts": dict(Counter(r["Status"] for r in rows)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Update internship statuses, live feeds, JSON, and README.")
    parser.add_argument("--sync", action="store_true", help="Fetch live internships from sources.json APIs.")
    args = parser.parse_args(argv)

    summary = run_update(sync_live=args.sync)
    print(f"Updated {summary['total']} internship(s) (added {summary['added']} live listing(s)).")
    print(f"Status breakdown: {summary['status_counts']}")
    for warning in summary["warnings"]:
        print(f"Warning: {warning}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
