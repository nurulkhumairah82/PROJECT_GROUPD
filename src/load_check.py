"""Stage 2 and 3a: read the raw data and check it before anything else happens.

Owner: Nurul Khumairah Binti Sawlihim (Role 1).
Reviewer: Nur Naajiya Binti Mohd Fauzi (Role 2).

Each check tests an assumption our Kedah staple-price analysis relies on and returns
True or False. run_all.py stops immediately if any check fails.
"""

from pathlib import Path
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
    """Run mandatory True/False checks on raw PriceCatcher datasets."""
    parsed_dates = pd.to_datetime(raw_prices["date"], errors="coerce")
    target_item_codes = {1, 1111, 904, 266, 131}
    clean_states = raw_premise["state"].dropna().astype(str).str.strip()

    checks = {
        # 1. All required columns exist across the 3 tables
        "required_columns_exist": (
            {"date", "premise_code", "item_code", "price"}.issubset(raw_prices.columns)
            and {"premise_code", "premise_type", "state", "district"}.issubset(raw_premise.columns)
            and {"item_code", "item", "unit", "item_group", "item_category"}.issubset(raw_item.columns)
        ),
        # 2. Combined 3-month dataset has at least 500 rows
        "minimum_row_count": len(raw_prices) >= 500,
        # 3. No missing (NaN) values in the main price table
        "no_nulls_in_main": not raw_prices[["date", "premise_code", "item_code", "price"]].isna().any().any(),
        # 4. All raw prices are strictly positive (> RM 0.00)
        "all_prices_positive": bool((raw_prices["price"] > 0).all()),
        # 5. All dates are valid and fall within June-August 2026
        "valid_jun_aug_2026_dates": bool(
            parsed_dates.notna().all()
            and (parsed_dates >= "2026-06-01").all()
            and (parsed_dates <= "2026-08-31").all()
        ),
        # 6. Lookup tables have unique primary keys so merges cannot duplicate rows
        "unique_lookup_keys": bool(
            raw_premise["premise_code"].is_unique and raw_item["item_code"].is_unique
        ),
        # 7. Kedah and all 5 student staple item codes exist in the lookup tables
        "kedah_and_staple_codes_present": bool(
            "Kedah" in set(clean_states)
            and target_item_codes.issubset(set(raw_item["item_code"].dropna()))
        ),
    }
    stop_if_failed(checks)
    return checks


if __name__ == "__main__":
    raw_dir = getattr(config, "RAW_DIR", Path("data/raw"))
    monthly_files = getattr(
        config,
        "RAW_MONTHLY_FILES",
        [
            raw_dir / "pricecatcher_2026-06.csv",
            raw_dir / "pricecatcher_2026-07.csv",
            raw_dir / "pricecatcher_2026-08.csv",
        ],
    )
    premise_file = getattr(config, "RAW_PREMISE_FILE", raw_dir / "lookup_premise.csv")
    item_file = getattr(config, "RAW_ITEM_FILE", raw_dir / "lookup_item.csv")

    print("Loading raw PriceCatcher CSVs...")
    df_prices = pd.concat([pd.read_csv(f) for f in monthly_files], ignore_index=True)
    df_premise = pd.read_csv(premise_file)
    df_item = pd.read_csv(item_file)

    results = check_raw(df_prices, df_premise, df_item)
    for check_name, passed in results.items():
        print(f"[{'PASS' if passed else 'FAIL'}] {check_name}")
    print(f"All {len(results)} checks passed on {len(df_prices):,} raw rows.")
