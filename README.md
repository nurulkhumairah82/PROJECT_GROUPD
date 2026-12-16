# Grocery Savings Mission: Comparing Staple Food Prices for University Student

**Team:** Group D (STISK2023 — member names, matric numbers, and roles are in `docs/proposal.md`)  
**For:** University students in Kedah planning a monthly grocery budget  
**Questions:**
1. **Premise type & timing (RQ1):** From June to August 2026 in Kedah, which retail premise type (Hypermarket, Pasar Raya / Supermarket, Pasar Mini, and Pasar Basah for fresh produce) offers the lowest median price and the most stable 3-month daily/weekly price trend (weekdays vs. weekends) for five student staple items (Ayam Bersih - Standard 1kg, Telur Ayam Gred C 30 biji, Beras Super Cap Rambutan 10kg, Minyak Masak Tulen Cap Seri Murni 5kg, and Bawang Kecil Merah Rose 1kg)?

2. **District & store comparison (RQ2):** Among the 11 districts in Kedah from June to August 2026, which district has the lowest median total basket cost for these five staple items, and which district has the widest price gap between the cheapest and most expensive stores for the same items?

**Product:** Option B, a graph page: `product/graphs.html` (rendered from `product/graphs.qmd`; opens in any browser, no Python needed)

## How to run

From this folder, in a terminal:

```bash
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python run_all.py                    # under a minute; add --no-render to skip Quarto
```

`run_all.py` downloads any missing PriceCatcher files via `fetch_data.py` and verifies their SHA-256 checksums against `data/raw/MANIFEST.json`. It then validates the raw tables (`src/load_check.py`), filters and cleans Kedah's five student staple items (`src/clean.py`), writes summary tables and headline metrics to `outputs/tables/` (`src/analyse.py`), saves five PNG charts to `outputs/figures/` (`src/visualise.py`), and renders `product/graphs.html`. It stops with an error message if any data check fails.

## What is where

```text
fetch_data.py          downloads the 5 raw PriceCatcher CSVs and records them in data/raw/MANIFEST.json
run_all.py             runs every stage in order from raw data to product/graphs.html
src/config.py          project paths, premise types, price bounds, and product filename
src/load_check.py      validates raw PriceCatcher tables and halts if any check fails
src/clean.py           filters to Kedah and 5 staples, merges lookups, and writes kedah_clean_prices.csv
src/analyse.py         computes premise, weekday/weekend, and district basket tables + headline.json
src/visualise.py       one plotting function per group member plus shared save_figure()
product/graphs.qmd     Quarto source document generating the 5-chart narrative report
product/graphs.html    self-contained HTML report built by run_all.py
data/raw/              raw KPDN CSV files exactly as downloaded (never edited)
data/processed/        cleaned Kedah dataset (kedah_clean_prices.csv), written by run_all.py
outputs/               summary tables (CSV, JSON) in outputs/tables/ and charts (PNG) in outputs/figures/
docs/                  proposal, data card, team contract, decision log, peer run, and checklists
```

## Data

| File | Source | Licence | Downloaded |
|---|---|---|---|
| `data/raw/pricecatcher_2026-06.csv`  |  PriceCatcher (June 2026), KPDN, [data.gov.my](https://data.gov.my/data-catalogue/pricecatcher) | CC BY 4.0  | See `data/raw/MANIFEST.json`  |
| `data/raw/pricecatcher_2026-07.csv`  | PriceCatcher (July 2026), KPDN, [data.gov.my](https://data.gov.my/data-catalogue/pricecatcher)  | CC BY 4.0  | See `data/raw/MANIFEST.json`  |
| `data/raw/pricecatcher_2026-08.csv`  | PriceCatcher (August 2026), KPDN, [data.gov.my](https://data.gov.my/data-catalogue/pricecatcher)  | CC BY 4.0  | See `data/raw/MANIFEST.json`  |
| `data/raw/lookup_premise.csv`  | PriceCatcher Master Premise Lookup , KPDN, [data.gov.my](https://data.gov.my/data-catalogue/pricecatcher)  | CC BY 4.0  | See `data/raw/MANIFEST.json`  |
| `data/raw/lookup_item.csv`  |PriceCatcher Master Item Lookup , KPDN, [data.gov.my](https://data.gov.my/data-catalogue/pricecatcher)   | CC BY 4.0  | See `data/raw/MANIFEST.json`  |

> **Note on large raw files:** The three monthly nationwide PriceCatcher CSVs (`pricecatcher_2026-06.csv`, `pricecatcher_2026-07.csv`, and `pricecatcher_2026-08.csv`) are too large to store on GitHub (>100 MB each) and are ignored via `.gitignore`. Running `python run_all.py` (or `python fetch_data.py`) automatically downloads them from `data.gov.my` into `data/raw/` and verifies their SHA-256 checksums against `data/raw/MANIFEST.json`.

Full variable definitions, cleaning rules, and dataset limitations are documented in `docs/data_card.md`.

## Technical checklist: where our code does each item

Keep this table up to date: at the presentation the lecturer picks two or three rows and asks you to show them.

| Course week | Item | Where (file and function) |
|---|---|---|
| 2  | Functions with docstrings  |  Every module in `src/` (`load_check.py`, `clean.py`, `analyse.py`, `visualise.py`), `fetch_data.py`, `and run_all.py` |
| 3-4  | NumPy calculation  | `src/analyse.py`, `prepare_analysis_df` (`np.where`), `premise_item_summary` (`np.percentile`, `np.round`), `weekday_weekend_trend` (`np.diff`, `np.concatenate`) |
| 5  | List or dictionary  | `src/config.py` (`RAW_MONTHLY_FILES`, `PREMISE_TYPES`, `PRICE_BOUNDS_RM`); `src/load_check.py`, `check_raw` (`dict[str, bool]`) |
| 6  | Select, filter, sort; merge, concat or reshape  | `src/clean.py`, `load_raw_monthly` (`pd.concat`), `clean` (`merge`, `drop_duplicates`, `sort_values`); `src/visualise.py`, `plot_premise_item_median` (`pivot`) |
| 7 | Category type or table  |  `src/clean.py`, `clean` & `read_processed` (`pd.Categorical` for `premise_type`); `src/analyse.py`, `premise_item_summary` & `district_basket_summary` (`groupby` summary tables`) |
| 8  | Loop or `if`; checks that stop the pipeline  | `src/analyse.py`, `weekday_weekend_trend` (`for` loop); `src/load_check.py`, `stop_if_failed` (`if not all(...)`); `run_all.py`, `main`  |
| 9  | Read raw, write processed and outputs  | `run_all.py`, `main` (`data/raw/` → `data/processed/kedah_clean_prices.csv` → `outputs/tables/` & `outputs/figures/`) |
| 10 | String methods or regular expression  | `src/clean.py`, `clean` (`str.strip().str.lower()`, `str.upper().replace(...)`); `src/analyse.py`, `prepare_analysis_df` (`str.strip().str.upper()`, `str.title()`) |
| 11 | Descriptive statistics  | `src/analyse.py`, `premise_item_summary` (`median`, `q25`, `q75`, `iqr`), `district_basket_summary` (`min`, `max`, `sum`, `median` |
| 12 | Graphs saved to files  | `src/visualise.py`, `plot_premise_item_median`, `plot_graph2_staples_boxplot`, `plot_three_month_price_trend`, `plot_district_basket_ranking`, `plot_district_premise_price_gap`, and `save_figure` |
| 13 | Quarto document running our code  | product/graphs.qmd |
| 14 | Self-contained HTML built by `run_all.py` | `product/graphs.html` (`embed-resources: true`) |

## Extra packages

- `seaborn` — used in `src/visualise.py` for colorblind-safe palettes and multi-panel boxplots (also listed in `requirements.txt`)

