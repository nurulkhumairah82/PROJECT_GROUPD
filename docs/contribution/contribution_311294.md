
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
