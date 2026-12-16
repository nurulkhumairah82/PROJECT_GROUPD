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

# Contribution statement: Nur Naajiya Binti Mohd Fauzi (313429)

**Role:** Role 2 (Cleaning Lead) | **My graph or panel:** Graph 2 — Price Spread of Student Staples Across Premise Types (`plot_graph2_staples_boxplot`)

## What I built
I built the data cleaning and transformation pipeline in `src/clean.py`. The module loads the raw June–August 2026 KPDN PriceCatcher monthly logs, merges them with `lookup_premise.csv` and `lookup_item.csv`, standardises premise categories into four core retail formats (`HYPERMARKET`, `SUPERMARKET`, `MINI MARKET`, and `PASAR BASAH`), removes sentinel (`-1`), out-of-range, and duplicate daily records, and exports the analysis-ready Kedah student staple subset (`8,757` observations from `3.13M` national records).

## My graph or panel
I developed `plot_graph2_staples_boxplot` in `src/visualise.py` and authored the dynamic interquartile range (IQR) price-spread analysis in Section 1 of `graphs.qmd`. Using a five-panel boxplot comparing all five student staples across premise types, my panel shows which store formats maintain the tightest everyday price spread (`lowest_avg_iqr_rm`) versus the widest store-to-store dispersion (`highest_avg_iqr_rm`).

## What I reviewed
I reviewed `src/load_check.py` (Role 1) to verify that all eight raw data integrity checks—covering required columns, missing keys, negative prices, and file schemas—execute reliably before cleaning runs in `run_all.py`.

## A decision I can defend
I retained valid store-level price variation during cleaning rather than trimming high or low values as outliers, and hid extreme fliers visually (`showfliers=False`) while summarising dispersion with IQR. This ensures genuine store-to-store differences across retail formats remain intact in the underlying dataset without distorting typical student budget expectations.

# Contribution statement: Siti Nurin Saffiyah Binti Abd Samad (312114)

**Role:** Role 3 (Analysis Lead)  **My graph or panel:** Weekly Grocery Basket Cost Trend (Weekday vs. Weekend)

## What I built

I developed Stage 4 in `src/analyse.py`, implementing `premise_item_summary()`, `weekday_weekend_trend()`, `district_basket_summary()`, and `build_headline()` to generate all summary outputs in `outputs/tables/` across 13,568 cleaned Kedah price observations from June to August 2026. I also contributed `plot_three_month_price_trend()` in `src/visualise.py` and the trend section in `product/graphs.qmd`.

## My graph or panel

My panel answers Research Question 1 by tracking weekly median grocery basket costs (RM) across 13 weeks, comparing weekdays (Monday–Friday) against weekends (Saturday–Sunday). I chose a dual-line time-series chart because it highlights temporal stability and weekday–weekend alignment clearly, rejecting a stacked area chart that would distort direct price comparisons. The chart shows weekly basket costs remained stable from June to August 2026, with weekday and weekend averages differing by less than RM 0.50, indicating no weekend price surge for students.

## What I reviewed

I reviewed Role 4's visualisations in `src/visualise.py` and `outputs/figures/` against `outputs/tables/`. I verified that axis labels use Ringgit Malaysia (`RM`), bar charts start at zero, and district basket rankings accurately distinguish Pokok Sena (4 items, RM 57.10) from full 5-item districts (Baling at RM 89.09 to Langkawi at RM 100.50).

## A decision I can defend

I used non-parametric medians and interquartile ranges (`IQR`) rather than arithmetic means across all summary tables because retail grocery prices contain skewed distributions and store-level outliers. While medians protect budget estimates from extreme price spikes, a limitation is that they mask short-term promotional discounts offered by individual outlets.

# Contribution statement: Nur Dayana Anis Binti Azhar (311279)

**Role:** Role 4 (Graph Lead)  **My graph or panel:** `<title>`

## What I built

<!-- Your stage and your graph: the functions you wrote, with file names, and what each does. -->

## My graph or panel

<!-- The question it answers, why you chose this chart type, one alternative you rejected, and what the graph shows (with the number). -->

## What I reviewed

<!-- The teammate's work you reviewed: what you checked, the most important problem you found, and what changed. -->

## A decision I can defend

<!-- One cleaning, analysis or design decision, the alternative, and why yours is better. Include one limitation of your choice. -->

# Contribution statement: Nurul Najwa Binti Mustafa (311294)

**Role:** Role 5 (Product Lead)   **My graph or panel:** District Premise Price Gap Across Kedah(`plot_district_premise_price_gap`)

## What I built

I managed Stage 6 (Deliver), finalising `product/graphs.qmd`, verifying the end-to-end execution script in `run_all.py`, and completing the technical checklist in `README.md`. I also implemented `plot_district_premise_price_gap()` in `src/visualise.py` to generate `outputs/figures/district_premise_price_gap.png` and authored the dynamic district-comparison narrative in `product/graphs.qmd`.

## My graph or panel

My panel answers Research Question 2 by comparing total student basket prices across Kedah districts and retail formats. I chose a horizontal grouped comparison chart because it displays multi-district basket totals clearly alongside readable district labels, rejecting a pie chart and ungrouped bar chart that obscured format-level gaps. The chart shows Langkawi records the highest full-basket cost at RM 100.50 compared to Baling at RM 89.09 (a RM 11.41 regional gap), while Pokok Sena records RM 57.10 across four available items.

## What I reviewed

I reviewed the full repository end-to-end from a clean copy, testing `run_all.py`, `src/visualise.py`, and `product/graphs.qmd`. I caught hardcoded or unformatted numeric outputs during Quarto rendering and replaced them with inline Python expressions (`{python} f"{...:.2f}"`) while removing leftover starter-kit example files.

## A decision I can defend

I built the product as a self-contained Quarto HTML page (`product/graphs.qmd`) using inline dynamic expressions rather than static typed text. Unlike manual text entry, this guarantees every figure updates automatically when `run_all.py` executes, though a limitation is that Quarto requires a valid Jupyter kernel environment during rendering.

