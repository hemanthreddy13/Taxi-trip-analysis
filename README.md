# Taxi Trip & Revenue Analysis

One of two end-to-end data analytics case studies — raw data to business findings — using
**Excel, SQL, Python and Power BI**. Descriptive/diagnostic analytics only (no machine
learning). Completed during a Data Analytics internship. Author: **Hemanth Reddy
Modugapalam**.

Analysing one month of New York City taxi trips to answer three operational questions:
**when** do people travel, **where** does the revenue come from, and **what** makes one
trip more valuable than another.

## The data

- **6,433** real NYC taxi trips (March 2019), 14 fields each
- Source: NYC Taxi & Limousine Commission, via the public `seaborn` sample dataset
- After cleaning: **6,220** trips (96.7% retained)

## Cleaning

213 rows were removed, each for a documented reason:

| Removed | Reason |
|---:|---|
| 44 | missing payment method |
| 25 | missing pickup location |
| 23 | missing dropoff location |
| 32 | distance = 0 miles (impossible) |
| 89 | passengers = 0 (impossible) |

The zero-distance and zero-passenger rows are the important ones: they *look* like real
data but describe something that cannot happen, and left in they would drag down every
average.

## Findings

| Finding | Detail |
|---|---|
| **Demand peaks in the evening** | 18:00 = 412 trips; 05:00 = 50. An 8-to-1 swing. |
| **Volume is not value** | Manhattan: 82.5% of trips but the lowest fare (\$11.08). Queens: 9.9% of trips at \$24.51 — over 2× — because of the airports. |
| **Long trips carry the revenue** | Trips of 10+ miles are ~6% of journeys but ~19% of the \$113,846.57 revenue. |
| **Tips are card-only** | Cash tips are never recorded by the meter, so tipping is only reported for the 71.7% of card trips (which tip 20.3% of fare). |

## Interactive dashboard

An interactive Power BI–style dashboard summarises the whole analysis. Cards carry the
headline numbers, the charts tell the story, and slicers let a manager filter by payment,
borough or distance band.

![Taxi dashboard](dashboard/taxi_dashboard_preview.png)

> The live version is `dashboard/taxi_dashboard.html` (open it in a browser). To rebuild
> it in real Power BI Desktop, `dashboard/Taxi_PowerBI_Ready.csv` has every column
> pre-computed — see [`powerbi/HOW_TO_BUILD_IN_POWER_BI.md`](powerbi/HOW_TO_BUILD_IN_POWER_BI.md).

## Figures

| | |
|---|---|
| ![Demand by hour](figures/01_demand_by_hour.png) | ![Trips by weekday](figures/02_trips_by_weekday.png) |
| ![Distance distribution](figures/03_distance_distribution.png) | ![Revenue by borough](figures/04_revenue_by_borough.png) |
| ![Payment mix](figures/05_payment_mix.png) | ![Revenue by distance](figures/06_revenue_by_distance.png) |

All figures are produced by `src/taxi_analysis.py`.

## The key data-quality insight

The data shows cash trips tipping *exactly zero*. That is not because no cash passenger
ever tipped — it is because a cash tip is handed to the driver and never entered into the
meter. Reporting "cash customers never tip" would have been confidently wrong. **A number
can be technically correct and completely misleading; checking whether it makes sense in
the real world is part of the analysis.**

## Business value

Schedule drivers against the evening peak, and position vehicles near the airports where
each trip is worth roughly twice as much.

## Running the code

```bash
pip install -r requirements.txt
python src/taxi_analysis.py
```

The script prints the full data-quality report and every headline figure, and writes its
charts to `figures/`.

## Repository layout

```
.
├── data/         raw + cleaned CSVs
├── src/          taxi_analysis.py, queries.sql
├── figures/      6 generated charts
├── dashboard/    interactive .html + preview + Power BI-ready CSV
├── powerbi/      Power BI build guide + theme
└── vendor/       plotly.min.js (bundled so the dashboard renders offline)
```

## Files

- `src/taxi_analysis.py` — loads, cleans, analyses, and charts the data
- `src/queries.sql` — the SQL queries, each framed as a business question
- `dashboard/` — interactive dashboard (`.html`), a PNG preview, and the Power BI–ready CSV
- `data/` — the raw and cleaned CSVs
- `figures/` — the six generated charts
- `powerbi/` — step-by-step Power BI build guide and a matching theme
- `requirements.txt` — Python dependencies

## Skills demonstrated

`Python` · `pandas` · `NumPy` · `Matplotlib` · `seaborn` · `SQL` · `Excel` · `Power BI` ·
data cleaning · exploratory data analysis · data visualisation · business interpretation ·
honest reporting of limitations

## License

MIT — see [`LICENSE`](LICENSE).
