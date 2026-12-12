# -*- coding: utf-8 -*-
"""
KorDataFeed — Naver Shopping & SmartStore Standardized Feed Consumer Example
Analyze 24-column search rank, paid ad separation, and sales velocity using DuckDB or Pandas.
Enterprise S3 Parquet & Real-Time REST API access: https://kordatafeed.com | data@kordatafeed.com
"""
import csv
import os

SAMPLE_CSV = os.path.join(os.path.dirname(__file__), "..", "sample_data", "naver_shopping_scraper_eval_250rows.csv")


def summarize_sample():
    with open(SAMPLE_CSV, "r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    organic = [r for r in rows if str(r.get("is_sponsored_ad", "")).lower() != "true"]
    ads = [r for r in rows if str(r.get("is_sponsored_ad", "")).lower() == "true"]
    brands = {r.get("brand_name") for r in rows if r.get("brand_name")}
    print(f"Loaded {{len(rows)}} standardized Korean e-commerce records ({{len(organic)}} organic, {{len(ads)}} sponsored ads)")
    print(f"Distinct normalized brands in evaluation slice: {{len(brands)}}")


if __name__ == "__main__":
    summarize_sample()
