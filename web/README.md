# The dashboard page

This folder is the source of the live interactive dashboard:

- https://youssef-eltesh.web.app/inflation/
- the same page embedded in the inflation project on https://youssef-eltesh.web.app/

`index.html` is the whole page: hand-written HTML, CSS and JavaScript in one file. There is
no framework, no chart library, no CDN and no build tooling. Every chart is drawn as SVG by
about 500 lines of plain JavaScript, and the page makes no network requests of its own. The
file you see here is the file that is served.

## Where the numbers come from

Every figure on the page lives in one JSON object near the bottom of `index.html`:

```js
var D = {"months":[...],"yoy":[...],"mom":[...],"idxMonths":[...],"food":[...],"allItems":[...],"div":[...]};
```

That object is generated from the tables in `../data/`:

- `data/cpi_fact.csv` - month x division, with index level, MoM %, YoY % and base family.
- `data/dim_category.csv` - the twelve divisions and their basket weights.

`build_data.py` rebuilds `D` from those two files:

| key | what it holds |
| --- | --- |
| `months` | the 190 months, July 2010 to April 2026, from the headline (`ALL`) rows |
| `yoy` | headline annual change, `yoy_pct`; `null` for July 2019 to June 2020 |
| `mom` | headline monthly change, `mom_pct`; `null` for July 2019 only |
| `idxMonths` | the months on the current 2018/19 = 100 base, July 2019 onward |
| `food` | food index on that base, for chart 04 |
| `allItems` | headline index on that base, for chart 04 |
| `div` | the twelve divisions: weight, Sep-2023 YoY, Apr-2026 YoY, sorted by Sep-2023 |

Two rules the code follows, and the page says out loud:

- Monthly change starts in August 2019. July 2019 is the first month of the 2018/19 base and
  has no earlier month on the same base to compare with.
- Annual change starts in July 2020. A twelve-month change needs twelve months on one base,
  so the annual line is blank for July 2019 to June 2020. The two index families are never
  spliced; the shaded band on chart 01 marks exactly that stretch.

## Run it locally

```bash
python3 -m http.server 8000 --directory web
# then open http://localhost:8000/
```

Opening `web/index.html` directly in a browser works too.

## Rebuild the data block

After `data/cpi_fact.csv` changes:

```bash
python3 web/build_data.py --write     # rewrites var D in web/index.html
python3 web/build_data.py             # or print it and paste it in yourself
```

With the CSVs as they stand, `build_data.py --write` reproduces `web/index.html` byte for
byte, so the committed page and the committed data always agree.

## Publishing

The page is a static file served at `/inflation/` on the portfolio host. Deploying is a copy
of `web/index.html` to that path; nothing is compiled.
