# Category Management Lakehouse & Power BI Dashboard · Beverages (Brand 6)

![Azure Databricks](https://img.shields.io/badge/Azure_Databricks-Medallion_Lakehouse-FF3621?style=flat-square&logo=databricks&logoColor=white)
![Power BI](https://img.shields.io/badge/Power_BI-Star_Schema_%2B_26_DAX-F2C811?style=flat-square&logo=powerbi&logoColor=black)
![Python](https://img.shields.io/badge/Python-PySpark_%26_Pandas-3776AB?style=flat-square&logo=python&logoColor=white)
![Delta Lake](https://img.shields.io/badge/Delta_Lake-Idempotent_MERGE-00ADD8?style=flat-square)

End-to-end **Category Management (Catman)** analytics solution built on an **Azure Databricks Medallion architecture (Bronze → Silver → Gold)** feeding a 4-page **Power BI** executive dashboard (`.pbix`) and interactive HTML prototype.

![Medallion Architecture](docs/img/medallion_architecture.png)

## Executive Scorecard (2018 vs. 2019 · Figures in Thousands)

| KPI | Beverages Category 2018 | Beverages Category 2019 | YoY Var | Brand 6 (2018) | Brand 6 (2019) | YoY Var |
|---|---:|---:|---:|---:|---:|---:|
| **Value Sales ($K MXN)** | $1,342,166.22 | $1,494,555.58 | **+11.35%** | $616,320.07 | $678,369.02 | **+10.07%** |
| **Unit Sales (K)** | 91,032.36 | 99,268.95 | **+9.05%** | 38,137.93 | 40,975.11 | **+7.44%** |
| **Market Share — Value** | 100.00% | 100.00% | — | 45.92% | 45.39% | **-0.53 pp** |
| **Market Share — Units** | 100.00% | 100.00% | — | 41.89% | 41.28% | **-0.61 pp** |
| **Growth Contribution (Value)** | — | +11.35 pp | — | — | **+4.62 pp** | *(vs +6.39 pp Brand 1)* |
| **Average Price (MXN / unit)** | $14.74 | $15.06 | **+2.11%** | $16.16 | $16.56 | **+2.45%** |

![Gold KPIs Overview](docs/img/gold_kpis_overview.png)

## Critical Data Quality Audit (Silver Layer)

1. **Double-Counting Prevention (`TOTAL MERCADO`):** The raw source includes `PLAZA = 'TOTAL MERCADO'` (6,528 long rows) equal to `SUM(PLAZA 1..6)` with `0.00` discrepancy (`1.14e-13` float precision). Excluded from `silver_ventas` and retained in `bronze_ventas` as an automated reconciliation check.
2. **Granularity Preservation:** Repeated descriptive attribute keys with distinct sales represent distinct SKUs without a `SKU_ID`—preserved without destructive deduplication to maintain 100% reconciliation.
3. **Mixed Packaging Units:** Distinguished `ML` liquid formats from `GR` powder formats (`50 GR`, `70 GR`, `521 GR`, `2380 GR` in `POLVO`).
4. **Idempotent Reprocessing:** Partitioned Delta `replaceWhere` on `PERIODO`/`ANIO` in Silver and `MERGE INTO` on `(MARCA, ANIO)` in Gold guarantee zero duplicates on repeated job runs.

## Strategic Opportunities Identified for Brand 6

- **Defend Core `SPORT` Segment (-6.05 pp Share):** `SPORT` drives category growth (+14.05% value, +6.17 pp contribution) and represents 76.8% of Brand 6, yet Brand 6 grew only +5.78% value (+0.33% units), dropping from 83.48% to 77.43% share against lower-priced Brand 1 ($14.06 vs $16.37).
- **Accelerate Execution in Plaza 6 & Plaza 2 (68% of Category Growth):** Brand 6 lost -3.14 pp in Plaza 6 (38.46% → 35.32%); closing that gap represents +$10.1M incremental value.
- **Capture Flavor White Spaces:** Brand 6 holds only 12.49% share in #1 flavor **Moras** ($413.9M, +20.49%) and **0% presence** in **Frutas** ($171.1M, +8.54%) and **Coco** (+190.18%).
- **Rebalance Pack-Size Architecture:** Shift promotional spend from declining **600 ML** (-12.50% in Brand 6) toward booming **750 ML** (+154.70% category, only 33% Brand 6 share) and **500 ML** (+47.96% in Brand 6), while evaluating an entry-price **400 ML** SKU ($9.28, +87.47%).

## Repository Structure

```text
├── notebooks/
│   ├── catman_medallion_pipeline.ipynb   # Executed PySpark + Delta Lake notebook
│   └── catman_medallion_pipeline.html    # Exported HTML notebook
├── powerbi/
│   ├── Catman_Marca6.pbix                # Complete 4-page Power BI dashboard (embedded model)
│   ├── dax_measures.dax                  # 26 formatted DAX measures
│   └── dashboard_preview.html            # Interactive web prototype (Chart.js + Tailwind)
├── data/
│   ├── silver_ventas_clean.csv           # 39,168 clean long-format records
│   └── gold_kpis_marca.csv               # Brand x Year Gold KPI mart
├── src/
│   └── validate_gold_kpis.py             # Local Python validation script
└── docs/img/                             # Architecture & KPI visuals
```

## Author

**Wembley Emmanuel Ibarra Tepato** · Data Science, BI & Quantitative Analytics
