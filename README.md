# AI Job Agent – Dice Scraper

This project is a small Python tool that takes one or more Dice.com job URLs, opens each page with Playwright, extracts key job details, and saves them to a `jobs.csv` file.

## Features

- Takes multiple job URLs as input (comma‑separated).
- Uses Playwright (async) to open each Dice job page.
- Scrapes:
  - Job title
  - Company
  - Location
  - Employment type (e.g. Contract W2, Full Time)
  - Full job description
- Saves all results into `jobs.csv` for easy viewing or further analysis.

## Project structure

- `app/agent/main.py` – entry point; asks for URLs and writes `jobs.csv`.
- `app/agent/tools.py` – Playwright scraping logic and helper functions.
- `app/agent/state.py` – Pydantic `JobDetails` model.

## Requirements

- Python 3.11+ (your virtualenv is under `.venv`).
- Playwright for Python.

Install dependencies inside your virtual environment:

```bash
pip install playwright
playwright install
pydantic
```

## How to run

From the project root:

```bash
cd app/agent
python main.py
```

Then enter Dice job URLs when prompted, separated by commas, for example:

```text
https://www.dice.com/job-detail/..., https://www.dice.com/job-detail/...
```

When the script finishes, check `jobs.csv` in the same folder to see the scraped data.

## Next steps / ideas

- Clean the location field to remove “Posted/Updated” text.
- Handle expired/invalid job links gracefully.
- Extend to support other job boards.