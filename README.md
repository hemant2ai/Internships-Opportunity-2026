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
- **Last Synced:** 2026-12-08 (UTC)
- **Total Tracked:** 476 opportunities across **37** regions/countries
- **Open / Accepting Applications:** 464 (`0` dated active, `457` rolling, `7` TBD)
- **Live-Synced Feed Entries:** 449 (auto-updated via Greenhouse, Lever, Ashby & Arbeitnow public APIs)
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
| Airbnb | Brand Marketing Intern, France | Paris, France | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8376045?gh_jid=8376045) |
| Airbnb | Communications Intern, France | Paris, France | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8376005?gh_jid=8376005) |
| Airbnb | Marketing & CRM Intern, Experiences | Paris, France | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8376124?gh_jid=8376124) |
| Airbnb | Partnerships Enablement Intern | Paris, France | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8406333?gh_jid=8406333) |
| Airbnb | Sales Development Intern, Services, France | Paris, France | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8372325?gh_jid=8372325) |
| Airbnb | Sales Development Intern, Services, Italy | Milan, Italy | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8372095?gh_jid=8372095) |
| Airbnb | Sales Development Intern, Services, Spain | Barcelona, Spain | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8372424?gh_jid=8372424) |
| Airbnb | Software Engineering Intern (BS/MS) | San Francisco, California | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8360478?gh_jid=8360478) |
| Airbnb | Legal Intern, Tax | United States | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8360382?gh_jid=8360382) |
| Airbnb | Legal Intern, General Counsel | United States | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8431597?gh_jid=8431597) |
| Airbnb | Legal Intern, Privacy | United States | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://careers.airbnb.com/positions/8431495?gh_jid=8431495) |
| Amazon | Operations Manager Intern | USA | Onsite | Rolling | `Rolling` | Curated | [Apply](https://amazon.jobs) |
| Amazon Web Services | Marketing Specialist Intern | Singapore | Onsite | Rolling | `Rolling` | Curated | [Apply](https://amazon.jobs) |
| Amperecloud GmbH | Founder’s Associate Intern (m/w/d) | Berlin | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.com/jobs/companies/amperecloud-gmbh/founders-associate-intern-berlin-254682) |
| ARCHIVE GmbH | Founder's Associate - Internship or Working Student  (m/w/d) | Munich | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.com/jobs/companies/archive-gmbh/founders-associate-internship-or-working-student-munich-8493) |
| Artefact | Accounting Intern - Paris | 9th arrondissement of Paris, 75009, Paris | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.fr/jobs/companies/artefact/accounting-intern-paris-9th-arrondissement-of-paris-75009-paris-490611) |
| Artefactjobs | Accounting intern - Paris | 9th arrondissement of Paris, 75009, Paris | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.fr/jobs/companies/artefactjobs/accounting-intern-paris-9th-arrondissement-of-paris-75009-paris-247137) |
| Artefactlinkedin | Accounting intern - Paris | 9th arrondissement of Paris, 75009, Paris | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.fr/jobs/companies/artefactlinkedin/accounting-intern-paris-9th-arrondissement-of-paris-75009-paris-276398) |
| Backmarket | AI Quality & Evaluation Intern | Paris | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.fr/jobs/companies/backmarket/ai-quality-evaluation-intern-paris-142829) |
| Bitstack | Founder's Associate (Engineering, Product & Operations) - Internship | Paris | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.fr/jobs/companies/bitstack/founders-associate-engineering-product-operations-internship-paris-195525) |
| Bliro | Internship - AI Operations & Automation (m/f/d) | Munich Office | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.com/jobs/companies/bliro/internship-ai-operations-automation-munich-497827) |
| Block | Applied Research Intern, Proactive Intelligence & Customer World Models (PhD / Graduate Co-op) | Toronto, Ontario , Canada | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](http://block.xyz/careers/jobs/5108009008?gh_jid=5108009008) |
| Block | Applied Research Intern, Proactive Intelligence & Customer World Models (PhD / Graduate Co-op) | Bay Area, CA, United States of America | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](http://block.xyz/careers/jobs/5108007008?gh_jid=5108007008) |
| BOAS | Vintage Fashion Operations and Costumer Service Internship - BOAS | Amsterdam | Onsite | Rolling | `Rolling` | Live: Arbeitnow | [Apply](https://www.arbeitnow.nl/jobs/companies/boas/vintage-fashion-operations-and-costumer-service-internship-boas-amsterdam-304900) |
| Brex | Operations Intern | São Paulo, São Paulo, Brazil | Onsite | Rolling | `Rolling` | Live: Greenhouse | [Apply](https://www.brex.com/careers/8936631002?gh_jid=8936631002) |

*Showing 25 of 464 open listings. Browse & filter all 476 entries in the [Interactive Web Portal](https://hemant2ai.github.io/Internships-Opportunity-2026/) or [`Internships.csv`](Internships.csv).*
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
---

## Mandatory Disclaimers & Open-Source Limitations

- **Public Sources Only — Not Career, Financial, or Legal Advice:** All listings, funding notes, hiring deltas, role predictions, and benchmark salary bands are aggregated or inferred automatically from public ATS career pages, RSS news feeds, and public job boards.
- **Heuristic Estimates & Incomplete Visibility:** Predicted roles, funding stages, or caution/flag indicators are open-source heuristic estimates — **not** guarantees of active vacancies, compensation, or a company's financial health. Public feeds omit undisclosed bridge rounds, bootstrapped profitability, and private referral hiring.
- **Verify Independently & No Affiliation:** Always confirm eligibility, sponsorship, compensation, and status directly on each company's official career portal or regulatory filings before applying or switching roles. All company names and trademarks belong to their respective owners.
