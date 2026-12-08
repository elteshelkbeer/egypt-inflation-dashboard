#!/usr/bin/env python3
"""Rebuild the data block inside index.html from the repo's CSV tables.

The page carries one JSON object, `var D = {...};`, holding every number it draws.
This script regenerates that object from data/cpi_fact.csv and data/dim_category.csv
and either prints it or writes it back into index.html.

    python3 web/build_data.py            # print the JSON block
    python3 web/build_data.py --write    # rewrite the block inside web/index.html

Paths are resolved from this file, so it can be run from anywhere.
"""
import csv
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
FACT = ROOT / "data" / "cpi_fact.csv"
DIM = ROOT / "data" / "dim_category.csv"
PAGE = HERE / "index.html"


def month(d):
    return d[:7]


def num(x):
    return None if x in ("", None) else float(x)


def load():
    by_cat = {}
    for row in csv.DictReader(FACT.open()):
        by_cat.setdefault(row["category_id"], {})[month(row["date"])] = row
    dim = {r["category_id"]: r for r in csv.DictReader(DIM.open())}

    months = sorted(by_cat["ALL"])
    headline = by_cat["ALL"]
    idx_months = [m for m in months if headline[m]["base"].startswith("2018")]

    divisions = []
    for cid, r in dim.items():
        if cid == "ALL":
            continue
        divisions.append({
            "n": r["short_name"],
            "w": float(r["weight"]),
            "a": num(by_cat[cid]["2023-09"]["yoy_pct"]),
            "b": num(by_cat[cid]["2026-04"]["yoy_pct"]),
        })
    divisions.sort(key=lambda d: (-(d["a"] or 0), d["n"]))

    return {
        "months": months,
        "yoy": [num(headline[m]["yoy_pct"]) for m in months],
        "mom": [num(headline[m]["mom_pct"]) for m in months],
        "idxMonths": idx_months,
        "food": [round(num(by_cat["FOOD"][m]["index"]), 1) for m in idx_months],
        "allItems": [round(num(headline[m]["index"]), 1) for m in idx_months],
        "div": divisions,
    }


def main():
    block = "var D = " + json.dumps(load(), separators=(",", ":")) + ";"
    if "--write" in sys.argv:
        html = PAGE.read_text(encoding="utf-8")
        new, n = re.subn(r"var D = \{.*?\};", lambda _: block, html, count=1, flags=re.S)
        if n != 1:
            sys.exit("could not find the data block in index.html")
        PAGE.write_text(new, encoding="utf-8")
        print("rewrote the data block in", PAGE)
    else:
        print(block)


if __name__ == "__main__":
    main()
