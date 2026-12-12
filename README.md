# Naver Shopping Scraper, Crawler & Data API Alternative (`50M+ SKUs`) — KorDataFeed

[![Portal](https://img.shields.io/badge/Live_4--Table_Terminal-kordatafeed.com-0ea5e9?style=flat-square)](https://kordatafeed.com)
[![Schema](https://img.shields.io/badge/102--Field_Schema-REST_API_%26_Parquet-10b981?style=flat-square)](https://kordatafeed.com/schema.html)
[![Compliance](https://img.shields.io/badge/Compliance-Zero_PII_%C2%B7_KR_PIPA_%26_GDPR-f59e0b?style=flat-square)](https://kordatafeed.com/compliance.html)

Looking for a production-grade **Naver Shopping scraper**, **Naver crawler**, **Naver price monitoring** pipeline, or **Naver Shopping data API**?

Instead of maintaining fragile DIY headless scrapers and Korean residential proxy pools after Naver deprecated its legacy open shopping search endpoints, **[KorDataFeed](https://kordatafeed.com)** delivers **pre-cleaned, schema-enforced daily/hourly Zstd Parquet feeds (AWS S3 / Snowflake / GCS) and sub-second REST APIs** covering **50,000,000+ active South Korean retail SKUs** (`KRX: 035420` & `NYSE: CPNG`).

---

## Why Engineering Teams Switch from DIY Naver Scrapers to Managed Feeds

| Production Bottleneck | Fragile DIY Scraper / Generic Actor | KorDataFeed Managed Data & REST API |
| :--- | :--- | :--- |
| **Geo & Anti-Bot Firewalls** | Constant HTTP `418` / `429` blocks on non-Korean datacenter IPs | **99.9% SLA** turnkey S3 Parquet & JSON REST API delivery |
| **1-KRW Fake Price Traps** | Raw search cards mix `1 KRW` carrier/rental listings into min prices | Entity-cleaned `discounted_card_price_krw` & catalog floor validation |
| **Hidden NPay & Coupon Net Price** | Scrapers only see headline sticker price, missing 15–35% subsidies | Full **4-tier checkout waterfall** (instant markdown + stacked coupons + NPay points) |
| **Paid Ad vs. Organic Rank Contamination** | PowerLink / Shopping Ads (`ad=1`) pollute organic rank tracking | Explicit `is_sponsored_ad` boolean separating paid slots from organic SERP ranks |
| **Option-Level Stockouts** | Headline page says "In Stock" while top color/size variants are sold out | Exact child-variant remaining inventory (`variants_stock_breakdown_json`) |

---

## What's Inside This Repository

- [`sample_data/naver_shopping_scraper_eval_250rows.csv`](sample_data/naver_shopping_scraper_eval_250rows.csv) — **250 disjoint real production records** (24 standardized columns) capturing Korean keyword search rankings, `is_sponsored_ad` flags, SmartStore/BrandStore pricing, coupon/NPay badges, and trailing purchase velocity (`recent_purchase_velocity_cnt`).
- [`examples/query_naver_feed_client.py`](examples/query_naver_feed_client.py) — Zero-dependency Python consumer example for validating organic vs. sponsored shelf share.
- **Full 4-Table Suite (102 Fields):** Preview all 4 tables interactively at **https://kordatafeed.com** (`Cross-Marketplace Coupang vs. Naver Parity`, `SmartStore Option Stock`, `Coupon & NPay Net Price Waterfall`, and `Keyword Search Ads & Velocity`).

---

## 한국어 안내 (네이버 쇼핑 데이터 수집 · 크롤링 API 대안)

**KorDataFeed**는 자체 **네이버 쇼핑 크롤러(Naver Shopping Scraper)** 및 프록시 인프라를 직접 구축·유지보수할 필요 없이, **5,000만 개 이상의 한국 이커머스 SKU**(`네이버 쇼핑 데이터`, `스마트스토어 데이터셋`, `브랜드스토어 가격 모니터링`, `쿠팡 가격 비교 데이터`)를 표준화된 **Parquet 클라우드 피드 및 실시간 REST API**로 제공합니다.

## 中文说明（Naver 电商数据采集与实时商品价格监控 API）

针对跨境品牌、量化投研与比价系统对 **Naver 电商数据采集（Naver Shopping / SmartStore / BrandStore）** 与 **Coupang 跨平台同款比价** 的高频需求，**KorDataFeed** 提供免维护爬虫与代理池的企业级结构化数据流（支持 S3 / Snowflake 日更 Parquet 与实时 REST API，100% 公开商业商品数据，严格 Zero-PII 合规）。

- **Official Website & Live Terminal:** https://kordatafeed.com
- **102-Field Data Dictionary:** https://kordatafeed.com/schema.html
- **Enterprise PoC & Custom Scope Inquiries:** `data@kordatafeed.com`
