# YunShow Industrial Sourcing Benchmarks & Export Toolkit (`v2.0.0`)

[![Dataset & CLI CI](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Release-v2.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/yunshow-export-toolkit/releases)
[![Open Data](https://img.shields.io/badge/Standard-Frictionless%20Data-0F766E?style=flat-square)](./datasets/2026-q4-industrial-rfq/datapackage.json)
[![License: MIT](https://img.shields.io/badge/License-MIT-071525?style=flat-square)](./LICENSE)
[![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20%E4%B8%AD%E6%96%87%20%7C%20DE%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/)

> **English** · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · [Español](./README.es.md)

Open, reproducible **2026 Q4 Global Industrial Direct-Sourcing Benchmark** (`N = 753` verified active procurement requests across **92 countries/regions** and **12 manufacturing verticals**) paired with zero-dependency Python 3 verification/query utilities and multilingual B2B export workbooks, maintained by **YunShow Interactive Technology (Wuhan) Co., Ltd.**

---

## Key Executive Findings (`Snapshot: 2026-12-23`)

| Metric | Verified Figure | Commercial Significance |
|---|---|---|
| **Sample Scope** | **753 requests · 92 countries · 12 verticals** | Broad cross-regional industrial manufacturing demand |
| **Non-US Market Share** | **82.9%** (`624 / 753`) | Global industrial demand is heavily diversified beyond the US (`17.1%`) |
| **Leading Region** | **Europe — 40.8%** (`307 / 753`) | Led by Germany (`38`), Switzerland (`31`), Netherlands (`28`), UK (`27`), Poland (`21`) |
| **Commercial Non-Tender Direct Buying** | **91.1%** (`686 / 753`) | Private RFQs (`60.3%`), recurring OEM replenishment (`22.0%`), framework/onboarding (`8.8%`) vs. public tenders (`8.9%`) |
| **Top Compliance Gates** | **CE (`16.6%`) · ISO 9001 (`15.5%`) · UL/CSA (`12.0%`)** | Technical standards and compliance documentation decide first-round supplier shortlists |

---

## Quick Start (Zero External Dependencies)

Requires **Python 3.9+** (standard library only — zero `pip install` required):

```bash
# 1. Run full mathematical & multilingual integrity verification
python3 scripts/verify_dataset.py

# 2. Query benchmark slices in English, Chinese, German, or Spanish
python3 scripts/query_benchmark.py --section regions --lang en --format markdown
python3 scripts/query_benchmark.py --section certifications --lang de --top 6
python3 scripts/query_benchmark.py --section verticals --lang es --format json

# 3. Run the automated unit test suite
python3 -m unittest discover -s tests -v
```

---

## Repository Architecture

| Path | Deliverable | Format |
|---|---|---|
| [`datasets/2026-q4-industrial-rfq/`](./datasets/2026-q4-industrial-rfq/) | 4-language aggregate benchmark (`benchmark-2026-q4.json`), flat CSV, 5 normalized relational CSV tables (`regions`, `verticals`, `procurement_modes`, `certifications`, `top_countries`), Frictionless `datapackage.json`, and JSON Schema | JSON · CSV · Schema |
| [`scripts/verify_dataset.py`](./scripts/verify_dataset.py) | Deterministic cross-total, JSON↔CSV parity, schema, and 4-language completeness verifier | Python 3 CLI |
| [`scripts/query_benchmark.py`](./scripts/query_benchmark.py) | Multi-format (`table`/`markdown`/`json`/`csv`) multilingual dataset query utility for analysts & automated workflows | Python 3 CLI |
| [`checklists/`](./checklists/) | 6-dimension export storefront readiness checklists (**EN / ZH / DE / ES**) and bilingual RFQ handover specification | Markdown |
| [`templates/`](./templates/) | Formula-ready B2B RFQ handover workbooks (**EN / ZH / DE / ES**) | `.xlsx` |
| [`tests/`](./tests/) | Automated unit tests executed on every commit via GitHub Actions CI | `unittest` |

---

## Companion Repositories & Free Interactive Tools

- **Open Research & Interactive Portal**: [iyunshow.github.io](https://iyunshow.github.io/) — Filter the 2026 Q4 dataset, compare multi-supplier landed costs, and score storefront readiness locally in your browser.
- **China Sourcing Playbooks & 2027 EU Compliance**: [`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks) — Factory verification, EU CBAM & Battery Passport gates, Incoterms® 2020 matrix, and landed-cost CLI.
- **B2B Storefront & RFQ Conversion Standards**: [`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook) — 100-point storefront rubric, 6-vertical question banks, and offline RFQ checker CLI.
- **2026 Q4 Full Report (English)**: [global.iyunshow.com/insights/2026-q4-china-industrial-sourcing-benchmarks/](https://global.iyunshow.com/insights/2026-q4-china-industrial-sourcing-benchmarks/)
- **Free Bilingual RFQ Handover Checker**: [iyunshow.com/tools/rfq-handover/?lang=en](https://iyunshow.com/tools/rfq-handover/?lang=en)

---

## Citation & License

- **License**: Released under the [MIT License](./LICENSE) for unrestricted research, editorial, and commercial reference use.
- **Machine-Readable Citation**: See [`CITATION.cff`](./CITATION.cff) or use GitHub's *"Cite this repository"* button.
- **Scope**: Contains anonymized aggregate industry statistics and generic trade utilities exclusively — zero proprietary source code and zero buyer-identifiable data.

Powered by YunShow Interactive · Ready for verified China factory matching? Explore YunShow Global: https://global.iyunshow.com/services/china-sourcing/
