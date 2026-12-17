# Naver Shopping Scraper & Real-Time API (`50M+ SKUs`) — KorDataFeed

> 🌐 **Language**: **English** | [**简体中文文档 (README_ZH.md)**](./README_ZH.md)

[![Live API Console](https://img.shields.io/badge/Live_API_Console-30_Free_Trial_Credits-0284c7?style=flat-square)](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)
[![OpenAPI Docs](https://img.shields.io/badge/OpenAPI_Docs-5_Naver_Endpoints-10b981?style=flat-square)](https://api.kordatafeed.com/docs)
[![Portal](https://img.shields.io/badge/Portal-kordatafeed.com-0ea5e9?style=flat-square)](https://kordatafeed.com)
[![Compliance](https://img.shields.io/badge/Compliance-Zero_PII_%C2%B7_Non--MNPI-22c55e?style=flat-square)](https://kordatafeed.com/compliance.html)
[![Apify Store](https://img.shields.io/badge/Apify_Store-5_Naver_Actors-ff9013?style=flat-square)](https://apify.com/kordatafeed)
[![Telegram Bot](https://img.shields.io/badge/Telegram_Bot-Naver_API_Guide-26A5E4?style=flat-square)](https://t.me/navershoppingbot)

Structured **Naver Shopping API**, **Naver SmartStore API**, and daily Parquet feeds covering **50,000,000+ active South Korean retail SKUs** (`KRX: 035420` & `NYSE: CPNG`). Built for pricing teams, cross-border sellers, and research engineers who need reliable **Naver scraper / Naver crawler** output without maintaining custom extraction pipelines.

---

<!-- KDF_LIVE_BENCHMARK_START -->
## Live Benchmark & Quick Try (2026-07-31 Naver API Sunset Ready)

> **2026-07-31 Naver Official Shopping Open API (`shop.json`) Sunset Notice:** Naver's legacy Shopping Search Open API shuts down permanently on **July 31, 2026**. **KorDataFeed** is unaffected and provides a zero-downtime drop-in replacement (organic vs. `is_ad` ranking, no 1,000-item cap, plus full SmartStore/BrandStore depth).

### Live Blind Benchmark (`brand.naver.com` Production SKUs)

Tested head-to-head on identical live BrandStore SKUs ([`dailylike/5304266139`](https://brand.naver.com/dailylike/products/5304266139) & [`popofancy/11314548029`](https://brand.naver.com/popofancy/products/11314548029)):

| Production Capability | KorDataFeed (Live Verified) | Common Naver Scrapers (Blind-Tested) |
| :--- | :--- | :--- |
| **210-Option Variant Stock (`dailylike`)** | **210 / 210 exact child SKUs** (`177` in stock, per-option `stock_quantity` & `addon_price_krw`) | **0 / 5 returned variants** (`options: null`, coarse total only, or `HTTP 404` on `brand.naver.com`) |
| **Hidden `알림받기` Voucher (`popofancy`)** | **Captured** (`TALK_FRIEND` 3% downloadable coupon, `20,000 KRW` min spend, `policy_no`, expiry) | **4 / 5 missed** hidden follower coupons (empty store data, missing fields, or `HTTP 404`) |
| **7-Tier NPay Net Price & Raw JSON** | **Full 7-tier NPay waterfall** (`12,900 -> 10,815 KRW` net) + **`include_raw=true`** unmodified JSON (`0` surcharge) | Missing NPay tiers / sticker price only; no unmodified raw upstream JSON passthrough |
| **Billing & Reliability** | **Charge only on `HTTP 200`** (auto-refund on failure · `180s` cache `0` cost · `$0` Direct API start fee) | High start fees (`$0.005/run`), `$4.99-$10/1K` stacked surcharges, or `65.6%` 30-day success / timeouts |

### Quick Try & Instant Onboarding

- 🚀 **Direct REST API (30 Free Trial Credits · Zero Start Fee):** [https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)
- 💳 **Pay-Per-Event on Apify (`$2.99–$3.99/1K`, `$0.0005` flat start — 10x lower than `$0.005/GB` actors):** [https://apify.com/kordatafeed](https://apify.com/kordatafeed)
- 💬 **100K–1M+ QPD Volume Pricing / 5-Sec Raw JSON Proof (Send 1 SKU URL):** Telegram [`@shopee_naver_api`](https://t.me/shopee_naver_api) | Email [`data@kordatafeed.com`](mailto:data@kordatafeed.com)
<!-- KDF_LIVE_BENCHMARK_END -->

---

## Live Real-Time API Console (`api.kordatafeed.com`)

Need live JSON instead of static snapshots? **[KorDataFeed Real-Time Naver API Console](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en)** exposes **5 independent HTTP endpoints** for production Naver Shopping, SmartStore (3P), BrandStore (1P), and cross-marketplace pricing workflows:

| Endpoint | Module | Key Structured Output |
| :--- | :--- | :--- |
| `POST /api/v1/naver/search` | **Keyword Search & Ads** | Organic SERP ranks, paid sponsored ad flags (`is_sponsored_ad`), card prices, review & order counts |
| `POST /api/v1/naver/parity` | **Cross-Marketplace Parity** | Catalog-matched live prices & seller offers across Naver, Coupang, Gmarket, 11st, SSG & LotteON |
| `POST /api/v1/naver/detail` | **Variant Stock Detail** | SmartStore & BrandStore SKU details, full child-option (color/size) exact stock quantities & shipping |
| `POST /api/v1/naver/benefits` | **Regular Coupons & 7-Tier NPay** | Downloadable coupons, 7-tier Naver Pay (NPay) point breakdown, card promos & buyer net effective price |
| `POST /api/v1/naver/mega-coupon` | **Hidden Mega Coupons** | Store-follow / brand event mega coupons, spend thresholds & validity windows |

- **Free Trial Console:** Register with email verification at **https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en** to receive **30 free trial credits** and test all 5 endpoints directly in the browser or via API key.
- **Interactive OpenAPI / Swagger Docs:** **https://api.kordatafeed.com/docs**
- **Apify Official Store (5 Managed Actors):** Run no-code or scheduled extractions directly at **https://apify.com/kordatafeed**
- **Telegram Self-Serve Bots & Live Channel:** English Bot **https://t.me/navershoppingbot** · Chinese Bot **https://t.me/naverdatabot** · Live Channel **https://t.me/naver_api_data**
- **Billing & Cache Rules:** **Charge only on `200 OK`** — failed upstream calls trigger automatic instant credit refund. Repeated calls with identical parameters within **180s** hit cache at **0 credits** (`X-Cache-Status: HIT`).
- **Quick Python Example (`requests.post`):**

```python
import requests

resp = requests.post(
    "https://api.kordatafeed.com/api/v1/naver/detail",
    headers={"X-API-Key": "kdf_live_YOUR_API_KEY"},
    json={"url": "https://brand.naver.com/dailylike/products/5304266139"},
    timeout=30,
).json()
print(resp["data"]["sale_price_krw"], resp["data"]["total_stock"], resp["credits_charged"])
```

---

## Why Teams Use KorDataFeed Instead of DIY Naver Scrapers

| Data Requirement | Typical DIY Script Pitfall | KorDataFeed Real-Time API & Parquet Feeds |
| :--- | :--- | :--- |
| **Maintenance & Uptime** | Frequent breakage when storefront schemas or endpoints shift | Stable JSON contract across 5 endpoints; charge only on `200 OK` |
| **1-KRW Rental / Carrier Listings** | Raw search cards mix `1 KRW` carrier/rental traps into floor prices | Entity-cleaned `discounted_card_price_krw` and catalog floor validation |
| **Coupons, Mega Coupons & 7-Tier NPay** | Headline price misses 15–35% checkout subsidies | Separate `/benefits` and `/mega-coupon` endpoints returning full net-price math |
| **Paid Ads vs. Organic SERP Rank** | Sponsored shopping ads mix into organic rank tracking | Explicit `is_sponsored_ad` boolean separating paid slots from organic ranks |
| **Child-Option Stockouts** | Listing shows "In Stock" while top color/size variants are sold out | Option-level remaining stock (`variants_stock_breakdown_json` / `variants[]`) |

---

## Included Evaluation Sample & Client Script

- [`sample_data/naver_shopping_scraper_eval_250rows.csv`](sample_data/naver_shopping_scraper_eval_250rows.csv) — **250 disjoint production records** (24 standardized columns) covering Korean keyword search rankings, `is_sponsored_ad` flags, SmartStore/BrandStore prices, coupon/NPay badges, and trailing purchase velocity (`recent_purchase_velocity_cnt`).
- [`examples/query_naver_feed_client.py`](examples/query_naver_feed_client.py) — Lightweight Python consumer example for checking organic vs. sponsored shelf share.
- **Full 4-Table Schema (102 Fields):** Preview all 4 tables at **https://kordatafeed.com** (`Cross-Marketplace Coupang vs. Naver Parity`, `SmartStore Option Stock`, `Coupon & NPay Net Price Waterfall`, and `Keyword Search Ads & Velocity`).

---

## 한국어 안내 (네이버 쇼핑 크롤링 API · 데이터 수집)

**KorDataFeed**는 자체 **네이버 쇼핑 크롤러(Naver Shopping Scraper)**를 직접 구축·유지보수할 필요 없이, **5,000만 개 이상의 한국 이커머스 SKU**(`네이버 쇼핑 데이터`, `스마트스토어 데이터`, `브랜드스토어 옵션 재고`, `쿠팡 가격 비교`)를 **5개 독립 실시간 HTTP API**(`https://api.kordatafeed.com/app/`)와 일간 **Parquet 데이터 피드**로 제공합니다. 이메일 인증 가입 시 **무료 30 크레딧**이 지급되며, **`200 OK` 성공 응답 시에만 과금**(실패 자동 환불, 180초 동일 파라미터 캐시 0 과금)됩니다.

## 中文说明（Naver 爬虫 API 与韩国电商实时价格/库存数据）

针对跨境卖家、品牌控价与投研团队对 **Naver 爬虫（Naver Shopping / SmartStore / BrandStore）** 与 **Coupang 跨平台同款比价** 的实时调用与批量采集需求，**KorDataFeed** 现已开放 5 大独立实时接口（搜索、跨平台比价、全规格精确库存详情、常规券与 7 档 NPay 净价、隐藏大额券）：前往 **https://api.kordatafeed.com/app/?mode=register&tab=api&lang=en** 邮箱验证即送 **30 试用点**在线调试，仅 `200 OK` 扣点、失败自动退点、180 秒同参缓存 0 扣费。大批量 S3 / Snowflake 日更 Parquet 与高并发 QPS 请联系 `data@kordatafeed.com`。

---

## Official Links, Schema & Citations

- **Live API Console (30 Free Trial Credits):** https://api.kordatafeed.com/app/
- **OpenAPI / Swagger Reference:** https://api.kordatafeed.com/docs
- **Apify Official Store (5 Naver Actors):** https://apify.com/kordatafeed
- **Telegram Bots & Live Data Channel:** https://t.me/navershoppingbot (EN) · https://t.me/naverdatabot (ZH) · https://t.me/naver_api_data (Channel)
- **Official Portal & Live 4-Table Preview:** https://kordatafeed.com
- **Naver Shopping API Guide (EN / ZH):** https://kordatafeed.com/naver-shopping-api.html · https://kordatafeed.com/zh/naver-crawler-api.html
- **102-Field Data Dictionary & Compliance (Zero PII / Non-MNPI):** https://kordatafeed.com/schema.html · https://kordatafeed.com/compliance.html
- **CERN Zenodo Permanent DOIs:** [`10.5281/zenodo.25132075`](https://doi.org/10.5281/zenodo.25132075) · [`10.5281/zenodo.25132079`](https://doi.org/10.5281/zenodo.25132079)
- **Enterprise Bulk Parquet (S3 / Snowflake) & Custom QPS:** `data@kordatafeed.com` (custom licensing scoped by coverage, cadence, and QPS)

*Keywords: naver scraper, naver api, naver shopping api, naver smartstore api, naver crawler, Naver 爬虫 API, 네이버 쇼핑 크롤링 API, 스마트스토어 데이터.*
