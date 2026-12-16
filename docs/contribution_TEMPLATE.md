# Contribution statement: Nurul Khumairah Binti Sawlihim (311397)

**Role:** Role 1 (Data Ingestion & Validation)  **My graph or panel:** Median Price of 5 Student Staples by Premise Type

## What I built

I built Stage 2 and Stage 3a in `src/load_check.py`, writing `check_raw()` and `stop_if_failed()` to validate all 5,512,694 raw PriceCatcher rows before cleaning. My functions verify required columns, minimum row counts, positive prices, valid June–August 2026 dates, unique lookup keys, Kedah coverage, and all five student staple item codes. I also built `plot_premise_item_median` in `src/visualise.py`.

## My graph or panel

My panel answers Research Question `1 (Research Question 1 focuses on premise-type price comparisons across Kedah)` by comparing `median retail prices (RM)` across Kedah `retail premise types (Hypermarket, Supermarket, Mini Market, and Pasar Basah) for student staple items`. I chose a `grouped bar chart` because it displays exact `RM` differences clearly, rejecting a `stacked bar chart` and `radar chart` that obscured comparisons. The chart shows **Hypermarket outlets offer the lowest median prices across all four store formats. Recording RM 10.19 for Telur Ayam Gred C versus RM 12.00 at Pasar Basah (a RM 1.81 difference), and RM 8.39 for Ayam Bersih - Standard versus RM 9.80 at Pasar Basah (a RM 1.41 difference)**.

## What I reviewed

I reviewed Role 2's cleaning pipeline in `src/clean.py`. I checked merge cardinality, state filters, and item filters, catching that filtering by `item_group == "BARANGAN SEGAR"` would drop rice and cooking oil. Changing the filter to the five target `item_code` values preserved all 13,568 Kedah rows.

## A decision I can defend

I aligned `raw_premise["state"]` using `.fillna("")` instead of `.dropna()` before boolean indexing so sentinel `-1` lookup rows would not cause an `IndexingError` from unaligned indices. Unlike `.dropna()`, this preserves row alignment cleanly, though a limitation is that genuine missing state entries are silently excluded rather than flagged.

# Contribution statement: `<name>` (`<matric>`)

Copy this file to `contribution_<matric>.md`. 150 to 250 words, written by you alone.

**Role:** `<role>`  **My graph or panel:** `<title>`

## What I built

<!-- Your stage and your graph: the functions you wrote, with file names, and what each does. -->

## My graph or panel

<!-- The question it answers, why you chose this chart type, one alternative you rejected, and what the graph shows (with the number). -->

## What I reviewed

<!-- The teammate's work you reviewed: what you checked, the most important problem you found, and what changed. -->

## A decision I can defend

<!-- One cleaning, analysis or design decision, the alternative, and why yours is better. Include one limitation of your choice. -->

# Contribution statement: Siti Nurin Saffiyah Binti Abd Samad (<312114>)

**Role:** Role 3 (Analysis Lead)  **My graph or panel:** Weekly Grocery Basket Cost Trend (Weekday vs. Weekend)

## What I built

I developed Stage 4 in `src/analyse.py`, implementing `premise_item_summary()`, `weekday_weekend_trend()`, `district_basket_summary()`, and `build_headline()` to generate all summary outputs in `outputs/tables/` across 13,568 cleaned Kedah price observations from June to August 2026. I also contributed `plot_three_month_price_trend()` in `src/visualise.py` and the trend section in `product/graphs.qmd`.

## My graph or panel

My panel answers Research Question 1 by tracking weekly median grocery basket costs (RM) across 13 weeks, comparing weekdays (Monday–Friday) against weekends (Saturday–Sunday). I chose a dual-line time-series chart because it highlights temporal stability and weekday–weekend alignment clearly, rejecting a stacked area chart that would distort direct price comparisons. The chart shows weekly basket costs remained stable from June to August 2026, with weekday and weekend averages differing by less than RM 0.50, indicating no weekend price surge for students.

## What I reviewed

I reviewed Role 4's visualisations in `src/visualise.py` and `outputs/figures/` against `outputs/tables/`. I verified that axis labels use Ringgit Malaysia (`RM`), bar charts start at zero, and district basket rankings accurately distinguish Pokok Sena (4 items, RM 57.10) from full 5-item districts (Baling at RM 89.09 to Langkawi at RM 100.50).

## A decision I can defend

I used non-parametric medians and interquartile ranges (`IQR`) rather than arithmetic means across all summary tables because retail grocery prices contain skewed distributions and store-level outliers. While medians protect budget estimates from extreme price spikes, a limitation is that they mask short-term promotional discounts offered by individual outlets.