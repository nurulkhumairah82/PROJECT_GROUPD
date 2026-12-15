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
