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
def plot_premise_item_median(premise_summary: pd.DataFrame) -> plt.Figure:
    """Comparison (owner: Nurul Khumairah): median price (RM) of 5 student staples across Kedah retail premise types."""
    df = premise_summary.copy()
    df["premise_type"] = df["premise_type"].astype(str).str.strip().str.upper()

    # Detect median column name from analyse.py output
    med_col = next(
        (c for c in ["median_rm", "median_price_rm", "median_price", "median"] if c in df.columns),
        None,
    )
    if med_col is None:
        raise ValueError(f"Expected a median price column in premise_summary, got: {list(df.columns)}")

    premise_order = list(
        getattr(config, "PREMISE_TYPES", ["PASAR BASAH", "MINI MARKET", "SUPERMARKET", "HYPERMARKET"])
    )
    premise_labels = {
        "PASAR BASAH": "Pasar Basah",
        "MINI MARKET": "Mini Market",
        "SUPERMARKET": "Supermarket",
        "HYPERMARKET": "Hypermarket",
    }

    # 1. Order items from lowest to highest overall median price and format X-axis labels cleanly
    item_col = "item_clean" if "item_clean" in df.columns else "item"
    item_order = (
        df.groupby(item_col, observed=False)[med_col]
        .median()
        .sort_values(ascending=True)
        .index.tolist()
    )
    x_labels = [str(lbl).replace(" (", "\n(") for lbl in item_order]

    pivot = (
        df.pivot(index=item_col, columns="premise_type", values=med_col)
        .reindex(index=item_order, columns=premise_order)
    )

    # 2. Build grouped bar chart using shared colorblind-safe PALETTE (no title inside figure)
    fig, ax = plt.subplots(figsize=(10.5, 5.4))
    x = np.arange(len(item_order))
    group_width = 0.78
    bar_width = group_width / len(premise_order)

    for idx, p_type in enumerate(premise_order):
        offsets = x - (group_width / 2) + (idx + 0.5) * bar_width
        vals = pivot[p_type].to_numpy(dtype=float)

        bars = ax.bar(
            offsets,
            vals,
            width=bar_width * 0.92,
            label=premise_labels.get(p_type, p_type.title()),
            color=PALETTE[idx],
            edgecolor="white",
            linewidth=0.7,
        )

        # Direct RM value labels above populated bars
        for bar, val in zip(bars, vals):
            if np.isfinite(val):
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    val + 0.35,
                    f"RM {val:.2f}",
                    ha="center",
                    va="bottom",
                    fontsize=7.5,
                    fontweight="bold",
                    color="#1E293B",
                    rotation=90 if val < 12 else 0,
                )

    # 3. Label axes clearly with units (RM) and leave headroom for rotated value labels
    ax.set_xticks(x)
    ax.set_xticklabels(x_labels, fontsize=9)
    ax.set_xlabel("Student staple item (unit)")
    ax.set_ylabel("Median retail price (RM)")
    ax.set_ylim(0, np.nanmax(pivot.to_numpy(dtype=float)) * 1.22)
    ax.legend(title="Premise type", frameon=True, loc="upper left", ncol=2)

    fig.tight_layout()
    return fig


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
# ## Input table: outputs/tables/weekday_weekend_trend.csv
# ## Output file: outputs/figures/three_month_price_trend.png
# ## -------------------------------------------------------------------------
def plot_three_month_price_trend(trend_df: pd.DataFrame) -> plt.Figure:
    """Trend (owner: Siti Nurin Saffiyah): weekly median basket cost (RM) comparing Weekday vs Weekend from Jun to Aug 2026."""
    # ## 1. Convert week_start to datetime and sum weekly median item prices by Weekday vs Weekend
    df = trend_df.copy()
    df["week_start"] = pd.to_datetime(df["week_start"])
    weekly_basket = (
        df.groupby(["week_start", "is_weekend"], as_index=False)["median_price_rm"]
        .sum()
        .sort_values("week_start")
    )

    # ## 2. Plot line chart with markers using colorblind-safe palette (no title inside figure)
    fig, ax = plt.subplots(figsize=(9.0, 4.8))
    style_map = {
        "Weekday": {"color": PALETTE[0], "marker": "o", "linestyle": "-"},
        "Weekend": {"color": PALETTE[1], "marker": "s", "linestyle": "--"},
    }

    for day_type in ["Weekday", "Weekend"]:
        subset = weekly_basket[weekly_basket["is_weekend"] == day_type]
        if not subset.empty:
            cfg = style_map[day_type]
            ax.plot(
                subset["week_start"],
                subset["median_price_rm"],
                label=day_type,
                color=cfg["color"],
                marker=cfg["marker"],
                linestyle=cfg["linestyle"],
                linewidth=2.0,
                markersize=5.5,
            )

    # ## 3. Format axes clearly with units (RM) and clean date ticks
    ax.set_xlabel("Week starting (Jun–Aug 2026)")
    ax.set_ylabel("Total median basket cost (RM)")
    ax.legend(title="Day type", frameon=True)
    fig.autofmt_xdate(rotation=30)
    fig.tight_layout()
    return fig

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
# ## Input table: outputs/tables/district_basket_summary.csv
# ## Output file: outputs/figures/district_premise_price_gap.png
# ## -------------------------------------------------------------------------
def plot_district_price_gap(district_summary: pd.DataFrame) -> plt.Figure:
    """Comparison / Relationship (owner: Nurul Najwa): cheapest vs. most expensive store basket price gap (RM) across Kedah districts."""
    # ## 1. Sort by price gap ascending so the widest gap appears prominently at the top
    ranked = district_summary.sort_values("price_gap_rm", ascending=True).reset_index(drop=True)

    # ## 2. Build Dumbbell Chart using shared colorblind-safe PALETTE (no title inside figure)
    fig, ax = plt.subplots(figsize=(9.0, 5.2))
    y_pos = np.arange(len(ranked))

    # Draw horizontal range line connecting cheapest store to most expensive store
    ax.hlines(
        y=y_pos,
        xmin=ranked["min_store_basket_rm"],
        xmax=ranked["max_store_basket_rm"],
        color="#7F8C8D",
        linewidth=2.2,
        zorder=1,
    )

    # Plot Cheapest Premise (Min) & Most Expensive Premise (Max) points
    ax.scatter(
        ranked["min_store_basket_rm"],
        y_pos,
        color=PALETTE[2],  # Bluish-green (colorblind-safe)
        s=75,
        label="Cheapest premise (Min)",
        zorder=2,
    )
    ax.scatter(
        ranked["max_store_basket_rm"],
        y_pos,
        color=PALETTE[3],  # Vermilion/Red-orange (colorblind-safe)
        s=75,
        label="Most expensive premise (Max)",
        zorder=2,
    )

    # ## 3. Add direct RM labels for min, max, and the savings gap
    x_min_all = ranked["min_store_basket_rm"].min()
    x_max_all = ranked["max_store_basket_rm"].max()
    x_span = x_max_all - x_min_all

    for idx, row in ranked.iterrows():
        min_val = row["min_store_basket_rm"]
        max_val = row["max_store_basket_rm"]
        gap_val = row["price_gap_rm"]

        # Label left of cheapest point
        ax.text(
            min_val - (x_span * 0.025),
            idx,
            f"RM {min_val:.2f}",
            va="center",
            ha="right",
            fontsize=8,
            color="#1E293B",
        )
        # Label right of most expensive point
        ax.text(
            max_val + (x_span * 0.025),
            idx,
            f"RM {max_val:.2f}",
            va="center",
            ha="left",
            fontsize=8,
            color="#1E293B",
        )
        # Label gap above the midpoint of each connecting line
        mid_x = (min_val + max_val) / 2
        ax.text(
            mid_x,
            idx + 0.18,
            f"Gap: RM {gap_val:.2f}",
            va="bottom",
            ha="center",
            fontsize=7.5,
            fontweight="bold",
            color="#334155",
        )

    # ## 4. Format axes, limits, and legend cleanly
    ax.set_yticks(y_pos)
    ax.set_yticklabels(ranked["district_clean"])
    ax.set_xlabel("Total 5-item grocery basket cost (RM)")
    ax.set_ylabel("District (Kedah)")
    ax.set_xlim(x_min_all - (x_span * 0.22), x_max_all + (x_span * 0.22))
    ax.set_ylim(-0.6, len(ranked) - 0.3)
    ax.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    return fig

if __name__ == "__main__":
    # Generate Graph 1 (Nurul Khumairah - Role 1)
    summary_path = Path("outputs/tables/premise_item_summary.csv")
    premise_summary = pd.read_csv(summary_path)

    fig1 = plot_premise_item_median(premise_summary)
    out1 = save_figure(fig1, Path("outputs/figures/premise_item_median.png"), dpi=200)
    print(f"Saved Graph 1 to {out1}\n")
    print(
        premise_summary.pivot(
            index="item_clean",
            columns="premise_type",
            values="median_rm",
        ).round(2)
    )

    # Generate Graph 5 (Nurul Najwa - Role 5) if its summary table exists
    district_path = Path("outputs/tables/district_basket_summary.csv")
    if district_path.exists():
        district_summary = pd.read_csv(district_path)
        fig5 = plot_district_price_gap(district_summary)
        save_figure(fig5, Path("outputs/figures/district_premise_price_gap.png"), dpi=200)
