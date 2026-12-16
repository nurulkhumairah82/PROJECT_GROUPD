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
