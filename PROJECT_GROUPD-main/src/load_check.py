"""Stage 2 and 3a: read the raw data and check it before anything else happens.

Owner: <name, role 1>.  Reviewer: <name, role 2>.

Write one check for every assumption your cleaning and analysis rely on. A check is a
short question about the data with a True or False answer. run_all.py stops if any
check fails, so a problem is caught at the start instead of appearing in a graph.
EXAMPLE code below: rewrite it for your own data.
"""

import pandas as pd
from src import config


def stop_if_failed(checks: dict[str, bool]) -> None:
    """Stop the pipeline immediately if any validation check fails."""
    failed = [name for name, passed in checks.items() if not passed]
    if failed:
        raise ValueError(f"Data check failed: {', '.join(failed)}")


def check_raw(
    raw_prices: pd.DataFrame,
    raw_premise: pd.DataFrame,
    raw_item: pd.DataFrame,
) -> dict[str, bool]:
    """Run five mandatory True/False checks on raw PriceCatcher datasets."""
    parsed_dates = pd.to_datetime(raw_prices["date"], errors="coerce")

    checks = {
        # 1. Semua kolum wajib wujud
        "required_columns_exist": (
            {"date", "premise_code", "item_code", "price"}.issubset(raw_prices.columns)
            and {"premise_code", "premise_type", "state", "district"}.issubset(raw_premise.columns)
            and {"item_code", "item", "unit", "item_group", "item_category"}.issubset(raw_item.columns)
        ),
        # 2. Data gabungan 3 bulan mempunyai sekurang-kurangnya 500 baris
        "minimum_row_count": len(raw_prices) >= 500,
        # 3. Tiada nilai kosong (NaN) dalam jadual transaksi utama
        "no_nulls_in_main": not raw_prices[["date", "premise_code", "item_code", "price"]].isna().any().any(),
        # 4. Semua harga mentah mesti positif (> 0)
        "all_prices_positive": bool((raw_prices["price"] > 0).all()),
        # 5. Semua tarikh sah dan berada dalam tempoh Jun–Ogos 2026
        "valid_jun_aug_2026_dates": bool(
            parsed_dates.notna().all()
            and (parsed_dates >= "2026-06-01").all()
            and (parsed_dates <= "2026-08-31").all()
        ),
    }
    stop_if_failed(checks)
    return checks