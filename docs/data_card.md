# Data card

Owner: `Nurul Khumairah Binti Sawlihim (311397), role 1`. Reviewed by: `Nur Naajiya Binti Mohd Fauzi (313429), role 2`. Keep it to about one page. It describes the data you used, not your findings.

## 1. Provenance

| Dataset | Publisher | Link | Licence | Downloaded (from MANIFEST.json) |
|---|---|---|---|---|
| `pricecatcher_2026-06.csv` (June 2026) | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/pricecatcher_2026-06.csv` | CC BY 4.0 | Recorded in `data/raw/MANIFEST.json` (`retrieved_at_utc`) |
| `pricecatcher_2026-07.csv` (July 2026) | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/pricecatcher_2026-07.csv` | CC BY 4.0 | Recorded in `data/raw/MANIFEST.json` (`retrieved_at_utc`) |
| `pricecatcher_2026-08.csv` (August 2026) | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/pricecatcher_2026-08.csv` | CC BY 4.0 | Recorded in `data/raw/MANIFEST.json` (`retrieved_at_utc`) |
| `lookup_item.csv` | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/lookup_item.csv` | CC BY 4.0 | Recorded in `data/raw/MANIFEST.json` (`retrieved_at_utc`) |
| `lookup_premise.csv` | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/lookup_premise.csv` | CC BY 4.0 | Recorded in `data/raw/MANIFEST.json` (`retrieved_at_utc`) |

## 2. What one row is

- **`pricecatcher_2026-06.csv`, `pricecatcher_2026-07.csv`, `pricecatcher_2026-08.csv`:** One row is one daily retail price observation (in RM) for a specific consumer item at a specific registered premise on a given date.
- **`lookup_item.csv`:** One row is one monitored consumer item with its official `item_code`, item description, standard unit, item group, and item category.
- **`lookup_premise.csv`:** One row is one registered retail premise with its official `premise_code`, business name, address, premise format (`premise_type`), state, and district.
- **`data/processed/kedah_clean_prices.csv`:** One row is one validated daily retail price observation in Kedah for one of the five student staple items at one of the four target retail premise types (`Hypermarket`, `Supermarket`, `Mini Market`, or `Pasar Basah`).

## 3. Coverage

- **Time period:** `2026-06-02` to `2026-08-30` (June, July, and August 2026).
- **Places & groups:** Filtered from all Malaysian states to **Kedah** across all 11 administrative districts (`Baling`, `Bandar Baharu`, `Kota Setar`, `Kuala Muda`, `Kubang Pasu`, `Kulim`, `Langkawi`, `Padang Terap`, `Pendang`, `Pokok Sena`, `Sik`), covering 5 student staple items (`item_code` `1`, `131`, `266`, `904`, `1111`) across 4 retail premise formats.
- **Row counts:** `5,512,694` combined nationwide raw rows (`1,763,560` in June; `1,815,849` in July; `1,933,285` in August), `797` lookup items, `3,932` lookup premises (`222` in Kedah), and **`8,757` cleaned rows** in `data/processed/kedah_clean_prices.csv`.
- **Missing from coverage:** Wet markets (`Pasar Basah`) do not sell packaged 10kg rice (`item_code` 904), and **Pokok Sena** has observations for only 4 of the 5 staple items during the 3-month period (missing 1 staple item).

## 4. Fields used

| Column | Meaning | Type and unit | Missing values | Notes |
|---|---|---|---|---|
| `date` | Date price was observed | Date (`YYYY-MM-DD`) | `0` in processed data | Used to derive `month`, `day_of_week`, and `is_weekend`. |
| `premise_code` | Unique KPDN premise identifier | Integer (ID) | `0` in processed data | Foreign key merged with `lookup_premise.csv`. |
| `premise` | Registered retail outlet name | String | `0` in processed data | Used to compute store-level min/max district basket spreads. |
| `premise_type` | Standardised retail store format | Categorical | `0` in processed data | Standardised to `Hypermarket`, `Supermarket`, `Mini Market`, `Pasar Basah`. |
| `state` | State where premise operates | String | `0` in processed data | Filtered strictly to `Kedah`. |
| `district` | Administrative district in Kedah | String | `0` in processed data | Covers all 11 Kedah districts. |
| `item_code` | Unique KPDN item identifier | Integer (ID) | `0` in processed data | Filtered to `1`, `131`, `266`, `904`, and `1111`. |
| `item` | Standardised product name | String | `0` in processed data | Identifies the 5 student staple items. |
| `unit` | Package weight or count | String (`1kg`, `30 biji`, `10kg`, `5kg`) | `0` in processed data | Ensures like-for-like unit comparison across premises. |
| `price` | Observed daily retail selling price | Float (RM) | `0` in processed data | Filtered to plausible bounds (`RM 0.05` – `RM 5,000.00`). |

## 5. How the data were collected

> KPDN price monitoring officers (*Pegawai Pemantau Harga*) conduct daily field inspections at registered retail premises nationwide (wet markets, mini markets, supermarkets, and hypermarkets) and record shelf selling prices for essential consumer goods into the official PriceCatcher database published on `data.gov.my`.

## 6. Checks and problems found

| Check or problem | Evidence (number of rows, example) | What we did | Why |
|---|---|---|---|
| Sentinel `-1` rows in lookup tables | `2` rows with `premise_code == -1` / `item_code == -1` | Dropped `-1` rows in `src/clean.py` before merging | Sentinel rows represent invalid placeholders rather than real outlets or items. |
| Trailing whitespace and inconsistent `premise_type` names | `'Pasar Basah '` vs. `'Pasar Basah'`, `'PASAR RAYA / SUPERMARKET'`, `'PASAR MINI'` | Applied `.str.strip()`, `.str.upper()`, and mapping to `config.PREMISE_TYPES` | Prevents identical store formats from splitting into separate categories during grouping. |
| Non-target outlets, items, and duplicate rows | `5,512,694` raw rows reduced to `8,757` clean Kedah staple rows | Filtered to `Kedah`, 4 store formats, 5 `item_code`s, and ran `drop_duplicates()` | Focuses the dataset strictly on Kedah student staple groceries without double-counting. |
| Extreme raw price typos | Nationwide raw prices ranged from `RM 0.01` to `RM 7,090.00` | Enforced `price > 0` in `load_check.py` and filtered `PRICE_BOUNDS_RM` (`RM 0.05`–`RM 5,000.00`) in `clean.py` | Removes obvious data-entry errors without crashing the automated pipeline. |

## 7. Limits and fair use

- **What this data can support:** Comparing median retail prices, price stability (IQR), weekday vs. weekend price differences, and district-level 5-item grocery basket gaps across Kedah from June to August 2026.
- **What this data cannot support (causes, individuals, places or times it does not cover):** Causal explanations for why prices change (e.g., supplier costs or subsidies), promotional loyalty-app discounts not shown on shelf tags, online delivery prices, states outside Kedah, or months outside June–August 2026.
- **Personal or sensitive information, and how it was handled:** None. The dataset contains only public commercial business names, addresses, and retail prices published under CC BY 4.0; no personal data of individuals is included.


