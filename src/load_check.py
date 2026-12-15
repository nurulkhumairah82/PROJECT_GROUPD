"""Stage 2 and 3a: read the raw data and check it before anything else happens.

Owner: Nurul Khumairah Binti Sawlihim (Role 1).
Reviewer: Nur Naajiya Binti Mohd Fauzi (Role 2).

Each check tests an assumption our Kedah staple-price analysis relies on and returns
True or False. run_all.py stops immediately if any check fails.
"""

from pathlib import Path
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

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
    price_cols = set(raw_prices.columns.str.strip().str.lower())
    premise_cols = set(raw_premise.columns.str.strip().str.lower())
    item_cols = set(raw_item.columns.str.strip().str.lower())

    parsed_dates = pd.to_datetime(raw_prices["date"], errors="coerce")
    target_item_codes = set(getattr(config, "TARGET_ITEM_CODES", [1, 131, 266, 904, 1111]))
    target_premises = set(
        getattr(config, "PREMISE_TYPES", ["HYPERMARKET", "SUPERMARKET", "MINI MARKET", "PASAR BASAH"])
    )

    clean_states = raw_premise["state"].fillna("").astype(str).str.strip()
    kedah_premises = (
        raw_premise.loc[clean_states == "Kedah", "premise_type"]
        .dropna()
        .astype(str)
        .str.strip()
        .str.upper()
        .replace({"PASAR RAYA / SUPERMARKET": "SUPERMARKET", "PASAR MINI": "MINI MARKET"})
    )

    checks = {
        # 1. All required columns exist across the 3 raw tables
        "required_columns_exist": (
            {"date", "premise_code", "item_code", "price"}.issubset(price_cols)
            and {"premise_code", "premise", "premise_type", "state", "district"}.issubset(premise_cols)
            and {"item_code", "item", "unit", "item_group", "item_category"}.issubset(item_cols)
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
        # 8. All 4 target retail premise types exist for Kedah
        "kedah_premise_types_present": bool(
            target_premises.issubset(set(kedah_premises))
        ),
    }
    stop_if_failed(checks)
    return checks


if __name__ == "__main__":
    raw_dir = getattr(config, "RAW_DIR", ROOT / "data" / "raw")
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
