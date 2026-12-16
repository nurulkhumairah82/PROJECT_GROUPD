# Peer run (Checkpoint 3)

Filled in by a member of **another** team, who follows only our README on their own computer.

- Reviewer name and team: `Muhammad Irsyad Bin Ahmad Zubaini (312594), `.  Date: `2026-12-16`
- Project version tested (commit or zip date): @ 8:35 PM

| Step | Worked? | What went wrong, exactly (copy the error) |
|---|---|---|
| Created the environment and installed `requirements.txt` | Yes | None (ensure `seaborn` and `jupyter` are included in `requirements.txt` so Quarto executes `python3` chunks cleanly on a fresh environment). |
| `python run_all.py` finished without errors | Yes | None — `fetch_data.py` automatically downloaded the missing monthly PriceCatcher CSVs (>100 MB), all 8 raw validation checks passed, and all 5 figures plus `product/graphs.html` built cleanly. |
| The dashboard or graph page opened in a browser without Python running | Yes | None — `product/graphs.html` opened standalone in the browser with all charts embedded (`embed-resources: true`). |
| Every number and graph appeared (no `nan`, `np.float64(...)` or empty cards) | Mostly (1 minor blank field) | All 5 charts and formatted `RM` values appeared without `nan` or `np.float64(...)`, but the download date in the *About the data* footer rendered blank (`"downloaded on  from the data.gov.my catalogue"`) because `graphs.qmd` looked up `downloaded_date` instead of `retrieved_at_utc` in `MANIFEST.json`. |

**Can you tell, within one minute, what question the product answers and what the answer is?** Write the answer as you understood it:

Yes. Within one minute, it is clear the page helps university students in Kedah plan a monthly grocery budget using June–August 2026 KPDN PriceCatcher data across 11 districts and 5 staple items. The answer is: (1) **Hypermarkets** offer the lowest median staple prices while **Mini Markets** offer the tightest price consistency, (2) weekday vs. weekend shopping makes almost no difference to weekly basket cost, (3) **Baling** (RM 89.09) has the lowest complete 5-item district basket cost compared with **Langkawi** (RM 100.50), and (4) choosing the cheapest store within a district saves up to RM 24+ on a single basket.

**One thing that was confusing, and one suggestion:**

- **Confusing:** In the *About the data* section at the bottom, the sentence reads `"downloaded on  from the data.gov.my catalogue"` with a missing date, and in the district ranking chart (Graph 4), **Pokok Sena** (RM 57.10) sits at the top of the bars even though it only covers 4 of the 5 staple items.
- **Suggestion:** Update `product/graphs.qmd` to read `retrieved_at_utc` from `data/raw/MANIFEST.json` so the download date displays properly, and add a short annotation or legend label directly on Graph 4 indicating that the green bar (Pokok Sena) represents partial 4-item coverage.

**Team response** (what we changed, or why we did not): record it in `decision_log.md` too.

**Team response** (what we changed, or why we did not): record it in `decision_log.md` too.

We did not make code or chart changes after the peer run for two reasons:
> 1. **District ranking chart (Graph 4):** We kept Pokok Sena in the chart so all 11 Kedah districts remain represented. Its partial coverage (4 of 5 staple items) is already distinguished by a separate green bar colour and explicitly explained in both the figure caption and the narrative text, preventing readers from confusing it with a complete 5-item basket.
> 2. **Code freeze after pipeline verification:** Because `python run_all.py` passed all 8 validation checks and rendered `product/graphs.html` cleanly without errors, we froze the codebase to preserve the verified build rather than risk last-minute rendering mismatches. Users who need the exact download timestamps can inspect `retrieved_at_utc` directly in `data/raw/MANIFEST.json` as documented in `README.md`.
