"""Stage 5: graphs. Each function takes a table and returns a Matplotlib Figure.

Every member owns one graph function: write your name on it. save_figure is shared.
A figure has axis labels and units but no title: the title, which states the finding,
goes on the dashboard card or the graph page, where it can be checked against the numbers.
"""

from pathlib import Path
import textwrap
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
    """Comparison (owner: Nurul Khumairah): median price (RM) of student staples across Kedah retail premise types."""
    df = premise_summary.copy()
    df["premise_type"] = df["premise_type"].astype(str).str.strip().str.upper()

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

    item_col = "item_clean" if "item_clean" in df.columns else "item"
    item_order = (
        df.groupby(item_col, observed=False)[med_col]
        .median()
        .sort_values(ascending=True)
        .index.tolist()
    )
    x_labels = [textwrap.fill(str(lbl), width=18) for lbl in item_order]

    pivot = (
        df.pivot(index=item_col, columns="premise_type", values=med_col)
        .reindex(index=item_order, columns=premise_order)
    )

    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    x = np.arange(len(item_order))
    group_width = 0.78
    bar_width = group_width / len(premise_order)

    for idx, p_type in enumerate(premise_order):
        offsets = x - (group_width / 2) + (idx + 0.5) * bar_width
        vals = pivot[p_type].to_numpy(dtype=float)

        bars = ax.bar(
            offsets,
            vals,
            width=bar_width * 0.90,
            label=premise_labels.get(p_type, p_type.title()),
            color=PALETTE[idx],
            edgecolor="white",
            linewidth=0.7,
        )

        for bar, val in zip(bars, vals):
            if np.isfinite(val):
                ax.text(
                    bar.get_x() + bar.get_width() / 2,
                    val + 0.5,
                    f"RM {val:.2f}",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                    fontweight="bold",
                    color="#1E293B",
                    rotation=90,
                )

    ax.set_xticks(x)
    ax.set_xticklabels(x_labels, fontsize=8.5)
    ax.set_xlabel("Student staple item (unit)", labelpad=8)
    ax.set_ylabel("Median retail price (RM)")
    ax.set_ylim(0, np.nanmax(pivot.to_numpy(dtype=float)) * 1.28)
    ax.legend(title="Premise type", frameon=True, loc="upper left", ncol=2)

    fig.tight_layout()
    return fig


# ## -------------------------------------------------------------------------
# ## Graph 2 (owner: Nur Naajiya - Role 2): Price Spread by Premise Type
# ## Input table: data/processed/clean_prices.csv -> outputs/figures/
# ## -------------------------------------------------------------------------
def plot_graph2_staples_boxplot(df: pd.DataFrame) -> plt.Figure:
    """Distribution (owner: Nur Naajiya): boxplot of staple prices across premise types (no title inside figure)."""
    item_col = "item_clean" if "item_clean" in df.columns else "item"

    target_items = [
        "AYAM BERSIH - STANDARD",
        "TELUR AYAM GRED C",
        "BAWANG KECIL MERAH ROSE",
    ]
    available_items = [
        item for item in target_items if item in df[item_col].dropna().unique()
    ]
    if not available_items:
        available_items = sorted(df[item_col].dropna().unique().tolist())[:2]

    sub_all = df[df[item_col].isin(available_items)].copy()
    sub_all["premise_type"] = pd.Categorical(
        sub_all["premise_type"], categories=config.PREMISE_TYPES, ordered=True
    )

    n_panels = max(1, len(available_items))
    fig, axes = plt.subplots(1, n_panels, figsize=(5.5 * n_panels, 5.0), sharey=False)
    if n_panels == 1:
        axes = [axes]

    palette = dict(
        zip(config.PREMISE_TYPES, sns.color_palette("colorblind", len(config.PREMISE_TYPES)))
    )

    for ax, item_name in zip(axes, available_items):
        sub = sub_all[sub_all[item_col] == item_name]
        unit = sub["unit"].iloc[0] if ("unit" in sub.columns and len(sub) > 0) else ""
        clean_name = " ".join(str(item_name).split())
        clean_unit = " ".join(str(unit).split())
        x_label = f"{clean_name} ({clean_unit})" if clean_unit else clean_name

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
        ax.set_xlabel(x_label, fontsize=9.5, fontweight="bold")
        ax.set_ylabel("Retail price (RM)" if ax == axes[0] else "")
        ax.tick_params(axis="x", rotation=25)
        ax.grid(axis="y", linestyle="--", alpha=0.4)

    fig.tight_layout()
    return fig


# ## -------------------------------------------------------------------------
# ## Graph 3 (owner: Siti Nurin Saffiyah - Role 3): 3-Month Price Trend (Jun-Aug 2026)
# ## Input table: outputs/tables/weekday_weekend_trend.csv
# ## Output file: outputs/figures/three_month_price_trend.png
# ## -------------------------------------------------------------------------
def plot_three_month_price_trend(trend_df: pd.DataFrame) -> plt.Figure:
    """Trend (owner: Siti Nurin Saffiyah): weekly median basket cost (RM) comparing Weekday vs Weekend from Jun to Aug 2026."""
    df = trend_df.copy()
    df["week_start"] = pd.to_datetime(df["week_start"])
    weekly_basket = (
        df.groupby(["week_start", "is_weekend"], as_index=False)["median_price_rm"]
        .sum()
        .sort_values("week_start")
    )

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
    """Comparison (owner: Dayana): median grocery basket cost (RM) across Kedah districts, ranked cheapest to priciest."""
    ranked = district_summary.sort_values("basket_median_rm", ascending=True).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(8.5, 4.8))
    bar_colours = [PALETTE[2] if idx == 0 else PALETTE[0] for idx in range(len(ranked))]
    bars = ax.barh(
        ranked["district_clean"],
        ranked["basket_median_rm"],
        color=bar_colours,
        edgecolor="white",
    )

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
    ranked = district_summary.sort_values("price_gap_rm", ascending=True).reset_index(drop=True)

    fig, ax = plt.subplots(figsize=(9.0, 5.2))
    y_pos = np.arange(len(ranked))

    ax.hlines(
        y=y_pos,
        xmin=ranked["min_store_basket_rm"],
        xmax=ranked["max_store_basket_rm"],
        color="#7F8C8D",
        linewidth=2.2,
        zorder=1,
    )

    ax.scatter(
        ranked["min_store_basket_rm"],
        y_pos,
        color=PALETTE[2],
        s=75,
        label="Cheapest premise (Min)",
        zorder=2,
    )
    ax.scatter(
        ranked["max_store_basket_rm"],
        y_pos,
        color=PALETTE[3],
        s=75,
        label="Most expensive premise (Max)",
        zorder=2,
    )

    x_min_all = ranked["min_store_basket_rm"].min()
    x_max_all = ranked["max_store_basket_rm"].max()
    x_span = x_max_all - x_min_all

    for idx, row in ranked.iterrows():
        min_val = row["min_store_basket_rm"]
        max_val = row["max_store_basket_rm"]
        gap_val = row["price_gap_rm"]

        ax.text(
            min_val - (x_span * 0.025),
            idx,
            f"RM {min_val:.2f}",
            va="center",
            ha="right",
            fontsize=8,
            color="#1E293B",
        )
        ax.text(
            max_val + (x_span * 0.025),
            idx,
            f"RM {max_val:.2f}",
            va="center",
            ha="left",
            fontsize=8,
            color="#1E293B",
        )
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

    ax.set_yticks(y_pos)
    ax.set_yticklabels(ranked["district_clean"])
    ax.set_xlabel("Store grocery basket cost (RM)")
    ax.set_ylabel("District (Kedah)")
    ax.set_xlim(x_min_all - (x_span * 0.22), x_max_all + (x_span * 0.22))
    ax.set_ylim(-0.6, len(ranked) - 0.3)
    ax.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    return fig


if __name__ == "__main__":
    # Graph 1 (Nurul Khumairah - Role 1)
    summary_path = Path("outputs/tables/premise_item_summary.csv")
    if summary_path.exists():
        premise_summary = pd.read_csv(summary_path)
        fig1 = plot_premise_item_median(premise_summary)
        save_figure(fig1, Path("outputs/figures/premise_item_median.png"), dpi=200)
        print("Saved Graph 1 -> outputs/figures/premise_item_median.png")

    # Graph 2 (Nur Naajiya - Role 2)
    kedah_path = Path("data/processed/kedah_clean_prices.csv")
    if kedah_path.exists():
        df_kedah = pd.read_csv(kedah_path, parse_dates=["date"])
        fig2 = plot_graph2_staples_boxplot(df_kedah)
        save_figure(fig2, Path("outputs/figures/fig_02_staples_boxplot.png"), dpi=200)
        print("Saved Graph 2 -> outputs/figures/fig_02_staples_boxplot.png")

    # Graph 3 (Siti Nurin Saffiyah - Role 3)
    trend_path = Path("outputs/tables/weekday_weekend_trend.csv")
    if trend_path.exists():
        trend_df = pd.read_csv(trend_path)
        fig3 = plot_three_month_price_trend(trend_df)
        save_figure(fig3, Path("outputs/figures/three_month_price_trend.png"), dpi=200)
        print("Saved Graph 3 -> outputs/figures/three_month_price_trend.png")

    # Graph 4 (Dayana - Role 4)
    district_path = Path("outputs/tables/district_basket_summary.csv")
    if district_path.exists():
        district_summary = pd.read_csv(district_path)
        fig4 = plot_district_basket_ranking(district_summary)
        save_figure(fig4, Path("outputs/figures/district_basket_ranking.png"), dpi=200)
        print("Saved Graph 4 -> outputs/figures/district_basket_ranking.png")

        # Graph 5 (Nurul Najwa - Role 5)
        fig5 = plot_district_price_gap(district_summary)
        save_figure(fig5, Path("outputs/figures/district_premise_price_gap.png"), dpi=200)
        print("Saved Graph 5 -> outputs/figures/district_premise_price_gap.png")
