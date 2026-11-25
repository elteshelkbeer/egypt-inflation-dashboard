# DAX measures - paste each as a New Measure

Model: `cpi_fact` (one row per month x division), `dim_category` 1 -> * `cpi_fact`
on `category_id`, `dim_events` unconnected (annotation layer), `Date` table marked
as date table, `Date[Date]` 1 -> * `cpi_fact[date]`.

## 0. Date table (New Table, then "Mark as date table")

```dax
Date = ADDCOLUMNS (
    CALENDAR ( DATE ( 2010, 7, 1 ), DATE ( 2026, 4, 1 ) ),
    "Year", YEAR ( [Date] ),
    "Month", FORMAT ( [Date], "MMM" ),
    "MonthNo", MONTH ( [Date] ),
    "YearMonth", FORMAT ( [Date], "YYYY-MM" )
)
```

## 1. Base measures

```dax
YoY % = AVERAGE ( cpi_fact[yoy_pct] )

MoM % = AVERAGE ( cpi_fact[mom_pct] )

CPI Index = AVERAGE ( cpi_fact[index] )
```
(One value per category-month, so AVERAGE is a safe aggregator and respects slicers.)

Why the YoY column is precomputed, not SAMEPERIODLASTYEAR: CAPMAS rebased the index to
2018/19=100 in July 2019. A DAX YoY on index levels would silently compare across the
break and print garbage for 12 months. The shipped column is computed inside each base
family and is blank across the break - the honest gap. (Good interview answer.)

## 2. Headline KPIs

```dax
Latest Month =
CALCULATE ( MAX ( cpi_fact[date] ), REMOVEFILTERS () )

Headline YoY % (latest) =
VAR latest = [Latest Month]
RETURN
    CALCULATE (
        AVERAGE ( cpi_fact[yoy_pct] ),
        cpi_fact[category_id] = "ALL",
        cpi_fact[date] = latest
    )

Headline MoM % (latest) =
VAR latest = [Latest Month]
RETURN
    CALCULATE (
        AVERAGE ( cpi_fact[mom_pct] ),
        cpi_fact[category_id] = "ALL",
        cpi_fact[date] = latest
    )

Latest Month Label =
FORMAT ( [Latest Month], "mmmm yyyy" )

Peak YoY % =
CALCULATE ( MAX ( cpi_fact[yoy_pct] ), cpi_fact[category_id] = "ALL" )

Peak YoY Month =
VAR t = FILTER ( ALL ( cpi_fact ), cpi_fact[category_id] = "ALL" )
VAR peak = MAXX ( t, cpi_fact[yoy_pct] )
RETURN
    FORMAT ( MAXX ( FILTER ( t, cpi_fact[yoy_pct] = peak ), cpi_fact[date] ), "mmmm yyyy" )
```

## 3. Time intelligence (the interview showcase)

```dax
YoY % 3M avg =
AVERAGEX (
    DATESINPERIOD ( 'Date'[Date], MAX ( 'Date'[Date] ), -3, MONTH ),
    [YoY %]
)

YoY % 12M avg =
AVERAGEX (
    DATESINPERIOD ( 'Date'[Date], MAX ( 'Date'[Date] ), -12, MONTH ),
    [YoY %]
)

Months Above 20% =
CALCULATE (
    COUNTROWS ( FILTER ( VALUES ( 'Date'[Date] ), [YoY %] > 20 ) ),
    cpi_fact[category_id] = "ALL"
)
```

## 4. Category analysis

```dax
Basket Weight % = AVERAGE ( dim_category[weight] )

Category YoY (latest) =
VAR latest = [Latest Month]
RETURN
    CALCULATE ( AVERAGE ( cpi_fact[yoy_pct] ), cpi_fact[date] = latest )

Food Basket Share =
LOOKUPVALUE ( dim_category[weight], dim_category[category_id], "FOOD" )
```

## 5. Story annotations

```dax
Event At Month =
CONCATENATEX (
    FILTER ( dim_events, dim_events[date] = MAX ( 'Date'[Date] ) ),
    dim_events[short_label],
    " | "
)
```
(Used on the Page 1 line chart to label the six story events; see report_layout.md.)
