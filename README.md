<div align="center">

<a href="https://www.amazon.com/dp/B0HW2NZ1LL"><img src="docs/images/cover.jpg" alt="Mastering Microsoft Fabric and Fabric IQ, cover" width="240"></a>

# Mastering Microsoft Fabric and Fabric IQ

**The Complete Guide to Unified Analytics, Data Engineering, Real-Time Intelligence, and AI Agents**

Companion code for the book by **Khokan Sarkar** · January 2027 edition · Data & AI Mastering Series, Book 2

[**Kindle eBook on Amazon**](https://www.amazon.com/dp/B0HW2NZ1LL)

</div>

---

## About the book

Microsoft Fabric puts data engineering, warehousing, real-time analytics, databases, data science and Power BI on one copy of data in OneLake. Fabric IQ adds the business meaning that AI agents need. The book follows one company, Harborline Grocers, through 20 chapters and 20 labs, and builds a complete, governed data and AI platform from an empty workspace.

This repository holds every code listing from the book, and the same code assembled into the finished Harborline platform.

## What you will build

- A medallion lakehouse (bronze, silver, gold) fed by files, open mirroring and a nightly pipeline
- Materialized lake views and a Python data-quality check
- A finance star schema in Fabric Data Warehouse, and a loyalty database in SQL database in Fabric
- A real-time cold-chain stream: freezer sensors, an Eventhouse, a dashboard and an Activator alert
- A Direct Lake semantic model with DAX measures, a calculation group and row-level security
- A demand forecast trained with MLflow and scored with PREDICT
- A data agent, "Ask Harborline", grounded in the semantic model and the Eventhouse
- OneLake security, Terraform, fabric-cicd and Fabric CLI automation around all of it

<p align="center"><img src="docs/images/figure-1-3-platform-at-a-glance.png" alt="Four sources flow through Fabric to four answers" width="760"><br>
<em>Figure 1-3. Harborline's platform at a glance: sources, Fabric workloads and the four requests</em></p>

<p align="center"><img src="docs/images/figure-4-2-medallion-flow.png" alt="Bronze, silver and gold lakehouses" width="760"><br>
<em>Figure 4-2. Harborline's medallion flow</em></p>

<p align="center"><img src="docs/images/figure-17-3-data-agent.png" alt="How the data agent answers a question" width="760"><br>
<em>Figure 17-3. How a data agent answers a question</em></p>

<p align="center"><a href="https://www.amazon.com/dp/B0HW2NZ1LL"><b>Get the book: Kindle eBook on Amazon</b></a></p>

---

## What is in this repository

| Folder | What it holds |
|---|---|
| [`chapters/`](chapters/) | All 110 listings, exactly as printed, one file each, named by section number or by lab and step. [`chapters/README.md`](chapters/README.md) is the index. |
| [`harborline/`](harborline/) | The finished Harborline platform: the listings assembled into notebooks, SQL scripts, KQL, DAX and automation files, one per Fabric item. [`harborline/README.md`](harborline/README.md) maps each file to its Fabric item and lab. |
| [`tests/`](tests/) | Local tests that run the Python and Spark code on open-source tools and check the numbers the book prints. |
| [`ERRATA.md`](ERRATA.md) | Corrections to printed listings, what was added, and what has and has not been tested. |

## Requirements

**To follow the book in Fabric:**

- A Microsoft Fabric capacity (a trial, or an F2 or larger) and a workspace you can create items in
- For Chapter 2 and Chapter 19: the Fabric Administrator role and a second test account
- For Chapters 17 and 18: Fabric IQ and Copilot enabled in the tenant
- Optional, on your own computer: Python 3.10 or later, the Fabric CLI (`pip install ms-fabric-cli`), VS Code with the Fabric extensions, and Terraform

**To run the local tests:** Python 3.11 or 3.12, Java 17, and the packages in `requirements-dev.txt`.

## Run it

**In Fabric**, follow the labs in order. Each lab says which item to create; [`harborline/README.md`](harborline/README.md) lists the file to paste or import for each one. In short:

1. Create the workspace `Harborline-Dev` and the lakehouses `hl_bronze`, `hl_silver` and `hl_gold` (Labs 1, 3 and 4).
2. Run `harborline/lakehouse/nb_bronze_seed.py` to create the sample data: 120 stores, 200,000 sales over 14 days and a 5,000-row supplier price list.
3. Run `nb_silver_pos.py`, then `nb_gold_daily_sales.py`, and schedule both in the pipeline `pl_nightly_load` (Lab 5).
4. Continue chapter by chapter: mirroring, materialized lake views, warehouse, SQL database, real-time, semantic model, forecast, data agent, security and CI/CD.

**Locally**, to check the code:

```bash
git clone https://github.com/khokansarkar-books/fabric-unified-analytics-book.git
cd fabric-unified-analytics-book
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
```

## Expected results

These are the numbers the labs print, and the local tests check them:

| Lab | Check | Expected |
|---|---|---|
| 1 | Stores by region | 4 regions, 30 stores each |
| 3 | Point-of-sale rows | 200,000 rows over 14 days |
| 4 | Silver row count after a second run | unchanged (the merge is idempotent) |
| 6 | Supplier prices after the dataflow | 4,949 rows (51 zero-cost rows removed) |
| 7 | Mirrored orders by status | 985 placed, 10 collected |
| 9 | Notebook gold vs materialized lake view | difference 0.00 |
| 9 | `suggested_price(2.10, 35)` | 3.23 |
| 11 | Loyalty orders by status | 1,990 placed, 10 collected |
| 11 | Nearest products to whole milk | semi-skimmed milk, oat drink, butter |
| 12 | Freezer readings sent | 4,800; only freezer 37-1 goes above -15 °C |
| 16 | Forecast rows | 120, one per store |

## Clean up

Fabric capacity costs money while it runs. When you finish a session, **pause the capacity** in the Azure portal (pay-as-you-go F SKUs), or let the trial lapse. To remove everything, delete the workspaces `Harborline-Dev` and `Harborline-Test`; that deletes their lakehouses, warehouse, databases, Eventhouse, models and agents. Remove the Entra test user and the `hl-region-north` group if you created them for Lab 19.

---

## On the website

- [Posts from this book](https://khokansarkar-books.github.io/books/fabric-unified-analytics/#posts): short, practical fixes for real problems

## Also in the Data & AI Mastering Series

1. [Mastering ClickHouse](https://www.amazon.com/dp/B0HW34T51Z)
2. **Mastering Microsoft Fabric and Fabric IQ** (this book)
3. [Mastering DuckDB and MotherDuck](https://www.amazon.com/dp/B0HWZZ7B24)
4. [Mastering Enterprise Ontology and Knowledge Graphs](https://www.amazon.com/dp/B0HX15Z84L)

[See all books by Khokan Sarkar on Amazon](https://www.amazon.com/s?k=Khokan+Sarkar+Mastering)

## Licence

The code in this repository is under the [MIT licence](LICENSE). The book's text, diagrams and cover, including everything in `docs/images/`, are © Khokan Sarkar, all rights reserved.

Microsoft, Microsoft Fabric, Power BI and Azure are trademarks of the Microsoft group of companies. This is an independent project, not affiliated with or endorsed by Microsoft.

Found a problem? [Open an issue](https://github.com/khokansarkar-books/fabric-unified-analytics-book/issues) with the section number and the error message.
