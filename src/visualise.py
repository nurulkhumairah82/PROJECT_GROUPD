"""Stage 5: graphs. Each function takes a table and returns a Matplotlib Figure.

Every member owns one graph function: write your name on it. save_figure is shared.
A figure has axis labels and units but no title: the title, which states the finding,
goes on the dashboard card or the graph page, where it can be checked against the numbers.
"""

from pathlib import Path
from src import config

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid", palette="colorblind")

# ## Shared colour setup (colorblind-safe) for group consistency across plots
PALETTE = sns.color_palette("colorblind", 8)


def save_figure(fig: plt.Figure, path: Path, dpi: int = 200) -> Path:
    """Save fig as a PNG (at least 150 dpi), create the folder if needed, and close the figure."""
    if dpi < 150:
        raise ValueError("save figures at 150 dpi or more so they stay sharp")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    return path


# ## -------------------------------------------------------------------------
# ## Graph 1 (owner: Nurul Khumairah - Role 1): Median Price by Premise Type
# ## Input table: outputs/tables/premise_item_summary.csv -> outputs/figures/
# ## -------------------------------------------------------------------------


# ## -------------------------------------------------------------------------
# ## Graph 2 (owner: Nur Naajiya - Role 2): Price Spread by Premise Type
# ## Input table: premise_item_summary / processed data -> outputs/figures/
# ## -------------------------------------------------------------------------
def plot_graph2_staples_boxplot(
    df: pd.DataFrame,
    out_path: str = "outputs/figures/fig_02_staples_boxplot.png",
) -> None:
    """Plot Graph 2: 3-panel boxplot of fresh staple prices across premise types."""
    staple_items = [
        "AYAM BERSIH - STANDARD",
        "TELUR AYAM GRED B",
        "BAYAM HIJAU",
    ]
    sub_all = df[df["item"].isin(staple_items)].copy()
    sub_all["premise_type"] = pd.Categorical(
        sub_all["premise_type"], categories=config.PREMISE_TYPES, ordered=True
    )

    items = [item for item in staple_items if item in sub_all["item"].unique()]
    fig, axes = plt.subplots(1, len(items), figsize=(15, 5.5), sharey=False)

    palette = dict(
        zip(config.PREMISE_TYPES, sns.color_palette("colorblind", len(config.PREMISE_TYPES)))
    )

    for ax, item_name in zip(axes, items):
        sub = sub_all[sub_all["item"] == item_name]
        unit = sub["unit"].iloc[0] if len(sub) > 0 else ""

        sns.boxplot(
            data=sub,
            x="premise_type",
            y="price",
            hue="premise_type",
            palette=palette,
            showfliers=False,
            legend=False,
            ax=ax,
        )
        ax.set_title(f"{item_name}\n({unit})", fontsize=10, fontweight="bold")
        ax.set_xlabel("")
        ax.set_ylabel("Price (RM)" if ax == axes[0] else "")
        ax.tick_params(axis="x", rotation=25)
        ax.grid(axis="y", linestyle="--", alpha=0.4)

    fig.suptitle(
        "Price Distribution & Stability of Fresh Staples by Premise Type (Jun–Aug 2026)",
        fontsize=13,
        fontweight="bold",
        y=1.02,
    )
    fig.text(
        0.5,
        -0.04,
        "Source: KPDN PriceCatcher via OpenDOSM (June–August 2026). Boxes show median and interquartile range (IQR).",
        ha="center",
        fontsize=9,
        color="dimgray",
    )
    plt.tight_layout()
    fig.savefig(out_path, dpi=300, bbox_inches="tight")
    plt.close(fig)


# ## -------------------------------------------------------------------------
# ## Graph 3 (owner: Siti Nurin Saffiyah - Role 3): 3-Month Price Trend (Jun-Aug 2026)
# ## Input table: outputs/tables/weekday_weekend_trend.csv -> outputs/figures/
# ## -------------------------------------------------------------------------


# ## -------------------------------------------------------------------------
# ## Graph 4 (owner: Dayana - Role 4): District Basket Cost Ranking [READY]
# ## Input table: outputs/tables/district_basket_summary.csv
# ## Output file: outputs/figures/district_basket_ranking.png
# ## -------------------------------------------------------------------------
def plot_district_basket_ranking(district_summary: pd.DataFrame) -> plt.Figure:
    """Comparison (owner: Dayana): median 5-item grocery basket cost (RM) across Kedah districts, ranked cheapest to priciest."""
    # ## 1. Sort ascending so cheapest district is highlighted clearly at the bottom/top of ranking
    ranked = district_summary.sort_values("basket_median_rm", ascending=True).reset_index(drop=True)

    # ## 2. Build horizontal bar chart using colorblind-safe palette (no title inside figure)
    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    bar_colours = [PALETTE[2] if idx == 0 else PALETTE[0] for idx in range(len(ranked))]
    bars = ax.barh(
        ranked["district_clean"],
        ranked["basket_median_rm"],
        color=bar_colours,
        edgecolor="white",
    )

    # ## 3. Label axes clearly with units (RM) and leave headroom for direct value labels
    ax.set_xlabel("Median basket cost (RM)")
    ax.set_ylabel("District (Kedah)")
    ax.set_xlim(0, ranked["basket_median_rm"].max() * 1.15)

    for bar, val in zip(bars, ranked["basket_median_rm"]):
        ax.text(
            val + 0.35,
            bar.get_y() + bar.get_height() / 2,
            f"RM {val:.2f}",
            va="center",
            ha="left",
            fontsize=8.5,
        )

    fig.tight_layout()
    return fig


# ## -------------------------------------------------------------------------
# ## Graph 5 (owner: Nurul Najwa - Role 5): District Min-Max Premise Price Gap
# ## Input table: outputs/tables/district_basket_summary.csv -> outputs/figures/
# ## -------------------------------------------------------------------------