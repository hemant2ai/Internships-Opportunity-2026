"""Generate analytics and breakdowns for Internships.csv."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

DEFAULT_CSV = Path(__file__).resolve().parent / "Internships.csv"


def compute_stats(csv_path: Path = DEFAULT_CSV) -> dict[str, object]:
    """Compute counts by status, source, country, mode, and top industries."""
    if not csv_path.exists():
        raise FileNotFoundError(f"CSV dataset not found: {csv_path}")

    with csv_path.open("r", newline="", encoding="utf-8") as fh:
        rows = [dict(r) for r in csv.DictReader(fh)]

    by_status = Counter(r.get("Status") or "Unknown" for r in rows)
    by_source = Counter(r.get("Source") or "Curated" for r in rows)
    by_country = Counter(r.get("Country") or "Unknown" for r in rows)
    by_mode = Counter(r.get("Mode") or "Unknown" for r in rows)
    by_industry = Counter(r.get("Industry") or "Other" for r in rows)

    return {
        "total": len(rows),
        "open": by_status["Active"] + by_status["Rolling"] + by_status["TBD"],
        "by_status": dict(by_status.most_common()),
        "by_source": dict(by_source.most_common()),
        "by_country": dict(by_country.most_common()),
        "by_mode": dict(by_mode.most_common()),
        "top_industries": dict(by_industry.most_common(10)),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Show statistics for Internships.csv")
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV)
    parser.add_argument("--json", action="store_true", dest="json_output")
    args = parser.parse_args(argv)

    summary = compute_stats(args.csv)
    if args.json_output:
        print(json.dumps(summary, indent=2, ensure_ascii=False))
        return 0

    print(f"\n=== Internships Opportunity 2026 Stats ===")
    print(f"Total listings: {summary['total']} (Open: {summary['open']})\n")
    for label, key in (
        ("Status", "by_status"),
        ("Source", "by_source"),
        ("Work Mode", "by_mode"),
        ("Countries", "by_country"),
        ("Top Industries", "top_industries"),
    ):
        print(f"{label}:")
        for item, count in summary[key].items():  # type: ignore[union-attr]
            print(f"  {item:<28} {count}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
