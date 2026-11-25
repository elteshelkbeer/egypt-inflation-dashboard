"""
Rebuild data/cpi_fact.csv and data/dim_category.csv from the Central Bank of Egypt's
"CPI - Monthly - All Years" workbook (source: CAPMAS, urban Egypt).

Download the workbook first:
  CBE -> Economic Research -> Time Series -> Inflation -> CPI (All Years)
  https://www.cbe.org.eg/en/economic-research/time-series (Inflation -> CPI)

Then:  python scripts/parse_cbe_cpi.py path/to/cpi--monthly_.xls
"""
import re
import sys

import pandas as pd

CMAP = {
    'All Items': ('ALL', 'All Items (headline)', 'Headline'),
    'Food & Non- Alcoholic Beverages': ('FOOD', 'Food & Non-Alcoholic Beverages', 'Food & drink'),
    'Tobacco': ('TOBACCO', 'Alcoholic Beverages & Tobacco', 'Alcohol & tobacco'),
    'Alcoholic Beverages, Tobacco & Narcotics': ('TOBACCO', 'Alcoholic Beverages & Tobacco', 'Alcohol & tobacco'),
    'Clothing & Footwear': ('CLOTHING', 'Clothing & Footwear', 'Clothing'),
    'Housing, Water, Electricity & Fuels': ('HOUSING', 'Housing, Water, Electricity & Fuels', 'Housing & utilities'),
    'Housing, Water, Electricity, Gas & Other Fuel': ('HOUSING', 'Housing, Water, Electricity & Fuels', 'Housing & utilities'),
    'Furnishings, Household Equipment & Routine Maintainance of the House': ('FURNISH', 'Furnishings & Household Equipment', 'Furnishings'),
    'Furnishings, Household Equipment & Routine Maintenance of the House': ('FURNISH', 'Furnishings & Household Equipment', 'Furnishings'),
    'Health': ('HEALTH', 'Health', 'Health'),
    'Transport': ('TRANSPORT', 'Transport', 'Transport'),
    'Communications': ('COMMS', 'Communications', 'Communications'),
    'Culture & Recreation': ('RECREATION', 'Culture & Recreation', 'Recreation'),
    'Education': ('EDUCATION', 'Education', 'Education'),
    'Restaurants & Hotels': ('RESTAURANTS', 'Restaurants & Hotels', 'Restaurants & hotels'),
    'Restaurants& Hotels': ('RESTAURANTS', 'Restaurants & Hotels', 'Restaurants & hotels'),
    'Miscellaneous Goods & Services': ('MISC', 'Miscellaneous Goods & Services', 'Miscellaneous'),
}

def main(path):
    xl = pd.ExcelFile(path)
    rows, wrows = [], []
    for sheet in xl.sheet_names:
        y1 = int(sheet[:4])
        months = [(y1, m) for m in range(7, 13)] + [(y1 + 1, m) for m in range(1, 7)]
        df = xl.parse(sheet, header=None)
        base = re.search(r'\(([^)]*=\s*100)\)', str(df.iloc[0, 1])).group(1).replace(' ', '')
        for r in range(2, df.shape[0]):
            cat = df.iloc[r, 1]
            if pd.isna(cat) or 'Source' in str(cat):
                break
            cat = re.sub(r'\s+', ' ', str(cat)).strip()
            if cat not in CMAP:
                continue
            weight = pd.to_numeric(df.iloc[r, 2], errors='coerce')
            vals = pd.to_numeric(df.iloc[r, 3:3 + 12], errors='coerce')
            for (yy, mm), v in zip(months, vals):
                if pd.notna(v):
                    rows.append({'date': f'{yy}-{mm:02d}-01', 'category': cat,
                                 'base': base, 'index': float(v)})
            wrows.append({'base': base, 'category': cat,
                          'weight': float(weight) if pd.notna(weight) else None})

    cpi = pd.DataFrame(rows).drop_duplicates(subset=['date', 'category'], keep='last')
    cpi['date'] = pd.to_datetime(cpi['date'])
    cpi['category_id'] = cpi['category'].map(lambda c: CMAP[c][0])
    cpi['category_name'] = cpi['category'].map(lambda c: CMAP[c][1])
    cpi = cpi[cpi['date'] >= '2010-07-01']

    full = pd.date_range(cpi['date'].min(), cpi['date'].max(), freq='MS')
    out = []
    for cid, g in cpi.groupby('category_id'):
        g = g.set_index('date').reindex(full)
        g.index.name = 'date'
        g['category_id'] = cid
        g['category_name'] = g['category_name'].ffill().bfill()
        g['base'] = g['base'].ffill().bfill()
        g['mom_pct'] = ((g['index'] / g['index'].shift(1) - 1) * 100).where(
            g['base'] == g['base'].shift(1))
        g['yoy_pct'] = ((g['index'] / g['index'].shift(12) - 1) * 100).where(
            g['base'] == g['base'].shift(12))
        out.append(g.reset_index())
    fact = (pd.concat(out, ignore_index=True).dropna(subset=['index'])
            .sort_values(['category_id', 'date']).reset_index(drop=True))
    fact['mom_pct'] = fact['mom_pct'].round(2)
    fact['yoy_pct'] = fact['yoy_pct'].round(2)
    fact = fact[['date', 'category_id', 'category_name', 'base', 'index', 'mom_pct', 'yoy_pct']]
    fact.to_csv('data/cpi_fact.csv', index=False)

    w = pd.DataFrame(wrows)
    w = w[w['category'].isin(CMAP)].copy()
    w['category_id'] = w['category'].map(lambda c: CMAP[c][0])
    w['category_name'] = w['category'].map(lambda c: CMAP[c][1])
    wts = (w[w['base'] == '2018/2019=100'].dropna(subset=['weight'])
           .groupby(['category_id', 'category_name'], as_index=False)['weight'].last())
    wts['short_name'] = wts['category_id'].map({v[0]: v[2] for v in CMAP.values()})
    wts = wts[['category_id', 'category_name', 'short_name', 'weight']]
    wts.to_csv('data/dim_category.csv', index=False)

    assert len(wts) == 13 and abs(wts[wts.category_id != 'ALL']['weight'].sum() - 100) < 0.01
    print(f'wrote data/cpi_fact.csv ({len(fact)} rows) and data/dim_category.csv ({len(wts)} rows)')

if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'cpi--monthly_.xls')
