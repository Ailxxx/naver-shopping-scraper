# Naver Shopping 爬虫替代与韩国电商实时数据 API（5,000 万+ SKU）— KorDataFeed

> 🌐 **Language**: [English](./README.md) | **简体中文**

[![在线 API 控制台](https://img.shields.io/badge/API_控制台-注册送_30_免费试用点-0284c7?style=flat-square)](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=zh-CN)
[![OpenAPI 文档](https://img.shields.io/badge/OpenAPI_文档-5_大独立_Naver_接口-10b981?style=flat-square)](https://api.kordatafeed.com/docs)
[![Remote MCP](https://img.shields.io/badge/Remote_MCP-Streamable_HTTP-f59e0b?style=flat-square)](https://api.kordatafeed.com/mcp)
[![官方网站](https://img.shields.io/badge/官方网站-kordatafeed.com-0ea5e9?style=flat-square)](https://kordatafeed.com)
[![数据合规](https://img.shields.io/badge/数据合规-Zero_PII_%C2%B7_Non--MNPI-22c55e?style=flat-square)](https://kordatafeed.com/compliance)

面向跨境卖家、品牌控价（MAP）团队、比价 SaaS 与量化投研机构的 **韩国 Naver Shopping / SmartStore / BrandStore 实时数据 API** 与 **日更 Parquet 数仓**（覆盖 **5,000 万+ 活跃韩国零售 SKU**）。

> **2026-07-31 官方 `shop.json` 停服无损替代**：Naver Developers 官方旧版购物搜索接口（`/v1/search/shop.json`）已于 2026 年 7 月 31 日永久停服且不迁入 NAVER API HUB。无需再花重金折腾韩国住宅代理、接码与指纹浏览器硬刚 `HTTP 418`，直接使用 KorDataFeed 托管的 **5 大独立 REST API** 与 **Remote MCP Server** 即可稳定获取强类型结构化 JSON。

---

<!-- KDF_LIVE_BENCHMARK_ZH_START -->
## 实弹盲测对比 & 快速试用（无惧 2026-07-31 官方 API 停服）

> **2026-07-31 Naver 官方购物 Open API（`shop.json`）停服迁移提醒**：Naver 旧版官方购物搜索接口将于 **2026 年 7 月 31 日**永久停服。**KorDataFeed** 零停服影响，直连替代（精准区分 `is_ad` 广告位与自然排名，无 1,000 条截断上限，完整覆盖 SmartStore/BrandStore 深度字段）。

### 同题实弹盲测对比（真实 `brand.naver.com` 在售 SKU）

基于完全相同的 BrandStore 实盘商品（[`dailylike/5304266139`](https://brand.naver.com/dailylike/products/5304266139) 与 [`popofancy/11314548029`](https://brand.naver.com/popofancy/products/11314548029)）同题盲测对比：

| 生产核心能力 | KorDataFeed（实盘验真） | 常见 Naver 竞品抓取器（同题实测） |
| :--- | :--- | :--- |
| **`dailylike` 210 子规格精确库存** | **完整返回 210 / 210 个子规格**（`177` 个在售，逐项 `stock_quantity` 与加价） | **5 家中 0 家返回子规格**（`options: null`、仅汇总库存，或 `brand.naver.com` 直接 `HTTP 404`） |
| **`popofancy` 隐藏 `알림받기` 下载券** | **完整捕获**（`TALK_FRIEND` 3% 关注领券、满 `20,000 KRW` 门槛、`policy_no` 与有效期） | **5 家中 4 家漏抓**隐藏关注券（店铺数据为空、缺券字段或直接 `404`） |
| **7 档 NPay 净价 & 原生未清洗报文** | **完整 7 档 NPay 实付净价**（`12,900 -> 10,815 KRW`）+ **`include_raw=true`** 原生报文 0 加价 | 缺失 NPay 分档仅返标价；不支持无损原生上游 JSON 透传 |
| **计费与稳定性** | **仅 `HTTP 200` 扣费**（失败自动原子退点 · `180s` 同参缓存 `0` 扣费 · Direct API `$0` 启动费） | 高起步费（`$0.005/次`）、`$4.99–$10/1K` 多层叠加收费，或 30 天成功率仅 `65.6%` / 频繁超时 |

### 三大一键接入入口

- 🚀 **Direct REST API 自助控制台（注册送 30 免费试用点 · 0 启动费）**：[https://api.kordatafeed.com/app/?mode=register&tab=api&lang=zh-CN](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=zh-CN)
- 💳 **Apify Store 按结果计费（`$2.99–$3.99/1K`，`$0.0005` 固定启动费 — 仅为 `$0.005/GB` 竞品的 1/10）**：[https://apify.com/kordatafeed](https://apify.com/kordatafeed)
- 💬 **日 10 万~100 万+ QPD 批发价 / 发 1 条 SKU 链接 5 秒出原生 JSON 验货**：Telegram [`@shopee_naver_api`](https://t.me/shopee_naver_api) ｜ 邮箱 [`data@kordatafeed.com`](mailto:data@kordatafeed.com)
<!-- KDF_LIVE_BENCHMARK_ZH_END -->

---

## 一、实时 API 网关（`https://api.kordatafeed.com`）

前往 **[https://api.kordatafeed.com/app/?mode=register&tab=api&lang=zh-CN](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=zh-CN)** 邮箱验证注册即送 **30 免费试用点**（免绑卡），直接在线调试或通过 `X-API-Key` 调用以下 5 个独立端点：

| 接口路径（POST） | 模块定位 | 扣点 | 核心返回结构 |
| :--- | :--- | :---: | :--- |
| `/api/v1/naver/search` | **关键词搜索 & 广告分离** | 2 点/页 | 单页 40~80 条卡片，显式拆分 **`is_ad`（广告位 vs 自然排名）**、`nv_mid`、1P BrandStore 标记、折后价、评论数/评分与极速达 SLA |
| `/api/v1/naver/parity` | **跨平台同款比价** | 2 点/页 | 按 `catalog_id` 返回全网最低/最高价、竞争卖家数，以及 **Coupang（库胖）/ Gmarket / 11st / SSG / LotteON / SmartStore** 逐店报价 `sellers[]` |
| `/api/v1/naver/detail` | **单品详情 & 210+ 子规格库存** | 1 点/SKU | SmartStore / BrandStore 全量单品信息 + **全子规格（颜色/尺码/套装）精确实时余量 `variants[].stock_quantity`**、加价明细、评价分布及 `channel_uid` / `category_id` |
| `/api/v1/naver/benefits` | **常规券 & 7 档 NPay 实付净价** | 1 点/SKU | 常规最优券 + **完整 7 档 NPay 积分返还**（`base`、`paymoney`、`bankbook`、`membership`、`plcc_card`、`review_text`、`review_photo`）、信用卡活动与 **`net_effective_price_krw`** |
| `/api/v1/naver/mega-coupon` | **隐藏关注券 & 品牌大额券** | 1 点/SKU | 提取 **`TALK_FRIEND` / `NOTIFICATION_AGREE`（알림받기 关注领券）**、复购券、Plus 会员专享券与品牌日大额满减政策及起止有效期 |

### 核心计费与工程保障
- **仅 `HTTP 200 OK` 成功扣点**：上游偶发波动或超时返回 `503`/`504` 自动原子退点（**0 扣费**），`422` 参数校验失败同样 **0 扣费**。
- **180 秒同参缓存 0 扣费**：同一接口 180 秒内重复传入相同业务参数，直接命中边缘缓存（`X-Cache-Status: HIT`，`credits_charged: 0`）。
- **可选 `include_raw: true` 透传原生 Naver JSON**：全部 5 个接口均支持在同一计费内附加未清洗的原始上游 `raw` 报文，不另收点数；默认 `false` 可节省 80%+ 带宽。
- **1-hop 提速技巧**：首次调 `/detail` 拿回店铺的 21 位 `channel_uid` 和 `category_id` 本地缓存，后续调 `/detail`、`/benefits`、`/mega-coupon` 携带该参数即可 1 跳直出（约 1~2.5 秒）。

### 5 行 Python 快速联调

```python
import requests

H = {"X-API-Key": "kdf_live_YOUR_API_KEY", "Content-Type": "application/json"}
url = "https://brand.naver.com/dailylike/products/5304266139"

d = requests.post("https://api.kordatafeed.com/api/v1/naver/detail", headers=H, json={"url": url}, timeout=30).json()["data"]
b = requests.post("https://api.kordatafeed.com/api/v1/naver/benefits", headers=H, json={"url": url, "channel_uid": d["channel_uid"], "sale_price": d["sale_price_krw"], "category_id": d["category_id"]}, timeout=30).json()["data"]
print(f"在售规格: {d['variant_in_stock_count']}/{d['variant_total_count']} | 折后价: {d['sale_price_krw']:,} KRW | NPay 净到手价: {b['net_effective_price_krw']:,} KRW")
```

### AI Agent 一键接入 Remote MCP

如果你使用 **Cursor、Claude Desktop、Cline、n8n 或 Claude Code**，可直接连接远程 MCP 端点 `https://api.kordatafeed.com/mcp`（详情见专属 MCP 仓库 [Ailxxx/naver-shopping-mcp-server](https://github.com/Ailxxx/naver-shopping-mcp-server)）：

```json
{
  "mcpServers": {
    "kordatafeed-naver": {
      "type": "streamable-http",
      "url": "https://api.kordatafeed.com/mcp",
      "headers": {
        "X-API-Key": "kdf_live_YOUR_API_KEY"
      }
    }
  }
}
```

---

## 二、为什么团队放弃自建 Naver 爬虫改用 KorDataFeed？

| 生产环节痛点 | 自建脚本 / 韩国住宅代理常见深坑 | KorDataFeed 实时 API & Parquet 数仓 |
| :--- | :--- | :--- |
| **反爬与流量损耗** | 频繁触发 `HTTP 418` / 访问限制，重试把高价韩国代理流量放大 2~3 倍 | 全托管稳定契约，**仅 `200 OK` 扣点，失败自动秒退** |
| **1 韩元租借/合约陷阱** | 原始搜索卡片把 1 韩元合约机/租赁价混入最低价，严重污染比价模型 | 实体清洗后的标准价格字段与商品目录地板价校验 |
| **隐藏 15%~22% 真实实付价差** | 常规爬虫只拿标价，彻底漏掉 7 档 NPay 返点与 `알림받기` 关注隐藏券 | 独立 `/benefits` + `/mega-coupon` 拆解完整实付价格瀑布 |
| **广告位与自然排名混杂** | 付费推广卡片混入自然排序，SEO 监控数据失真 | 显式 `is_ad` / `is_sponsored_ad` 布尔标记精准拆离 |
| **210+ 子规格隐性断货** | 顶层显示 `SALE` 在售，实际热门色号/尺码早已 `stock_quantity: 0` | 全量输出 `variants[]` 逐选项实时余量与加价明细 |

---

## 三、本仓库内置真实评估样本与消费端脚本

- [`sample_data/naver_shopping_scraper_eval_250rows.csv`](./sample_data/naver_shopping_scraper_eval_250rows.csv) — **250 行独立零重叠真实生产评估样本**（24 个标准列），涵盖韩文关键词搜索排名、`is_sponsored_ad` 广告标记、SmartStore/BrandStore 报价、优惠券/NPay 标记及近 30 天销量热度（`recent_purchase_velocity_cnt`）。
- [`examples/query_naver_feed_client.py`](./examples/query_naver_feed_client.py) — 零第三方依赖 Python 示例脚本，演示自然位 vs 广告位占比分析。
- **完整 4 表 102 字段数据字典**：前往 [https://kordatafeed.com/schema](https://kordatafeed.com/schema) 在线预览全部 4 张表（跨平台 Coupang 比价、SmartStore 子规格库存、优惠券与 NPay 净价瀑布、关键词搜索广告与热度）。

---

## 四、官方入口、学术 DOI 存证与企业对接

- **在线 API 控制台（免费 30 试用点）**：[https://api.kordatafeed.com/app/](https://api.kordatafeed.com/app/?mode=register&tab=api&lang=zh-CN)
- **Swagger / OpenAPI 交互文档**：[https://api.kordatafeed.com/docs](https://api.kordatafeed.com/docs)
- **Remote MCP Server 开源仓**：[https://github.com/Ailxxx/naver-shopping-mcp-server](https://github.com/Ailxxx/naver-shopping-mcp-server)
- **官网中文 API 指南 & 官方网站**：[https://kordatafeed.com/zh/naver-crawler-api](https://kordatafeed.com/zh/naver-crawler-api) ｜ [https://kordatafeed.com](https://kordatafeed.com)
- **102 字段字典 & Zero-PII 合规说明**：[https://kordatafeed.com/schema](https://kordatafeed.com/schema) ｜ [https://kordatafeed.com/compliance](https://kordatafeed.com/compliance)
- **CERN Zenodo 国际永久 DOI 数据存证**：[`10.5281/zenodo.25132075`](https://doi.org/10.5281/zenodo.25132075) ｜ [`10.5281/zenodo.25132079`](https://doi.org/10.5281/zenodo.25132079)
- **企业大流量（日十万~百万级独享 QPS）与全量 S3 / Snowflake Parquet 日更数仓**：
  - 企业邮箱：[`data@kordatafeed.com`](mailto:data@kordatafeed.com)
  - Telegram 快速技术直连：[`@shopee_naver_api`](https://t.me/shopee_naver_api)
