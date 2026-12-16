# Contribution statement: Nur Dayana Anis Binti Azhar (311279)

**Role:** Role 4 (Graphs Lead)  **My graph or panel:** Baling offers the lowest complete 5-item grocery basket cost across Kedah

## What I built

I built `plot_district_basket_ranking()` in `src/visualise.py` to generate Graph 4 (`outputs/figures/district_basket_ranking.png`) from `outputs/tables/district_basket_summary.csv`, ranking all 11 Kedah districts by median grocery basket cost. In `product/graphs.qmd`, I implemented the dynamic Python prose variables (`cheapest_dist`, `second_dist`, `priciest_dist`, `dist_diff_rm`, and `partial_note`), configured the `#fig-district-ranking` Quarto chunk with `fig-cap` and `fig-alt`, and completed the quality audit across all five figures in `docs/graph_checklist.md`.

## My graph or panel

My panel answers Research Question `2 (Research Question 2 focuses on district-level grocery basket cost comparisons across Kedah)` by comparing `median retail grocery basket costs (RM)` across all `11 districts in Kedah for the five student staple items (June–August 2026)`. I chose a `horizontal ranked bar chart` (`ax.barh`) because it keeps all 11 district names horizontal and legible while making exact bar-length comparisons effortless, rejecting a `pie chart` (which obscures small `RM` differences) and a `vertical column chart` (where long district names overlap along the x-axis). The chart shows **among districts with complete 5-item coverage, Baling records the lowest median basket cost at RM 89.09 (followed closely by Kuala Muda at RM 90.22), whereas Langkawi is the most expensive at RM 100.50—a difference of RM 11.41 per basket. Pokok Sena appears lower at RM 57.10 (highlighted in green) because only 4 of the 5 staple items had recorded observations there**.

## What I reviewed

I reviewed all five project figures in `src/visualise.py` and `outputs/figures/` (`premise_item_median.png`, `fig_02_staples_boxplot.png`, `three_month_price_trend.png`, `district_basket_ranking.png`, and `district_premise_price_gap.png`) against `docs/graph_checklist.md` at normal zoom. During visual inspection, I caught that Graph 1 (`premise_item_median.png`) had horizontal price labels colliding above tall bars (`RM 30.90` and `RM 34.90`) and long single-line KPDN item names overlapping on the x-axis. Updating `plot_premise_item_median()` to rotate all bar value labels vertically (`rotation=90`) and wrap item names with `textwrap.fill(..., width=18)` resolved every text collision.

## A decision I can defend

I highlighted Pokok Sena (`RM 57.10`, covering 4 of 5 staples) in a separate colorblind-safe green (`PALETTE[2]`) from the blue (`PALETTE[0]`) used for the 10 complete 5-item districts, paired with an explicit explanatory note in `product/graphs.qmd`. Unlike silently dropping Pokok Sena or colouring all 11 bars identically (which would falsely imply Pokok Sena is RM 31.99 cheaper than Baling), this preserves full 11-district coverage while preventing misleading comparisons. A limitation is that viewers skimming only the standalone PNG without reading the caption or prose must infer why the green bar is shorter, as the bar label displays only `RM 57.10` rather than the `4/5 items` count.
