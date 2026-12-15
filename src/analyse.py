"""Stage 4: compute summary tables and metrics for the Kedah staple grocery project.

Owner: Siti Nurin Saffiyah Binti Abd Samad (312114, Role 3).
Reviewer: Nur Dayana Anis Binti Azhar (311279, Role 4).
"""

import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src import config

STAPLE_ITEMS = [
    "AYAM BERSIH - STANDARD",
    "TELUR AYAM GRED C",
    "BERAS SUPER CAP RAMBUTAN 5% (IMPORT)",
    "MINYAK MASAK TULEN CAP SERI MURNI",
    "BAWANG KECIL MERAH ROSE IMPORT (INDIA)",
]


def prepare_analysis_df(df: pd.DataFrame) -> pd.DataFrame:
    """Filter to Kedah and the 5 target staple items, and add day-type indicators."""
    out = df.copy()
    out["date"] = pd.to_datetime(out["date"], errors="coerce")
    out["price"] = pd.to_numeric(out["price"], errors="coerce")
    out = out.dropna(subset=["date", "price"])

    out["state_clean"] = out["state"].astype(str).str.strip().str.upper()
    out["item_clean"] = out["item"].astype(str).str.strip().str.upper()
    out["district_clean"] = out["district"].astype(str).str.strip().str.title()

    kedah = out[
        (out["state_clean"] == "KEDAH")
        & (out["item_clean"].isin(STAPLE_ITEMS))
    ].copy()

    # 0 = Monday ... 6 = Sunday; weekend is Saturday (5) and Sunday (6)
    day_num = kedah["date"].dt.dayofweek.to_numpy()
    kedah["is_weekend"] = np.where(day_num >= 5, "Weekend", "Weekday")
    kedah["week_start"] = kedah["date"].dt.to_period("W-MON").dt.start_time
    return kedah


def premise_item_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Compute median price and IQR spread by premise type and staple item (RQ1)."""
    sub = prepare_analysis_df(df)
    grouped = sub.groupby(["premise_type", "item_clean"], observed=True)["price"]

    summary = grouped.agg(
        observations="count",
        median_rm="median",
        q25_rm=lambda s: float(np.percentile(s.to_numpy(dtype=float), 25)),
        q75_rm=lambda s: float(np.percentile(s.to_numpy(dtype=float), 75)),
    ).reset_index()

    summary["iqr_rm"] = np.round(summary["q75_rm"] - summary["q25_rm"], 2)
    summary["median_rm"] = np.round(summary["median_rm"], 2)
    summary["q25_rm"] = np.round(summary["q25_rm"], 2)
    summary["q75_rm"] = np.round(summary["q75_rm"], 2)
    return summary.sort_values(["item_clean", "median_rm"]).reset_index(drop=True)


def weekday_weekend_trend(df: pd.DataFrame) -> pd.DataFrame:
    """Compute weekly median price and week-over-week change for Weekday vs Weekend (RQ1)."""
    sub = prepare_analysis_df(df)
    trend = (
        sub.groupby(["week_start", "is_weekend", "item_clean"], observed=True)["price"]
        .median()
        .reset_index(name="median_price_rm")
        .sort_values(["item_clean", "is_weekend", "week_start"])
    )

    parts = []
    for (_, _), grp in trend.groupby(["item_clean", "is_weekend"], observed=True):
        arr = grp["median_price_rm"].to_numpy(dtype=float)
        diffs = np.concatenate(([0.0], np.diff(arr)))
        g = grp.copy()
        g["wow_change_rm"] = np.round(diffs, 2)
        parts.append(g)

    out = pd.concat(parts, ignore_index=True)
    out["median_price_rm"] = np.round(out["median_price_rm"], 2)
    return out


def district_basket_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Compute median 5-item basket cost and within-district store price gap by district (RQ2)."""
    sub = prepare_analysis_df(df)

    item_med = (
        sub.groupby(["district_clean", "item_clean"], observed=True)["price"]
        .median()
        .reset_index(name="item_median_rm")
    )
    basket = (
        item_med.groupby("district_clean", observed=True)["item_median_rm"]
        .agg(
            items_covered="count",
            basket_median_rm="sum",
        )
        .reset_index()
    )

    store_item = (
        sub.groupby(["district_clean", "premise_code", "item_clean"], observed=True)["price"]
        .median()
        .reset_index(name="store_item_median_rm")
    )
    store_basket = (
        store_item.groupby(["district_clean", "premise_code"], observed=True)["store_item_median_rm"]
        .sum()
        .reset_index(name="store_basket_rm")
    )
    gap = (
        store_basket.groupby("district_clean", observed=True)["store_basket_rm"]
        .agg(
            min_store_basket_rm="min",
            max_store_basket_rm="max",
            active_premises="count",
        )
        .reset_index()
    )
    gap["price_gap_rm"] = np.round(gap["max_store_basket_rm"] - gap["min_store_basket_rm"], 2)

    result = basket.merge(gap, on="district_clean", how="left")
    result["basket_median_rm"] = np.round(result["basket_median_rm"], 2)
    result["min_store_basket_rm"] = np.round(result["min_store_basket_rm"], 2)
    result["max_store_basket_rm"] = np.round(result["max_store_basket_rm"], 2)
    return result.sort_values("basket_median_rm", ascending=True).reset_index(drop=True)


def headline_metrics(df: pd.DataFrame) -> dict:
    """Return key summary numbers as formatted strings for the product page."""
    sub = prepare_analysis_df(df)
    prem_tbl = premise_item_summary(df)
    dist_tbl = district_basket_summary(df)

    cheapest_prem = prem_tbl.sort_values("median_rm").iloc[0] if len(prem_tbl) else None
    cheapest_dist = dist_tbl.sort_values("basket_median_rm").iloc[0] if len(dist_tbl) else None
    widest_gap_dist = dist_tbl.sort_values("price_gap_rm", ascending=False).iloc[0] if len(dist_tbl) else None

    return {
        "kedah_records": f"{len(sub):,}",
        "date_range": f"{sub['date'].min():%d %b %Y} – {sub['date'].max():%d %b %Y}" if len(sub) else "N/A",
        "lowest_item_median": (
            f"RM {cheapest_prem['median_rm']:.2f} ({cheapest_prem['premise_type']})"
            if cheapest_prem is not None else "N/A"
        ),
        "cheapest_district": (
            f"{cheapest_dist['district_clean']} (RM {cheapest_dist['basket_median_rm']:.2f})"
            if cheapest_dist is not None else "N/A"
        ),
        "widest_gap_district": (
            f"{widest_gap_dist['district_clean']} (RM {widest_gap_dist['price_gap_rm']:.2f})"
            if widest_gap_dist is not None else "N/A"
        ),
    }


def save_outputs(df: pd.DataFrame, tables_dir: Path = config.TABLES_DIR) -> dict[str, pd.DataFrame]:
    """Run all analysis tables and save them to outputs/tables/."""
    tables_dir = Path(tables_dir)
    tables_dir.mkdir(parents=True, exist_ok=True)
    t_prem = premise_item_summary(df)
    t_trend = weekday_weekend_trend(df)
    t_dist = district_basket_summary(df)
    metrics = headline_metrics(df)

    t_prem.to_csv(tables_dir / "premise_item_summary.csv", index=False)
    t_trend.to_csv(tables_dir / "weekday_weekend_trend.csv", index=False)
    t_dist.to_csv(tables_dir / "district_basket_summary.csv", index=False)
    (tables_dir / "headline.json").write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf-8")

    return {
        "premise_item_summary": t_prem,
        "weekday_weekend_trend": t_trend,
        "district_basket_summary": t_dist,
    }


if __name__ == "__main__":
    from src import clean

    df_clean = clean.read_processed()
    save_outputs(df_clean)
    print(f"Saved all analysis tables and headline.json to {config.TABLES_DIR}")
