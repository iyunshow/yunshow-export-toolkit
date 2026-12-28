# Changelog

All notable changes to `yunshow-export-toolkit` are documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-12-28

### Added
- Full 4-language executive documentation (`README.md`, `README.zh-CN.md`, `README.de.md`, `README.es.md`) plus dataset methodology docs in EN, ZH, DE, and ES.
- Normalized relational CSV tables under `datasets/2026-q4-industrial-rfq/tables/` (`regions.csv`, `verticals.csv`, `procurement_modes.csv`, `certifications.csv`, `top_countries.csv`) with full 4-language labels and ISO-2 country codes.
- Frictionless Data standard `datapackage.json` and public aggregate JSON Schema (`schema/benchmark.schema.json`).
- Zero-dependency Python 3 utilities: `scripts/verify_dataset.py` (mathematical cross-total & multilingual parity verifier) and `scripts/query_benchmark.py` (multi-format CLI slicer).
- Automated `unittest` suite (`tests/test_dataset_suite.py`) and GitHub Actions CI workflow (`.github/workflows/ci.yml`).
- Multilingual export storefront checklists (`checklists/export-storefront-checklist.{en,de,es}.md`) and formula-driven RFQ handover Excel workbooks (`templates/rfq-handover-checklist-{en,de,es}.xlsx`).
- Machine-readable `llms.txt` index for AI research workflows.

### Fixed
- Resolved `v1.0.0` CSV label bug where English label columns for `procurement_mode`, `certification`, and `top_country` still carried Chinese strings.
- Preserved backward compatibility for `README.en.md`, `2026-q4-industrial-rfq-benchmark.csv`, and original Chinese template/checklist paths.

## [1.0.0] - 2026-12-25

### Added
- Initial public release under verified organization `github.com/iyunshow` with 2026 Q4 industrial direct-sourcing aggregate snapshot (`N = 753`), `CITATION.cff`, and initial checklists/template.
