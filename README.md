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
- **Total Tracked:** 203 opportunities across **21** regions/countries
- **Open / Accepting Applications:** 191 (`0` dated active, `184` rolling, `7` TBD)
- **Live-Synced Feed Entries:** 176 (auto-updated via Greenhouse, Lever, Ashby & Arbeitnow public APIs)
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
| Brex | Operations Intern | São Paulo, São Paulo, Brazil | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.brex.com/careers/8936631002?gh_jid=8936631002) |
| Brex | Software Engineer, Internship - 2027 | São Paulo, São Paulo, Brazil | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.brex.com/careers/8935242002?gh_jid=8935242002) |
| Cloudflare | People Team Intern, EMEA Employment Compliance & Manager Enablement (Spring 2027) | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8383449?gh_jid=8383449) |
| Cloudflare | Product Manager Intern (2027) - Austin, TX | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8274790?gh_jid=8274790) |
| Cloudflare | Product Manager Intern (2027) - Lisbon, PT | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8332008?gh_jid=8332008) |
| Cloudflare | Product Manager Intern (2027) - London, UK | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8328914?gh_jid=8328914) |
| Cloudflare | Software Engineer Intern (2027) | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8245197?gh_jid=8245197) |
| Cloudflare | Software Engineer Intern (2027) - Austin, TX | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8199958?gh_jid=8199958) |
| Cloudflare | Software Engineer Intern (2027) - London, UK | In-Office | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://boards.greenhouse.io/cloudflare/jobs/8245211?gh_jid=8245211) |
| Cohere | Research Internship (Winter 2027) | Canada | Remote | Rolling | `Rolling` | Live: Ashby | [Apply](https://jobs.ashbyhq.com/cohere/73bd3e2b-6597-4124-b64b-1e5dbc32e785) |
| Cohere | Machine Learning Intern/Co-op  (Winter 2027) | Canada | Remote | Rolling | `Rolling` | Live: Ashby | [Apply](https://jobs.ashbyhq.com/cohere/36d1f52f-8270-4652-adf5-5303a0ff341b) |
| Coinbase | Acceleration Programs Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175363?gh_jid=8175363) |
| Coinbase | Accounting Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8173991?gh_jid=8173991) |
| Coinbase | Analytics Engineer Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175471?gh_jid=8175471) |
| Coinbase | Associate Product Manager Intern | Hybrid - San Francisco, CA | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8168322?gh_jid=8168322) |
| Coinbase | Business Controller Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175366?gh_jid=8175366) |
| Coinbase | Credit Risk Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175369?gh_jid=8175369) |
| Coinbase | Employee and Workplace Experience Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175429?gh_jid=8175429) |
| Coinbase | Forward Deployed Engineer Intern (HR Technology) | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175510?gh_jid=8175510) |
| Coinbase | Institutional Operations Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175569?gh_jid=8175569) |
| Coinbase | Internal Audit Analytics Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8221238?gh_jid=8221238) |
| Coinbase | Internal Audit Intern | Hybrid - New York, NY | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175432?gh_jid=8175432) |
| Coinbase | Machine Learning Engineer Intern | Hybrid - San Francisco, CA | Hybrid | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.coinbase.com/careers/positions/8175441?gh_jid=8175441) |

*Showing 25 of 191 open listings. Browse & filter all 203 entries in the [Interactive Web Portal](https://hemant2ai.github.io/Internships-Opportunity-2026/) or [`Internships.csv`](Internships.csv).*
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
