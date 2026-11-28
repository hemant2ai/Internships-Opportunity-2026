"""CLI tool to search, filter, and sort 2026 internship opportunities."""

from __future__ import annotations

import argparse
import csv
import json
from datetime import datetime
from pathlib import Path

DEFAULT_CSV = Path(__file__).resolve().parent / "Internships.csv"
OPEN_STATUSES = {"Active", "Rolling", "TBD"}


def load_data(csv_path: Path = DEFAULT_CSV) -> list[dict[str, str]]:
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV dataset not found: {csv_path}")
    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        return [dict(row) for row in csv.DictReader(fh)]


def filter_data(
    rows: list[dict[str, str]],
    *,
    keyword: str | None = None,
    country: str | None = None,
    industry: str | None = None,
    mode: str | None = None,
    status: str | None = None,
    show_expired: bool = False,
) -> list[dict[str, str]]:
    """Filter internship rows by keyword, location, industry, mode, and status."""
    filtered = rows

    if status:
        target = status.strip().lower()
        if target == "open":
            filtered = [r for r in filtered if r.get("Status", "") in OPEN_STATUSES]
        elif target != "all":
            filtered = [r for r in filtered if r.get("Status", "").lower() == target]
    elif not show_expired:
        filtered = [r for r in filtered if r.get("Status", "") != "Expired"]

    if keyword:
        needle = keyword.strip().lower()
        filtered = [
            r
            for r in filtered
            if any(needle in str(v).lower() for v in r.values())
        ]

    if country:
        target_country = country.strip().lower()
        filtered = [
            r
            for r in filtered
            if target_country in r.get("Country", "").lower()
            or target_country in r.get("Location", "").lower()
        ]

    if industry:
        target_industry = industry.strip().lower()
        filtered = [r for r in filtered if target_industry in r.get("Industry", "").lower()]

    if mode:
        target_mode = mode.strip().lower()
        filtered = [r for r in filtered if target_mode in r.get("Mode", "").lower()]

    return filtered


def sort_rows(rows: list[dict[str, str]], sort_by: str = "deadline") -> list[dict[str, str]]:
    """Sort rows by ``deadline``, ``posted``, or ``org``."""
    if sort_by == "org":
        return sorted(rows, key=lambda r: r.get("Organization", "").lower())
    if sort_by == "posted":
        return sorted(rows, key=lambda r: r.get("Posted Date", ""), reverse=True)

    def deadline_key(row: dict[str, str]) -> tuple[int, str]:
        raw = row.get("Deadline", "").strip()
        try:
            datetime.strptime(raw, "%Y-%m-%d")
            return (0, raw)
        except ValueError:
            if raw.lower() == "rolling":
                return (1, "9999-12-30")
            return (2, "9999-12-31")

    return sorted(rows, key=deadline_key)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Search and filter 2026 internship listings.")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV, help="Path to Internships.csv")
    parser.add_argument("-k", "--keyword", help="Search keyword across all fields")
    parser.add_argument("-c", "--country", help="Filter by country or city (e.g. India, USA, Global)")
    parser.add_argument("-i", "--industry", help="Filter by industry (e.g. AI, Finance, Technology)")
    parser.add_argument("-m", "--mode", help="Filter by work mode (Onsite, Hybrid, Remote)")
    parser.add_argument("-s", "--status", help="Filter by status (open, active, rolling, tbd, expired, all)")
    parser.add_argument("--show-expired", action="store_true", help="Include expired deadlines")
    parser.add_argument("--sort", choices=["deadline", "posted", "org"], default="deadline")
    parser.add_argument("--limit", type=int, default=0, help="Limit number of results (0 = all)")
    parser.add_argument("--json", action="store_true", dest="json_output", help="Output JSON")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    rows = load_data(args.csv)
    results = filter_data(
        rows,
        keyword=args.keyword,
        country=args.country,
        industry=args.industry,
        mode=args.mode,
        status=args.status,
        show_expired=args.show_expired,
    )
    results = sort_rows(results, sort_by=args.sort)
    if args.limit > 0:
        results = results[: args.limit]

    if args.json_output:
        print(json.dumps(results, indent=2, ensure_ascii=False))
        return 0

    if not results:
        print("No matching internships found.")
        return 0

    print(f"\nFound {len(results)} internship(s):\n")
    for idx, row in enumerate(results, start=1):
        print(
            f"{idx:>2}. {row['Organization']} — {row['Role/Title']} "
            f"[{row['Location']} | {row['Mode']} | {row['Status']}]"
        )
        print(f"    Deadline: {row['Deadline']} | Apply: {row['Application Link']}")
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
