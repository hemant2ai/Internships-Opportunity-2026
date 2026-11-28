# Contributing to Internships Opportunity 2026

Thank you for helping keep this centralized 2026 internship database accurate and up to date!

## Option 1: Quick Submission (No Git Needed)

Use the **[Submit Internship Issue Form](https://github.com/hemant2ai/Internships-Opportunity-2026/issues/new/choose)** with the official career page URL.

## Option 2: Pull Request (Direct CSV Update)

1. Fork this repository and edit `Internships.csv`.
2. Follow the exact 11-column CSV schema:
   `Organization,Role/Title,Industry,Location,Country,Mode,Deadline,Posted Date,Application Link,Status,Source`
3. Ensure:
   - `Application Link` starts with `https://` and points to an official application or career portal.
   - `Deadline` is `YYYY-MM-DD`, `Rolling`, or `TBD`.
   - `Posted Date` is `YYYY-MM-DD`.
   - Values containing commas (e.g. `"Bengaluru, India"`) are wrapped in double quotes.
   - No duplicate `Application Link` or `(Organization, Role/Title)` entry exists.
4. Run the updater & validation suite before opening your PR:

```bash
python updater.py
python -m unittest discover -s tests -v
```
