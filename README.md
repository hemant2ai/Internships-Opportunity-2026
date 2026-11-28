# 🌍 Internships Opportunity 2026 — Centralized Live Hub

[![CI Validation & Tests](https://github.com/hemant2ai/Internships-Opportunity-2026/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/Internships-Opportunity-2026/actions/workflows/ci.yml)
[![Daily Live Sync](https://github.com/hemant2ai/Internships-Opportunity-2026/actions/workflows/daily-sync.yml/badge.svg)](https://github.com/hemant2ai/Internships-Opportunity-2026/actions/workflows/daily-sync.yml)

A **centralized, auto-synced platform** where anyone can search, filter, and apply to live 2026 internship opportunities across **India 🇮🇳 and Globally 🌎** — combining verified community listings with automated daily syncs from public company ATS boards.

- **Web Portal (GitHub Pages):** [`https://hemant2ai.github.io/Internships-Opportunity-2026/`](https://hemant2ai.github.io/Internships-Opportunity-2026/)
- **Master Dataset:** [`Internships.csv`](Internships.csv) & [`data/internships.json`](data/internships.json)
- **Submit a Listing:** [Open an Internship Issue](https://github.com/hemant2ai/Internships-Opportunity-2026/issues/new/choose)

---

## 📊 Live Snapshot

<!-- LIVE_STATS:START -->
- **Last Synced:** 2026-11-28 (UTC)
- **Total Tracked:** 96 opportunities across **16** regions/countries
- **Open / Accepting Applications:** 84 (`0` dated active, `77` rolling, `7` TBD)
- **Live-Synced Feed Entries:** 69 (auto-updated via Greenhouse & Arbeitnow public APIs)
<!-- LIVE_STATS:END -->

---

## 🏗 Centralized System Architecture

```mermaid
flowchart LR
    A[Curated Community Listings] --> C[updater.py]
    B[Public ATS & Job Feeds\nsources.json + sync_live.py] --> C
    C --> D[Internships.csv\nSingle Source of Truth]
    C --> E[data/internships.json]
    C --> F[README.md Live Table]
    D --> G[filter.py & stats.py CLI]
    E --> H[index.html Interactive Web Portal]
```

---

## 🔥 Live Open Opportunities (Auto-Updated Preview)

<!-- LIVE_TABLE:START -->
| Organization | Role | Location | Mode | Deadline | Status | Source | Apply |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Amazon | Operations Manager Intern | USA | Onsite | Rolling | `Rolling` | Curated | [Apply](https://amazon.jobs) |
| Amazon Web Services | Marketing Specialist Intern | Singapore | Onsite | Rolling | `Rolling` | Curated | [Apply](https://amazon.jobs) |
| Cloudflare | People Team Intern, EMEA Employment Compliance & Manager Enablement (Spring 2027) | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8383449?gh_jid=8383449) |
| Cloudflare | Product Manager Intern (2027) - Austin, TX | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8274790?gh_jid=8274790) |
| Cloudflare | Product Manager Intern (2027) - Lisbon, PT | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8332008?gh_jid=8332008) |
| Cloudflare | Product Manager Intern (2027) - London, UK | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8328914?gh_jid=8328914) |
| Cloudflare | Software Engineer Intern (2027) | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8245197?gh_jid=8245197) |
| Cloudflare | Software Engineer Intern (2027) - Austin, TX | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8199958?gh_jid=8199958) |
| Cloudflare | Software Engineer Intern (2027) - London, UK | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8245211?gh_jid=8245211) |
| Creative Clicks B.V. | Data & BI Intern | Amsterdam, Noord-Holland, Netherlands | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.nl/jobs/companies/creative-clicks-bv/data-bi-intern-amsterdam-269559) |
| Databricks | Data Science Intern (2027 Start) | Mountain View, California; San Francisco, California | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=6866538002) |
| Databricks | PhD GenAI Research Scientist Intern | San Francisco, California | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=7011263002) |
| Databricks | Product Design Intern (2027 Start) | San Francisco, California; Seattle, Washington | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=8787352002) |
| Databricks | Product Management Intern (2027) - Amsterdam | Amsterdam, Netherlands | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=8133715002) |
| Databricks | Product Management Intern (2027) - Belgrade | Belgrade, Serbia | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=8863328002) |
| Databricks | Product Management Intern (2027) - Berlin | Berlin, Germany | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=8145776002) |
| Databricks | Product Management Intern (Summer 2027) | Bellevue, Washington; Mountain View, California; San Francisco, California | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=6883068002) |
| Databricks | Software Engineering Intern (2027) | Bellevue, Washington; Mountain View, California; San Francisco, California; Vancouver, Canada | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=6865687002) |
| Databricks | Software Engineering Intern (2027 Start) - Aarhus | Aarhus, Denmark | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=8133710002) |
| Databricks | Software Engineering Intern (2027 Start) - Amsterdam | Amsterdam, Netherlands | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=6866534002) |
| Databricks | Software Engineering Intern (2027 Start) - Belgrade | Belgrade, Serbia | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=7640764002) |
| Databricks | Software Engineering Intern (2027 Start) - Berlin | Berlin, Germany | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=6866531002) |
| Databricks | Software Engineering Intern (2027 Start) - London | London, United Kingdom | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://databricks.com/company/careers/open-positions/job?gh_jid=8847738002) |
| Doctolib | AI Engineer Intern (x/f/m) - Paris | Paris | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.fr/jobs/companies/doctolib/ai-engineer-intern-paris-levallois-perret-132709) |
| Duolingo | AI Research Intern (PhD) | New York, NY; Pittsburgh, PA | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.duolingo.com/jobs/8928712002?gh_jid=8928712002) |

*Showing 25 of 84 open listings. Browse & filter all 96 entries in the [Interactive Web Portal](https://hemant2ai.github.io/Internships-Opportunity-2026/) or [`Internships.csv`](Internships.csv).*
<!-- LIVE_TABLE:END -->

---

## 🚀 Use Locally (Web Portal & CLI)

Zero third-party Python packages are required (standard library only).

```bash
git clone https://github.com/hemant2ai/Internships-Opportunity-2026.git
cd Internships-Opportunity-2026

# 1. Sync live postings from public feeds + refresh statuses, JSON, and README
python updater.py --sync

# 2. Search & filter from the terminal
python filter.py --country India --status open
python filter.py --keyword "AI" --mode Remote --sort posted

# 3. View dataset analytics
python stats.py

# 4. Launch the centralized web portal locally
python -m http.server 8000
# Open http://localhost:8000 in your browser
```

---

## 🎓 Curated India & IIT Research Programs

| IIT / Institute | Program | Field | Location | Mode | Official Portal |
| --- | --- | --- | --- | --- | --- |
| IIT Bombay | Summer Research Fellowship | Engineering & Science | Mumbai | Onsite | [Apply Here](https://www.iitb.ac.in) |
| IIT Delhi | Undergraduate Research Internship | Tech & Policy | Delhi | Onsite | [Apply Here](https://home.iitd.ac.in) |
| IIT Madras | Research Internship | AI / Robotics | Chennai | Onsite | [Apply Here](https://www.iitm.ac.in) |
| IIT Kanpur | SURGE Internship | Engineering | Kanpur | Onsite | [Apply Here](https://www.iitk.ac.in) |
| IIT Kharagpur | Summer Internship | Core Engineering | Kharagpur | Onsite | [Apply Here](https://www.iitkgp.ac.in) |
| IIT Roorkee | Research Intern | Civil / Mechanical | Roorkee | Onsite | [Apply Here](https://www.iitr.ac.in) |
| IIT Guwahati | Research Program | Tech & Science | Guwahati | Onsite | [Apply Here](https://www.iitg.ac.in) |
| IIT Hyderabad | AI Internship | Artificial Intelligence | Hyderabad | Hybrid | [Apply Here](https://www.iith.ac.in) |
| IIT BHU | Engineering Internship | Engineering | Varanasi | Onsite | [Apply Here](https://www.iitbhu.ac.in) |

---

## 🤝 Contributing & Automation

- **Daily Sync:** `.github/workflows/daily-sync.yml` runs automatically every day at `06:00 UTC` to pull live postings from `sources.json`, expire past deadlines, regenerate `data/internships.json`, and refresh this `README.md`.
- **PR Validation:** `.github/workflows/ci.yml` verifies schema integrity, valid URLs, and unit tests on every push and pull request.
- See [CONTRIBUTING.md](CONTRIBUTING.md) to add new opportunities or new public Greenhouse/job feeds in `sources.json`.

---

## ⚠ Disclaimer

All links redirect to official company career portals or public job boards. Applicants should verify eligibility, visa rules, and deadlines directly on the official posting.

⭐ **If this centralized hub helps your 2026 internship search, please star the repo and share it!**
