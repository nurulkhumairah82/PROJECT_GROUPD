# Contribution statement: Siti Nurin Saffiyah Binti Abd Samad (312114)

**Role:** Role 3 (Analysis Lead)  **My graph or panel:** Weekly Grocery Basket Cost Trend (Weekday vs. Weekend)

## What I built

I developed Stage 4 of the data pipeline in `src/analyse.py`, implementing `premise_item_summary()`, `weekday_weekend_trend()`, `district_basket_summary()`, and `build_headline()` to generate all analytical summary outputs in `outputs/tables/` across 13,568 cleaned Kedah price observations from June to August 2026. I also contributed `plot_three_month_price_trend()` in `src/visualise.py` and authored the temporal analysis section in `product/graphs.qmd`.

## My graph or panel

My panel answers Research Question 1 by tracking weekly median grocery basket costs (RM) across 13 weeks, comparing weekdays (Monday–Friday) against weekends (Saturday–Sunday) for student staples. I chose a dual-line time-series chart because it displays weekly trajectories and weekday–weekend alignment clearly, rejecting a stacked area chart that would obscure direct price comparisons. The chart shows weekly basket costs remained stable from June to August 2026, with weekday and weekend averages differing by less than RM 0.50, proving students face no recurring weekend price surge.

## What I reviewed

I reviewed Role 4's visualisations in `src/visualise.py` and `outputs/figures/` against `outputs/tables/`. I verified that axis labels include Ringgit Malaysia (`RM`), bar charts start at zero, and district basket rankings accurately distinguish Pokok Sena (4 items, RM 57.10) from full 5-item districts (ranging from Baling at RM 89.09 to Langkawi at RM 100.50).

## A decision I can defend

I used non-parametric medians and interquartile ranges (`IQR`) rather than arithmetic means across all summary tables because retail grocery prices contain skewed distributions and store-level price outliers. While medians protect student budget estimates from extreme price spikes, a limitation is that they mask short-term promotional discounts offered by individual retail outlets.