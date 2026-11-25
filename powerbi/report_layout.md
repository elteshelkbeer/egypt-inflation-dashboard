# Report layout - 3 pages, 16:9

Palette: headline crimson #CE1126, gold #C09300, charcoal #2B2B2B, light gray #F2F2F2
background, white cards. Font: Segoe UI; titles 20-24pt semibold.

## Page 1 - "Egypt's Inflation Story"

Purpose: the whole decade in one screen.

- KPI cards (top row): Headline YoY % (latest) with Latest Month Label as caption;
  Headline MoM % (latest); Peak YoY % with Peak YoY Month; Months Above 20%.
- Main visual: line chart, X = Date[Date], Y = YoY %, filtered category_id = "ALL".
  Add YoY % 12M avg as a second line (dashed, gold). Title: "Annual inflation:
  three currency crises and a pandemic".
- Event markers: six text labels from dim_events placed above the curve at their dates
  (small callout boxes, charcoal, 9pt). If using a custom visual later, swap in a
  narrative visual; static text boxes are fine for v1.
- Bottom strip: small area chart of MoM % (headline), same X axis, gray - shows how
  violent the month-to-month moves were in 2016-17 and 2022-24.
- Note box (bottom right): "CAPMAS rebased the CPI to 2018/19=100 in July 2019;
  the 12-month YoY gap is deliberate, not missing data."

## Page 2 - "What's Driving It"

Purpose: the 12 divisions, and the food-led vs fuel-led punchline.

- Left: bar chart, Y = dim_category[short_name], X = Category YoY (latest), sorted
  descending, crimson. Title: "April 2026: housing +38.5%, transport +29.2%, food +6.7%".
- Right top: donut, values = Basket Weight %, legend = short_name. Title:
  "The basket: food is a third of Egyptian spending".
- Right bottom: clustered bar, two series (Sep 2023 YoY vs Apr 2026 YoY) by short_name.
  Title: "2023 was food-led. 2026 is fuel-led." Build with two measures filtered on the
  two dates, or a small date slicer above the chart.
- Optional small multiples: YoY % by short_name, 12 panels.

## Page 3 - "The Decade in Detail"

Purpose: let the interviewer play.

- Slicers: dim_category[short_name] (dropdown, default All Items), Date[YearMonth]
  (between-slider).
- Matrix heatmap: rows = Date[Year], columns = Date[Month], values = YoY %, conditional
  background (white -> crimson scale), filtered to headline. The 2019-20 gap row shows
  the rebasing hole honestly.
- Line chart: CPI Index by month for the selected category, with a vertical reference
  band or shading note at July 2019 (base change). Title updates with selection.
- Data table: the raw rows for the current selection (index, MoM %, YoY %) - shows the
  numbers are checkable, which is the point of the project.

## GitHub showcase assets (after build)

- Screenshot each page at 1920x1080 -> docs/page1.png, page2.png, page3.png
- 60-90s screen recording walking the three pages -> link in README
- The .pbix itself in the repo root (or Releases if over 25 MB)
