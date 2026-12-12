"""Paths and settings shared by every module.

Keep the folder paths as they are. Change the settings under "Your project" for your data.
Everything marked EXAMPLE belongs to the fuel-price example and should be replaced.
"""

from pathlib import Path

# Folders (relative to the project folder, so the project runs on any computer)
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
TABLES_DIR = ROOT / "outputs" / "tables"
FIGURES_DIR = ROOT / "outputs" / "figures"
PRODUCT_DIR = ROOT / "product"


PRODUCT = "dashboard.qmd"  # "dashboard.qmd" (Option A) or "graphs.qmd" (Option B); delete the other file

#Raw input files inside data/raw
RAW_MONTHLY_FILES = [
    RAW_DIR / "pricecatcher_2026-06.csv",
    RAW_DIR / "pricecatcher_2026-07.csv",
    RAW_DIR / "pricecatcher_2026-08.csv",
]
RAW_PREMISE_FILE = RAW_DIR / "lookup_premise.csv"
RAW_ITEM_FILE = RAW_DIR / "lookup_item.csv"

PROCESSED_FILE = PROCESSED_DIR / "clean_prices.csv"

#Project settings
PREMISE_TYPES = [
    "HYPERMARKET",
    "SUPERMARKET",
    "MINI MARKET",
    "PASAR BASAH",
]

PRICE_BOUNDS_RM = {
    "min": 0.05,
    "max": 5000.0,
}
