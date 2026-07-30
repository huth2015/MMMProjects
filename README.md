# MMM Practice

Marketing mix modeling practice project: PySpark for data wrangling,
PyMC-Marketing for primary modeling, Robyn (R) for cross-validation
of results against a second framework.

## Structure
- `src/etl/` — PySpark jobs, raw -> weekly panel parquet
- `src/modeling/` — Python MMM (PyMC-Marketing)
- `r/` — Robyn replication
- `data/raw/` — untouched source data (gitignored)
- `data/processed/` — pipeline outputs (gitignored)

## Setup
```bash
python -m venv .venv
source .venv/Scripts/activate   # Git Bash on Windows
pip install -r requirements.txt
```

## Status
- [ ] Data simulator with known ground truth
- [ ] PySpark ETL to weekly panel
- [ ] PyMC-Marketing model + recovery check
- [ ] Robyn replication
- [ ] Comparison writeup
