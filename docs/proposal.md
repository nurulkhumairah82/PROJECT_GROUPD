# Project proposal (Checkpoint 1)

Team ID: `GROUP D`. Submitted on `16 DISEMBER 2026` (due on day 3 of week 1). One page is enough. The instructor replies within two working days: **Approved**, **Revise** (resubmit within two days) or **Not approved**. While you wait, download your data and start the checks.

Before submitting, make sure one member has downloaded the data and opened it in pandas: a dataset you have not opened is not ready to propose.

## 1. Working title

**Grocery Savings Mission: Comparing Staple Food Prices for University Students**

## 2. Who will use it, and what will they decide?

**Off-campus university students in Kedah** (such as those renting around Changlun/Sintok, Jitra, and Alor Setar) will use this tool to decide **where** (which retail premise type and district) and **when** (weekdays vs. weekends across the 3-month semester period from June to August 2026) to buy fresh and dry groceries so their monthly allowance lasts until the end of the month.

## 3. Questions (two)

1. From June to August 2026 in Kedah, which retail premise type (**Hypermarket**, **Pasar Raya / Supermarket**, **Pasar Mini**, and **Pasar Basah** for fresh produce) offers the lowest median price and the most stable 3-month daily/weekly price trend (weekdays vs. weekends) for five student staple items (*Ayam Bersih - Standard 1kg*, *Telur Ayam Gred C 30 biji*, *Beras Super Cap Rambutan 10kg*, *Minyak Masak Tulen Cap Seri Murni 5kg*, and *Bawang Kecil Merah Rose 1kg*)?

2. Among the 11 districts in Kedah from June to August 2026, which district has the lowest median total basket cost for these five staple items, and which district has the widest price gap between the cheapest and most expensive stores for the same items?

## 4. Data

|Dataset | Publisher | Link to the file (direct download) | Licence | Rows × columns | What one row is |
| :--- | :--- | :--- | :--- | :--- | :--- |
| KPDN PriceCatcher — Daily Prices (June 2026) | Ministry of Domestic Trade and Cost of Living (KPDN) via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/pricecatcher_2026-06.csv` | Open Data Malaysia / CC BY 4.0 | 1,763,560 × 4 *(105,899 rows in Kedah)* | One daily retail price observation (RM) for a specific item at a specific premise on a given date in June 2026. |
| KPDN PriceCatcher — Daily Prices (July 2026) | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/pricecatcher_2026-07.csv` | Open Data Malaysia / CC BY 4.0 | 1,815,849 × 4 *(104,073 rows in Kedah)* | One daily retail price observation (RM) for a specific item at a specific premise on a given date in July 2026. |
| KPDN PriceCatcher — Daily Prices (August 2026) | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/pricecatcher_2026-08.csv` | Open Data Malaysia / CC BY 4.0 | 1,933,285 × 4 *(111,814 rows in Kedah)* | One daily retail price observation (RM) for a specific item at a specific premise on a given date in August 2026. |
| KPDN PriceCatcher — Item Lookup | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/lookup_item.csv` | Open Data Malaysia / CC BY 4.0 | 797 × 5 | Reference metadata describing one monitored consumer item, its unit, group, and category. |
| KPDN PriceCatcher — Premise Lookup | KPDN via `data.gov.my` | `https://storage.data.gov.my/pricecatcher/lookup_premise.csv` | Open Data Malaysia / CC BY 4.0 | 3,932 × 6 *(222 premises in Kedah)* | Reference metadata describing one registered premise, its type, state, and district. |

- Numeric columns you will use (at least two): 

  `price` (RM), `premise_code`, and `item_code` (plus derived numeric metrics: total 5-item basket cost, median price, interquartile range, and min–max price spread).

- Category or date columns you will use (at least one): 

  `date` (`2026-06-02` to `2026-08-30`, covering June, July, and August 2026, plus derived `month`, `day_of_week`, and `is_weekend`), `premise_type`, `district`, `state`, `item`, and `unit`.

- Three problems you have already seen in the data (missing values, inconsistent labels, odd values, mixed units...):

  1. Trailing whitespace in categorical labels: In `lookup_premise`, `"Pasar Basah"` appears split into `"Pasar Basah"` (28 premises) and `"Pasar Basah "` with a trailing space (2 premises), requiring `.str.strip()` during cleaning.

  2. Uneven item coverage across store formats: Wet markets (*Pasar Basah*) record zero observations for packaged rice (`item_code` 904), and *Kedai Runcit* has only 1 observation for fresh chicken (`item_code` 1) across the 3 months, while cooked-food outlets (*Restoran*, *Foodcourt*) are mixed into `premise_type` and must be filtered out.

  3. Relational code structure & mixed package weights: Prices are linked via integer codes (`item_code`, `premise_code`) requiring two merges across 321,786 Kedah rows, and staple goods like rice and cooking oil appear in multiple weights (e.g., 2kg vs. 5kg), requiring exact `item_code` filtering (`1`, `1111`, `904`, `266`, `131`) for fair unit comparison.

- Personal data check: Does the data contain names, IC numbers, phone numbers, addresses or anything else about identifiable people? 

  No (the dataset only contains public commercial business names and business addresses of registered retail premises; no personal data of individuals is included).

## 5. Product

- Option chosen: **B, graph page** (`product/graphs.qmd` rendered into self-contained `product/graphs.html`)
- A sketch of the layout showing where each graph goes and the question each one answers:

![Layout Sketch](layout_sketch.png)

| Graph or panel | Kind (trend, comparison, distribution, relationship) | Question it answers | Owner |
| :--- | :--- | :--- | :--- | 
| **Graph 1:** Median Price of 5 Student Staples by Premise Type **(Grouped Bar Chart)** | Comparison | **RQ1:** Which retail premise type (*Hypermarket, Supermarket, Mini Market, Wet Market*) offers the lowest median price for each of the 5 staple items in Kedah? | `NURUL KHUMAIRAH` |
| **Graph 2:** Price Distribution & Stability of Fresh Staples by Premise Type **(Boxplot)** | Distribution | **RQ1:** Which premise type maintains the most stable and consistent prices (lowest price spread) for fresh items (chicken, eggs, onions)? | `SITI NURIN SAFFIYAH` |
| **Graph 3:** 3-Month Median Price Trend: Weekdays vs. Weekends **(Multi-line Chart)** | Trend | **RQ1:** How did staple prices move from June to August 2026, and do weekend prices differ significantly from weekday prices? | `NUR DAYANA ANIS` |
| **Graph 4:** Total Median Cost of the 5-Item Student Grocery Basket Across 11 Kedah Districts **(Horizontal Ranked Bar Chart)** | Comparison | **RQ2:** How do all 11 districts in Kedah rank from cheapest to most expensive based on the combined median cost of the 5-item grocery basket? | `NUR NAAJIYA` |
| **Graph 5:** Cheapest vs. Most Expensive Premise Price Gap by District **(Dumbbell Chart)** | Comparison / Relationship | **RQ2:** How wide is the price gap between the cheapest and most expensive retail premises within each Kedah district? | `NURUL NAJWA` |



## 6. Roles

| Member | Matric | Role (1–5) | Stage they review | Graph or panel they own |
| :--- | :--- | :--- | :--- | :--- |
| `NURUL KHUMAIRAH BINTI SAWLIHIM` | `311397` | **1. Data Lead** (`fetch_data.py`, `data_card.md`) | Cleaning (`load_check.py`, `clean.py`) | Graph 1: Median Price by Premise Type |
| `SITI NURIN SAFFIYAH BINTI ABD SAMAD` | `312114` | **2. Cleaning Lead** (`load_check.py`, `clean.py`, `decision_log.md`) | Acquire (`data_card.md`, `MANIFEST.json`) | Graph 2: Price Spread by Premise Type |
| `NUR NAAJIYA BINTI MOHD FAUZI` | `313429` | **3. Analysis Lead** (`analyse.py`) | Visualise (`visualise.py`, `graph_checklist.md`) | Graph 3: 3-Month Price Trend (Jun–Aug 2026) |
| `NUR DAYANA ANIS BINTI AZHAR` | `311279` | **4. Graphs Lead** (`visualise.py`, `graph_checklist.md`) | Analyse (`analyse.py`) | Graph 4: District Basket Cost Ranking |
| `NURUL NAJWA BINTI MUSTAFA` | `311294` | **5. Product Lead** (`graphs.qmd`, `run_all.py`, `README.md`) | End-to-end reproducibility & peer run | Graph 5: District Min–Max Price Gap |

-**How the team communicates, and where the shared code lives:** 

The team communicates daily via WhatsApp and holds regular in-person group meetings to review progress, while all shared code and documentation live in a **private GitHub repository** (https://github.com/nurulkhumairah82/PROJECT_GROUPD.git).



