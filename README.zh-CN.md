# 云秀互动 · 全球工业直采公开基准数据集与外贸实用工具包（`v2.0.0`）

[![Dataset & CLI CI](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/版本-v2.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/yunshow-export-toolkit/releases)
[![Open Data](https://img.shields.io/badge/数据标准-Frictionless%20Data-0F766E?style=flat-square)](./datasets/2026-q4-industrial-rfq/datapackage.json)
[![License: MIT](https://img.shields.io/badge/开源协议-MIT-071525?style=flat-square)](./LICENSE)
[![Languages](https://img.shields.io/badge/语种-EN%20%7C%20简体中文%20%7C%20DE%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/zh/)

> [English](./README.md) · **简体中文** · [Deutsch](./README.de.md) · [Español](./README.es.md)

由 **云秀互动科技（武汉）有限公司（YunShow Interactive）** 维护的 **2026 Q4 全球工业直采需求脱敏聚合基准数据集**（快照样本 `N = 753`，覆盖 **92 个国家与地区**、**12 大制造行业**），配套零依赖 Python 3 数据核验与切片查询工具、四语外贸检查清单及可编辑 Excel 交接工作簿，供制造出口企业、外贸管理团队与行业研究机构免费复用。

---

## 核心数据发现（快照日期：`2026-12-23`）

| 维度 | 核验统计结果 | 商业洞察 |
|---|---|---|
| **覆盖范围** | **753 条活跃在采需求 · 92 国/地区 · 12 大制造赛道** | 覆盖机械、新能源储能、五金阀门、纺织工装、化工医械等核心工业品 |
| **非美市场占比** | **82.9%**（`624 / 753`） | 全球工业买方需求高度多元，美国占 `17.1%`，非美高信用市场空间广阔 |
| **全球第一大区** | **欧洲 — 40.8%**（`307 / 753`） | 德国（`38`）、瑞士（`31`）、荷兰（`28`）、英国（`27`）、波兰（`21`）领跑 |
| **商业非招标直采** | **91.1%**（`686 / 753`） | 企业私营直采 RFQ（`60.3%`）、常年 OEM 补库（`22.0%`）、长协入库（`8.8%`），公开招标仅 `8.9%` |
| **高频准入认证** | **CE（`16.6%`）· ISO 9001（`15.5%`）· UL/CSA（`12.0%`）** | 工程合规与有效认证决定工厂能否进入海外采购首轮短名单 |

---

## 快速上手（零第三方依赖）

仅需 **Python 3.9+**（纯标准库，无需 `pip install`）：

```bash
# 1. 运行全量数学口径与四语完整性核验
python3 scripts/verify_dataset.py

# 2. 按中文/英文/德文/西文切片查询基准统计
python3 scripts/query_benchmark.py --section regions --lang zh --format markdown
python3 scripts/query_benchmark.py --section certifications --lang zh --top 6
python3 scripts/query_benchmark.py --section verticals --lang zh --format json

# 3. 执行完整自动化单元测试
python3 -m unittest discover -s tests -v
```

---

## 仓库目录结构

| 路径 | 交付内容 | 格式 |
|---|---|---|
| [`datasets/2026-q4-industrial-rfq/`](./datasets/2026-q4-industrial-rfq/) | 四语聚合基准 `benchmark-2026-q4.json`、宽表 CSV、5 张规范化关系表（地区/行业/采购模式/认证门槛/Top 20 国家）、Frictionless `datapackage.json` 与 JSON Schema | JSON · CSV · Schema |
| [`scripts/verify_dataset.py`](./scripts/verify_dataset.py) | 自动化交叉加总校验、JSON 与 CSV 一致性核验及四语字段完整性检查 | Python 3 CLI |
| [`scripts/query_benchmark.py`](./scripts/query_benchmark.py) | 多格式（`table`/`markdown`/`json`/`csv`）四语统计切片查询工具，兼容 Excel/BI 与自动化工作流 | Python 3 CLI |
| [`checklists/`](./checklists/) | 外贸独立站 6 维自检清单（**中 / 英 / 德 / 西**完整版）与中英 B2B 询盘交接字段表 | Markdown |
| [`templates/`](./templates/) | 四语独立版本可编辑 B2B 询盘交接 Excel 工作簿（含自动统计公式） | `.xlsx` |
| [`tests/`](./tests/) | 接入 GitHub Actions 持续集成的自动化测试套件 | `unittest` |

---

## 配套开源仓与在线免费工具

- **云秀开放研究与外贸交互门户（中文版）**：[iyunshow.github.io/zh/](https://iyunshow.github.io/zh/) — 浏览器本地筛选 Q4 数据、测算多厂到岸成本与评估独立站得分。
- **中国工业直采与 2027 欧盟合规实操仓**：[`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks) — 审厂清单、EU CBAM 50 吨门槛与电池护照、Incoterms® 2020 与比价工具。
- **外贸独立站转化与询盘交接标准仓**：[`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook) — 100 分独立站评估细则、6 行业询盘题库与离线校验脚本。
- **2026 Q4 全球工业直采需求观察报告（中文完整版）**：[overseas.iyunshow.com/report-2026-q4-industrial-rfq.html](https://overseas.iyunshow.com/report-2026-q4-industrial-rfq.html)
- **工厂英文独立站 6 维免费自测**：[overseas.iyunshow.com/tools-website-audit.html](https://overseas.iyunshow.com/tools-website-audit.html)
- **制造业询盘交接完整性检测（中/英）**：[iyunshow.com/tools/rfq-handover/](https://iyunshow.com/tools/rfq-handover/)

---

## 引用方式与许可边界

- **开源许可**：本仓库按 [MIT License](./LICENSE) 开放，研究机构、行业媒体与外贸团队可自由下载、分析与注明出处后引用。
- **标准引用**：详见仓库根目录 [`CITATION.cff`](./CITATION.cff)。
- **内容边界**：本仓库仅收录公开行业聚合统计与通用外贸模板工具，不含任何企业生产源码、内部业务配置或买方隐私数据。

Powered by YunShow Interactive · 需要官网 7×24 自动收集询盘要素并交接？了解小蝶 Dia：https://iyunshow.com/dia/manufacturing/
