"""Fetch live internship opportunities from public, no-auth job board APIs."""

from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

INTERN_TITLE_PATTERN = re.compile(r"\b(intern|internship|internships|co-op)\b", re.IGNORECASE)
DEFAULT_TIMEOUT_SEC = 10
USER_AGENT = "Internships-Opportunity-2026-Bot/1.0 (+https://github.com/hemant2ai/Internships-Opportunity-2026)"


def _fetch_json(url: str, timeout: int = DEFAULT_TIMEOUT_SEC) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def infer_country(location: str) -> str:
    """Infer a clean country label from a free-text job location."""
    loc = location.strip()
    lower = loc.lower()
    if not loc:
        return "Global"
    if any(tok in lower for tok in ("india", "bengaluru", "bangalore", "mumbai", "delhi", "hyderabad", "pune", "chennai")):
        return "India"
    if any(tok in lower for tok in ("united states", "usa", "u.s.", "pittsburgh", "san francisco", "new york", "seattle", "austin", "boston", "chicago")) or re.search(r",\s*(ca|ny|tx|wa|ma|il|pa|va|ga|co|nj|nc|fl|or|mi|oh|az)\b", lower):
        return "USA"
    if any(tok in lower for tok in ("united kingdom", "london", ", uk")):
        return "UK"
    if any(tok in lower for tok in ("canada", "toronto", "vancouver", "montreal", "waterloo")):
        return "Canada"
    if any(tok in lower for tok in ("germany", "berlin", "munich", "hamburg", "cologne", "frankfurt")):
        return "Germany"
    if any(tok in lower for tok in ("netherlands", "amsterdam", "delft", "rotterdam", "utrecht", "eindhoven")):
        return "Netherlands"
    if any(tok in lower for tok in ("romania", "bucharest", "cluj")):
        return "Romania"
    if any(tok in lower for tok in ("singapore",)):
        return "Singapore"
    if any(tok in lower for tok in ("ireland", "dublin")):
        return "Ireland"
    if any(tok in lower for tok in ("japan", "tokyo")):
        return "Japan"
    if any(tok in lower for tok in ("europe", "emea", "paris", "zurich", "stockholm")):
        return "Europe"
    if "remote" in lower or lower in {"in-office", "hybrid", "onsite", "multiple"}:
        return "Global"
    return loc.split(",")[-1].strip() or "Global"


def infer_mode(location: str, remote_flag: bool = False, workplace_type: str = "") -> str:
    """Infer work mode (Remote / Hybrid / Onsite) from explicit metadata or location text."""
    wp = workplace_type.strip().lower()
    if wp in {"hybrid", "remote", "onsite"}:
        return wp.capitalize()
    if wp == "on-site":
        return "Onsite"
    lower = location.lower()
    if remote_flag or "remote" in lower:
        return "Remote"
    if "hybrid" in lower:
        return "Hybrid"
    return "Onsite"


def _parse_iso_date(value: str | int | float | None) -> str:
    if isinstance(value, (int, float)):
        ts = float(value)
        if ts > 1e11:  # Millisecond epoch (e.g. Lever createdAt)
            ts /= 1000.0
        return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
    if isinstance(value, str) and value.strip():
        match = re.match(r"(\d{4}-\d{2}-\d{2})", value.strip())
        if match:
            return match.group(1)
    return datetime.now(timezone.utc).strftime("%Y-%m-%d")


def fetch_greenhouse_board(board: dict[str, str], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    """Fetch matching internship postings from a public Greenhouse board."""
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    industry = board.get("industry") or "Technology"
    url = f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs"
    data = fetch_fn(url)
    jobs = data.get("jobs", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        title = str(job.get("title") or "").strip()
        apply_url = str(job.get("absolute_url") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")):
            continue
        if not INTERN_TITLE_PATTERN.search(title):
            continue
        loc_obj = job.get("location") or {}
        location = str(loc_obj.get("name") or "Global").strip() if isinstance(loc_obj, dict) else "Global"
        posted = _parse_iso_date(job.get("updated_at") or job.get("first_published"))
        results.append(
            {
                "Organization": org,
                "Role/Title": title,
                "Industry": industry,
                "Location": location,
                "Country": infer_country(location),
                "Mode": infer_mode(location),
                "Deadline": "Rolling",
                "Posted Date": posted,
                "Application Link": apply_url,
                "Status": "Rolling",
                "Source": "Live: Greenhouse",
            }
        )
    return results


def fetch_lever_board(board: dict[str, str], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    """Fetch matching internship postings from a public Lever board."""
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    industry = board.get("industry") or "Technology"
    url = f"https://api.lever.co/v0/postings/{slug}?mode=json"
    data = fetch_fn(url)
    jobs = data if isinstance(data, list) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        if not isinstance(job, dict):
            continue
        title = str(job.get("text") or "").strip()
        apply_url = str(job.get("hostedUrl") or job.get("applyUrl") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")):
            continue
        if not INTERN_TITLE_PATTERN.search(title):
            continue
        categories = job.get("categories") or {}
        location = str(categories.get("location") or "Global").strip() if isinstance(categories, dict) else "Global"
        workplace_type = str(job.get("workplaceType") or "")
        posted = _parse_iso_date(job.get("createdAt"))
        results.append(
            {
                "Organization": org,
                "Role/Title": title,
                "Industry": industry,
                "Location": location,
                "Country": infer_country(location),
                "Mode": infer_mode(location, workplace_type=workplace_type),
                "Deadline": "Rolling",
                "Posted Date": posted,
                "Application Link": apply_url,
                "Status": "Rolling",
                "Source": "Live: Lever",
            }
        )
    return results


def fetch_ashby_board(board: dict[str, str], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    """Fetch matching internship postings from a public Ashby job board."""
    slug = board["slug"]
    org = board.get("organization") or slug.title()
    industry = board.get("industry") or "Technology"
    url = f"https://api.ashbyhq.com/posting-api/job-board/{slug}"
    data = fetch_fn(url)
    jobs = data.get("jobs", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        if not isinstance(job, dict):
            continue
        if job.get("isListed") is False:
            continue
        title = str(job.get("title") or "").strip()
        apply_url = str(job.get("jobUrl") or job.get("applyUrl") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")):
            continue
        if not INTERN_TITLE_PATTERN.search(title):
            continue
        location = str(job.get("location") or "Global").strip()
        workplace_type = str(job.get("workplaceType") or "")
        remote_flag = bool(job.get("isRemote", False))
        posted = _parse_iso_date(job.get("publishedAt"))
        results.append(
            {
                "Organization": org,
                "Role/Title": title,
                "Industry": industry,
                "Location": location,
                "Country": infer_country(location),
                "Mode": infer_mode(location, remote_flag=remote_flag, workplace_type=workplace_type),
                "Deadline": "Rolling",
                "Posted Date": posted,
                "Application Link": apply_url,
                "Status": "Rolling",
                "Source": "Live: Ashby",
            }
        )
    return results


def fetch_arbeitnow(config: dict[str, Any], fetch_fn: Any = _fetch_json) -> list[dict[str, str]]:
    """Fetch matching internship postings from Arbeitnow's public job feed."""
    if not config.get("enabled", True):
        return []
    url = str(config.get("url") or "https://www.arbeitnow.com/api/job-board-api")
    max_items = int(config.get("max_items", 25))
    data = fetch_fn(url)
    jobs = data.get("data", []) if isinstance(data, dict) else []

    results: list[dict[str, str]] = []
    for job in jobs:
        title = str(job.get("title") or "").strip()
        apply_url = str(job.get("url") or "").strip()
        if not title or not apply_url.startswith(("http://", "https://")):
            continue
        if not INTERN_TITLE_PATTERN.search(title):
            continue
        org = str(job.get("company_name") or "Unknown").strip()
        location = str(job.get("location") or "Europe").strip()
        tags = job.get("tags") or []
        industry = str(tags[0]).strip() if isinstance(tags, list) and tags else "Technology"
        remote_flag = bool(job.get("remote", False))
        posted = _parse_iso_date(job.get("created_at"))
        results.append(
            {
                "Organization": org,
                "Role/Title": title,
                "Industry": industry,
                "Location": location,
                "Country": infer_country(location),
                "Mode": infer_mode(location, remote_flag=remote_flag),
                "Deadline": "Rolling",
                "Posted Date": posted,
                "Application Link": apply_url,
                "Status": "Rolling",
                "Source": "Live: Arbeitnow",
            }
        )
        if len(results) >= max_items:
            break
    return results


def _dedupe_key(row: dict[str, str]) -> tuple[str, str, str]:
    return (
        row.get("Organization", "").strip().lower(),
        row.get("Role/Title", "").strip().lower(),
        row.get("Application Link", "").strip().rstrip("/").lower(),
    )


def sync_live_opportunities(
    existing_rows: list[dict[str, str]],
    sources_path: Path,
    fetch_fn: Any = _fetch_json,
) -> tuple[list[dict[str, str]], int, list[str]]:
    """Fetch live feeds from ``sources_path`` and merge unseen items into ``existing_rows``."""
    if not sources_path.exists():
        return list(existing_rows), 0, [f"Sources config not found: {sources_path}"]

    config = json.loads(sources_path.read_text(encoding="utf-8"))
    merged = list(existing_rows)
    seen_keys = {_dedupe_key(r) for r in merged}
    seen_links = {r.get("Application Link", "").strip().rstrip("/").lower() for r in merged if r.get("Application Link")}
    added = 0
    warnings: list[str] = []

    candidates: list[dict[str, str]] = []
    connectors = (
        ("greenhouse_boards", "Greenhouse", fetch_greenhouse_board),
        ("lever_boards", "Lever", fetch_lever_board),
        ("ashby_boards", "Ashby", fetch_ashby_board),
    )
    for config_key, label, fetcher in connectors:
        for board in config.get(config_key, []):
            try:
                candidates.extend(fetcher(board, fetch_fn=fetch_fn))
            except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
                warnings.append(f"{label} ({board.get('slug')}): {exc}")

    if "arbeitnow" in config:
        try:
            candidates.extend(fetch_arbeitnow(config["arbeitnow"], fetch_fn=fetch_fn))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ValueError) as exc:
            warnings.append(f"Arbeitnow: {exc}")

    for item in candidates:
        key = _dedupe_key(item)
        link = item["Application Link"].strip().rstrip("/").lower()
        if key in seen_keys or (link and link in seen_links):
            continue
        seen_keys.add(key)
        if link:
            seen_links.add(link)
        merged.append(item)
        added += 1

    return merged, added, warnings
