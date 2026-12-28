# YunShow Globaler Benchmark für Industrielle Direktbeschaffung & Export-Toolkit (`v2.0.0`)

[![Dataset & CLI CI](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Version-v2.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/yunshow-export-toolkit/releases)
[![Open Data](https://img.shields.io/badge/Standard-Frictionless%20Data-0F766E?style=flat-square)](./datasets/2026-q4-industrial-rfq/datapackage.json)
[![Lizenz: MIT](https://img.shields.io/badge/Lizenz-MIT-071525?style=flat-square)](./LICENSE)
[![Sprachen](https://img.shields.io/badge/Sprachen-EN%20%7C%20ZH%20%7C%20Deutsch%20%7C%20ES-08AEDD?style=flat-square)](https://iyunshow.github.io/de/)

> [English](./README.md) · [简体中文](./README.zh-CN.md) · **Deutsch** · [Español](./README.es.md)

Offener, reproduzierbarer **Benchmark für globale industrielle Direktbeschaffung Q4 2026** (`N = 753` verifizierte aktive Einkaufsanfragen aus **92 Ländern/Regionen** und **12 Fertigungsbranchen**), ergänzt durch abhängigkeitsfreie Python-3-Prüf- und Abfragewerkzeuge sowie mehrsprachige B2B-Arbeitshilfen — gepflegt von der **YunShow Interactive Technology (Wuhan) Co., Ltd.**

---

## Zentrale Erkenntnisse (`Stichtag: 2026-12-23`)

| Kennzahl | Verifizierter Wert | Strategische Einordnung für Einkauf & Export |
|---|---|---|
| **Stichprobenumfang** | **753 Anfragen · 92 Länder · 12 Branchen** | Breite Abdeckung industrieller Beschaffung entlang zentraler Fertigungssektoren |
| **Anteil außerhalb der USA** | **82,9 %** (`624 / 753`) | Globale Industrienachfrage verteilt sich stark diversifiziert jenseits der USA (`17,1 %`) |
| **Stärkste Beschaffungsregion** | **Europa — 40,8 %** (`307 / 753`) | Angeführt von Deutschland (`38`), Schweiz (`31`), Niederlande (`28`), Großbritannien (`27`), Polen (`21`) und Österreich (`13`) — allein die DACH-Region stellt `82` Anfragen (`10,9 %` weltweit) |
| **Direktbeschaffung ohne Ausschreibung** | **91,1 %** (`686 / 753`) | Private Industrie-RFQs (`60,3 %`), laufender OEM-Bedarf (`22,0 %`), Rahmenverträge (`8,8 %`) gegenüber öffentlichen Ausschreibungen (`8,9 %`) |
| **Häufigste Compliance-Anforderungen** | **CE (`16,6 %`) · ISO 9001 (`15,5 %`) · UL/CSA (`12,0 %`)** | Normen- und Zertifikatsnachweise entscheiden bereits in der Vorauswahl über die Lieferantenliste |

---

## Schnellstart (Ohne externe Abhängigkeiten)

Erfordert lediglich **Python 3.9+** (ausschließlich Standardbibliothek — kein `pip install` erforderlich):

```bash
# 1. Mathematische Konsistenz und Viersprachigkeit vollständig prüfen
python3 scripts/verify_dataset.py

# 2. Benchmark-Tabellen gezielt auf Deutsch, Englisch, Chinesisch oder Spanisch abfragen
python3 scripts/query_benchmark.py --section regions --lang de --format markdown
python3 scripts/query_benchmark.py --section certifications --lang de --top 6
python3 scripts/query_benchmark.py --section verticals --lang de --format json

# 3. Automatisierte Testsuite ausführen
python3 -m unittest discover -s tests -v
```

---

## Repository-Struktur

| Pfad | Inhalt & Lieferumfang | Format |
|---|---|---|
| [`datasets/2026-q4-industrial-rfq/`](./datasets/2026-q4-industrial-rfq/) | Viersprachiger Gesamtdatensatz (`benchmark-2026-q4.json`), flache CSV-Tabelle, 5 normalisierte CSV-Tabellen (`regions`, `verticals`, `procurement_modes`, `certifications`, `top_countries`), Frictionless `datapackage.json` & JSON-Schema | JSON · CSV · Schema |
| [`scripts/verify_dataset.py`](./scripts/verify_dataset.py) | Deterministische Quersummen-, JSON↔CSV-Paritäts-, Schema- und Übersetzungsprüfung | Python 3 CLI |
| [`scripts/query_benchmark.py`](./scripts/query_benchmark.py) | Abfrage-CLI mit Ausgabe in `table`, `markdown`, `json` und `csv` für BI-Analysen & Automatisierung | Python 3 CLI |
| [`checklists/`](./checklists/) | 6-Dimensionen-Prüflisten für B2B-Exportwebsites (**DE / EN / ZH / ES**) sowie strukturierte RFQ-Übergabefelder | Markdown |
| [`templates/`](./templates/) | Formelbasierte Excel-Arbeitsmappen zur strukturierten RFQ-Übergabe (**DE / EN / ZH / ES**) | `.xlsx` |
| [`tests/`](./tests/) | Automatisierte Unit-Tests, bei jedem Commit über GitHub Actions ausgeführt | `unittest` |

---

## Begleit-Repositories & Kostenfreie Online-Werkzeuge

- **Offenes Forschungs- & Werkzeugportal (Deutsch)**: [iyunshow.github.io/de/](https://iyunshow.github.io/de/) — Q4-Benchmark interaktiv filtern, Landed Costs mehrerer Lieferanten vergleichen und Website-Reifegrad lokal im Browser berechnen.
- **China-Sourcing-Leitfäden & EU-Compliance 2027**: [`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks) — Lieferantenprüfung, EU-CBAM-50-Tonnen-Schwelle, EU-Batteriepass, Incoterms® 2020 & Angebotsvergleichs-CLI.
- **B2B-Webauftritt & RFQ-Übergabestandards**: [`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook) — 100-Punkte-Bewertungsraster, Branchenfragenkataloge und Offline-Prüf-CLI.
- **Vollständiger Benchmark-Bericht Q4 2026 (EN)**: [global.iyunshow.com/insights/2026-q4-china-industrial-sourcing-benchmarks/](https://global.iyunshow.com/insights/2026-q4-china-industrial-sourcing-benchmarks/)
- **Kostenfreier China-Sourcing-Brief-Generator**: [global.iyunshow.com/tools/sourcing-brief-builder/](https://global.iyunshow.com/tools/sourcing-brief-builder/)

---

## Zitierhinweis & Lizenz

- **Lizenz**: Freigegeben unter der [MIT-Lizenz](./LICENSE) zur uneingeschränkten Nutzung in Forschung, Einkaufsplanung und Fachpublikationen.
- **Zitierstandard**: Maschinenlesbare Metadaten in [`CITATION.cff`](./CITATION.cff).
- **Abgrenzung**: Dieses Repository enthält ausschließlich anonymisierte, aggregierte Branchenstatistiken und neutrale Werkzeuge — ohne proprietären Quellcode und ohne kunden- oder einkäuferbezogene Einzeldaten.

Powered by YunShow Interactive · Sie suchen verifizierte Fertigungspartner in China? Entdecken Sie YunShow Global: https://global.iyunshow.com/services/china-sourcing/
