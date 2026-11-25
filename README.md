# Egypt's Inflation Decade: a Power BI dashboard (2015-2026)

Interactive Power BI report on Egyptian urban consumer-price inflation, built on the
official CPI series published by CAPMAS through the Central Bank of Egypt's time-series
downloads: 190 months (July 2010 - April 2026), headline index plus the 12 COICOP
divisions, with the story of three currency crises, a pandemic, a record 38% spike -
and a 2026 comeback.

My second data-analyst portfolio project, this time with the full Power BI stack:
Power Query, a star schema, and DAX time intelligence.

## Headline findings (all computed from the data, cross-checked against CAPMAS/CBE releases)

- **Record:** annual urban inflation peaked at **37.9% in September 2023** - and it was
  food-led: food & beverages hit **73.6% YoY** the same month, while transport was 12.9%
  and housing 7.1%.
- **The 2016 float:** the November 2016 pound flotation took annual inflation from 13.6%
  (Oct 2016) to 19.4% in one month, on the way to a 33.0% peak in July 2017.
- **The calm:** COVID pulled inflation down to **3.4% by August 2020**, the lowest reading
  of the series.
- **The 2024 turning point:** after the March 2024 600bp hike and free float, annual
  inflation fell from 33.4% (Mar 2024) to **11.9% by January 2026**.
- **The 2026 wave is fuel-led, not food-led:** headline re-accelerated to 15.2% (Mar 2026)
  and 14.9% (Apr 2026, latest), but food is only up 6.7% YoY while **housing & utilities are
  up 38.5% and transport 29.2%** - the mirror image of 2023.
- **Prices overall:** the CPI basket that cost 100 in 2018/19 costs **287** in April 2026.

## Report pages

1. **Egypt's Inflation Story** - the headline YoY curve with event markers (2016 float,
   COVID, 2022 devaluation, the 38% record, the 2024 float, the 2026 war shock) and KPI cards.
2. **What's Driving It** - the 12 divisions: latest YoY ranked, basket weights, and the
   food-led vs fuel-led comparison of the two crises.
3. **The Decade in Detail** - month-by-month explorer with category slicers, a year-by-month
   YoY heatmap, and the index levels (with the 2019 rebasing clearly marked).

## Data sources

- **CPI index levels by division (monthly, July 2010 - April 2026):** Central Bank of Egypt
  time-series download "CPI - Monthly - All Years"
  (cbe.org.eg -> Economic Research -> Time Series -> Inflation). Underlying source, as
  stated in the file itself: Central Agency for Public Mobilization and Statistics (CAPMAS),
  urban Egypt. CAPMAS data is public for research use with attribution; derived tables here
  carry that attribution and are not for sale.
- **Verification anchors:** CBE CPI press releases (e.g. April 2026: annual urban 14.9%,
  monthly 1.1% - the computed series reproduces both exactly), plus published figures for
  Nov 2016 (19.4%), Jul 2017 (33.0%), Sep 2023 (38.0%) and Mar 2024 (33.4%).
- **Event annotations:** public record (IMF programme Nov 2016, COVID, Mar 2022/Oct 2022/
  Jan 2023 devaluations, Ras El-Hekma deal + Mar 2024 float, 2026 regional war shock per
  Bloomberg's April 2026 coverage).

`scripts/parse_cbe_cpi.py` rebuilds `data/cpi_fact.csv` from the downloaded CBE workbook,
so the pipeline is reproducible from the source.

## Caveats (found while building)

- The series is **urban Egypt** CPI - the series CAPMAS and CBE quote as "headline". Rural
  and nationwide indices are published separately and are not in this dataset.
- **CAPMAS rebased the index to 2018/19=100 starting July 2019.** YoY and MoM rates are
  computed only inside each base family, so the YoY chart honestly shows a 12-month gap
  (July 2019 - June 2020) rather than splicing two incompatible index levels. Page 3 marks
  the boundary.
- One source cell is empty: **Culture & Recreation, March 2025** (blank in the CBE
  workbook). Left missing; March 2026 YoY for that division is therefore not computable.
- Basket weights are the current **2018/19-base** weights; they sum to exactly 100.
- "The highest inflation in Egyptian history" claims should be scoped to this series
  (2010-2026, urban). The 2016-17 peak belongs to the Jan-2010-base family and the 2023
  peak to the 2018/19 family; rates are comparable, index levels are not.

## Repo structure

```
egypt-inflation-dashboard/
├── data/
│   ├── cpi_fact.csv          # month x division long table: index, MoM%, YoY%, base family
│   ├── dim_category.csv      # 12 divisions + headline, current basket weights (sum = 100)
│   └── dim_events.csv        # the 6 annotated story events
├── docs/                     # design mocks, later real page screenshots
├── powerbi/
│   ├── DAX_measures.md       # every measure, ready to paste
│   ├── report_layout.md      # page-by-page build spec
│   └── assembly_guide.md     # click-by-click build guide (30-45 min)
├── scripts/parse_cbe_cpi.py  # CBE workbook -> tidy CSVs
└── README.md
```

## Status

Data pipeline, verification, report spec, DAX kit and page-design mocks (`docs/*_mock.png`,
Python previews of the intended design - replace with real Power BI screenshots after
the build) are done. The .pbix is assembled in Power BI Desktop following
`powerbi/assembly_guide.md`.
