# Assembly guide - Power BI Desktop, 30-45 minutes

Everything here is paste-and-click. The point of doing the clicks yourself: every
measure in the interview will be yours.

## 1. Load the data (5 min)

1. Open Power BI Desktop -> Get Data -> Text/CSV -> pick `data/cpi_fact.csv` -> Load.
   Repeat for `data/dim_category.csv` and `data/dim_events.csv`.
2. In Data view, set types: cpi_fact[date] = Date, index/mom_pct/yoy_pct = Decimal
   number; dim_events[date] = Date.

## 2. Model (3 min)

1. Model view: drag dim_category[category_id] onto cpi_fact[category_id]
   (one-to-many, single direction).
2. Leave dim_events disconnected on purpose - it is an annotation table.
3. Table view -> New table -> paste the `Date` table DAX from DAX_measures.md ->
   right-click it -> Mark as date table -> pick the Date column.
4. Drag Date[Date] onto cpi_fact[date] (one-to-many).

## 3. Measures (10 min)

For each block in DAX_measures.md: right-click cpi_fact -> New measure -> paste ->
Enter. Keep the names exactly as written; the layout doc references them.

## 4. Build the pages (15-20 min)

Follow report_layout.md page by page. Tips:
- Page background: Format page -> Canvas background -> #F2F2F2, transparency 0.
- KPI cards: Card visual, then Format -> Callout value 28pt bold.
- Heatmap: Matrix visual -> Cell elements -> Background color -> On -> gradient
  (min white #FFFFFF, max crimson #CE1126).
- Event labels on Page 1: Insert -> Text box, position by eye over the dates
  (Nov 2016, Mar 2020, Mar 2022, Sep 2023, Mar 2024, Mar 2026).

## 5. Verify (5 min) - do not skip

- Headline YoY % (latest) card must read **14.9%** and Latest Month Label **April 2026**.
- Peak YoY % card must read **37.9%** / Peak YoY Month **September 2023**.
- In the heatmap, the column for July 2019 - June 2020 must be **blank** (the honest
  rebasing gap). If it shows huge negative numbers, the date relationship is wrong.
- Bar chart on Page 2 top entry: Housing & utilities **38.5%**.

## 6. Export the showcase assets

- Save as `egypt-inflation-dashboard.pbix` in the repo root.
- Screenshot each page (Windows: Win+Shift+S) at full screen -> save to `docs/`.
- Record a 60-90 second walkthrough (Xbox Game Bar Win+G works) for the portfolio link.

## 7. Optional: live link with your university email

Sign up at app.powerbi.com with the university email (free), publish the .pbix from
Desktop (File -> Publish), then Share -> Embed/Copy link. This is your account and
your login - nothing goes through anyone else. If the university tenant blocks
publish-to-web, the .pbix + screenshots + video already cover the portfolio.
