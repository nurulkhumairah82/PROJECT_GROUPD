"""Stage 3b: turn the checked raw data into one tidy, analysis-ready table.

Owner: <Naajiya, role 2>.  Reviewer: <Khumairah, role 1>.

Rules for this file:
- start from a copy of the raw DataFrame and never change the raw file;
- write each cleaning decision as code, with a comment saying why, and record it in
  docs/decision_log.md;
- keep a value missing (NaN) when it is unknown. Never replace it with 0.
EXAMPLE code below: rewrite it for your own data.
"""

import pandas as pd
from src import config


def load_raw_monthly() -> pd.DataFrame:
    """Read and concatenate the June, July, and August 2026 raw CSV files."""
    frames = [pd.read_csv(path) for path in config.RAW_MONTHLY_FILES]
    combined = pd.concat(frames, ignore_index=True)
    if len(combined) != sum(len(f) for f in frames):
        raise ValueError("Row count mismatch after concatenating monthly files.")
    return combined


def clean(
    raw_prices: pd.DataFrame,
    raw_premise: pd.DataFrame,
    raw_item: pd.DataFrame,
) -> pd.DataFrame:
    """Clean lookup tables, standardize premise types, merge, and return tidy data."""
    df = raw_prices.copy()
    prem = raw_premise.copy()
    item = raw_item.copy()

    # 1. Text tidying (Week 10: String methods)
    df.columns = df.columns.str.strip().str.lower()
    prem.columns = prem.columns.str.strip().str.lower()
    item.columns = item.columns.str.strip().str.lower()

    for col in ["premise", "premise_type", "state", "district"]:
        prem[col] = prem[col].astype(str).str.strip()
    for col in ["item", "unit", "item_group", "item_category"]:
        item[col] = item[col].astype(str).str.strip()

    # Selaraskan label premise_type dengan config.PREMISE_TYPES
    prem["premise_type"] = prem["premise_type"].str.upper().replace({
        "PASAR RAYA / SUPERMARKET": "SUPERMARKET",
        "PASAR MINI": "MINI MARKET",
    })

    # 2. Buang baris sentinel (-1) daripada jadual lookup
    prem = prem[prem["premise_code"] != -1].copy()
    item = item[item["item_code"] != -1].copy()

    # 3. Tapis awal premis & item sebelum merge supaya lebih laju untuk 3 bulan data
    prem_filtered = prem[prem["premise_type"].isin(config.PREMISE_TYPES)].copy()
    item_filtered = item[item["item_group"] == "BARANGAN SEGAR"].copy()

    # 4. Merge (inner join untuk kekalkan hanya barangan segar di 4 jenis premis pilihan)
    merged = df.merge(prem_filtered, on="premise_code", how="inner").merge(
        item_filtered, on="item_code", how="inner"
    )
    if len(merged) == 0:
        raise ValueError("Merge produced 0 rows; check premise_type or item_group filters.")

    # 5. Buang duplikasi transaksi jika ada
    merged = merged.drop_duplicates(subset=["date", "premise_code", "item_code"]).copy()

    # 5b. Buang harga di luar julat munasabah PRICE_BOUNDS_RM (RM 0.05 – RM 5000.00)
    merged = merged[
        (merged["price"] >= config.PRICE_BOUNDS_RM["min"])
        & (merged["price"] <= config.PRICE_BOUNDS_RM["max"])
    ].copy()

    # 6. Tukar format tarikh, bulan, dan kategori bertertib (Week 7: Categorical)
    merged["date"] = pd.to_datetime(merged["date"], format="%Y-%m-%d")
    merged["month"] = merged["date"].dt.to_period("M").astype(str)
    merged["premise_type"] = pd.Categorical(
        merged["premise_type"], categories=config.PREMISE_TYPES, ordered=True
    )

    cols = [
        "date",
        "month",
        "state",
        "district",
        "premise_code",
        "premise",
        "premise_type",
        "item_code",
        "item",
        "unit",
        "item_category",
        "price",
    ]
    return merged[cols].sort_values(["premise_type", "date", "state"]).reset_index(drop=True)


def read_processed(path=config.PROCESSED_FILE) -> pd.DataFrame:
    """Read the processed CSV back with the same types that clean() produced."""
    df = pd.read_csv(path, parse_dates=["date"])
    df["premise_type"] = pd.Categorical(
        df["premise_type"], categories=config.PREMISE_TYPES, ordered=True
    )
    return df
