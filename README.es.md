# YunShow Benchmark Global de Compras Industriales y Kit de Exportación (`v2.0.0`)

[![Dataset & CLI CI](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/iyunshow/yunshow-export-toolkit/actions/workflows/ci.yml)
[![Release](https://img.shields.io/badge/Versi%C3%B3n-v2.0.0-0A55D6?style=flat-square)](https://github.com/iyunshow/yunshow-export-toolkit/releases)
[![Open Data](https://img.shields.io/badge/Est%C3%A1ndar-Frictionless%20Data-0F766E?style=flat-square)](./datasets/2026-q4-industrial-rfq/datapackage.json)
[![Licencia: MIT](https://img.shields.io/badge/Licencia-MIT-071525?style=flat-square)](./LICENSE)
[![Idiomas](https://img.shields.io/badge/Idiomas-EN%20%7C%20ZH%20%7C%20DE%20%7C%20Espa%C3%B1ol-08AEDD?style=flat-square)](https://iyunshow.github.io/es/)

> [English](./README.md) · [简体中文](./README.zh-CN.md) · [Deutsch](./README.de.md) · **Español**

Conjunto de datos abierto y reproducible del **Benchmark Global de Compras Industriales Directas Q4 2026** (`N = 753` solicitudes verificadas en **92 países/regiones** y **12 sectores manufactureros**), acompañado de utilidades de verificación y consulta en Python 3 sin dependencias externas y plantillas B2B en cuatro idiomas — mantenido por **YunShow Interactive Technology (Wuhan) Co., Ltd.**

---

## Hallazgos Clave para la Dirección (`Corte: 2026-12-23`)

| Indicador | Dato Verificado | Relevancia Comercial |
|---|---|---|
| **Cobertura de la Muestra** | **753 solicitudes · 92 países · 12 sectores** | Demanda industrial diversificada en manufactura pesada, energía y componentes técnicos |
| **Participación Fuera de EE. UU.** | **82,9 %** (`624 / 753`) | La demanda industrial global trasciende ampliamente el mercado estadounidense (`17,1 %`) |
| **Región Líder** | **Europa — 40,8 %** (`307 / 753`) | Liderada por Alemania (`38`), Suiza (`31`), Países Bajos (`28`), Reino Unido (`27`) y Polonia (`21`) |
| **Compra Comercial Directa (No Licitación)** | **91,1 %** (`686 / 753`) | RFQ privadas (`60,3 %`), reposición OEM recurrente (`22,0 %`), acuerdos marco (`8,8 %`) frente a licitaciones públicas (`8,9 %`); en **América Latina**, el `100 %` (`33 / 33`) es compra comercial directa |
| **Principales Requisitos de Cumplimiento** | **CE (`16,6 %`) · ISO 9001 (`15,5 %`) · UL/CSA (`12,0 %`)** | La documentación técnica y certificaciones vigentes definen la preselección de proveedores |

---

## Inicio Rápido (Sin Dependencias Externas)

Solo requiere **Python 3.9+** (biblioteca estándar únicamente — sin `pip install`):

```bash
# 1. Verificar integridad matemática, paridad JSON/CSV y etiquetas en 4 idiomas
python3 scripts/verify_dataset.py

# 2. Consultar segmentos del benchmark en español, inglés, chino o alemán
python3 scripts/query_benchmark.py --section regions --lang es --format markdown
python3 scripts/query_benchmark.py --section certifications --lang es --top 6
python3 scripts/query_benchmark.py --section verticals --lang es --format json

# 3. Ejecutar la suite completa de pruebas unitarias
python3 -m unittest discover -s tests -v
```

---

## Estructura del Repositorio

| Ruta | Contenido | Formato |
|---|---|---|
| [`datasets/2026-q4-industrial-rfq/`](./datasets/2026-q4-industrial-rfq/) | Dataset maestro en 4 idiomas (`benchmark-2026-q4.json`), CSV consolidado, 5 tablas CSV normalizadas (`regions`, `verticals`, `procurement_modes`, `certifications`, `top_countries`), `datapackage.json` y esquema JSON | JSON · CSV · Schema |
| [`scripts/verify_dataset.py`](./scripts/verify_dataset.py) | Validador determinista de sumas cruzadas, paridad JSON↔CSV, esquema y completitud multilingüe | CLI Python 3 |
| [`scripts/query_benchmark.py`](./scripts/query_benchmark.py) | Utilidad de consulta con salida en `table`, `markdown`, `json` y `csv` para análisis BI y flujos automatizados | CLI Python 3 |
| [`checklists/`](./checklists/) | Listas de verificación web B2B en 6 dimensiones (**ES / EN / ZH / DE**) y tabla de campos de traspaso RFQ | Markdown |
| [`templates/`](./templates/) | Libros Excel con fórmulas para gestión y traspaso de solicitudes RFQ (**ES / EN / ZH / DE**) | `.xlsx` |
| [`tests/`](./tests/) | Pruebas unitarias ejecutadas automáticamente mediante GitHub Actions CI | `unittest` |

---

## Repositorios Complementarios y Herramientas Gratuitas

- **Portal Abierto de Investigación y Herramientas (Español)**: [iyunshow.github.io/es/](https://iyunshow.github.io/es/) — Explore el dataset Q4 2026, compare costos puestos en destino (*landed cost*) y evalúe sitios B2B directamente en su navegador.
- **Manuales de Abastecimiento en China y Cumplimiento UE 2027**: [`iyunshow/china-sourcing-playbooks`](https://github.com/iyunshow/china-sourcing-playbooks) — Auditoría de fábricas, CBAM UE y Pasaporte de Baterías, matriz Incoterms® 2020 y CLI comparador de cotizaciones.
- **Estándares de Madurez Web B2B y Traspaso RFQ**: [`iyunshow/b2b-storefront-rfq-playbook`](https://github.com/iyunshow/b2b-storefront-rfq-playbook) — Rúbrica de 100 puntos, bancos de preguntas sectoriales y CLI de verificación sin conexión.
- **Informe Completo Q4 2026 (EN)**: [global.iyunshow.com/insights/2026-q4-china-industrial-sourcing-benchmarks/](https://global.iyunshow.com/insights/2026-q4-china-industrial-sourcing-benchmarks/)
- **Generador Gratuito de Sourcing Brief**: [global.iyunshow.com/tools/sourcing-brief-builder/](https://global.iyunshow.com/tools/sourcing-brief-builder/)

---

## Citación y Licencia

- **Licencia**: Publicado bajo [Licencia MIT](./LICENSE) para uso libre en investigación, planificación de compras y publicaciones del sector.
- **Citación Estandarizada**: Metadatos legibles por máquina en [`CITATION.cff`](./CITATION.cff).
- **Alcance**: Este repositorio incluye exclusivamente estadísticas agregadas anonimizadas y utilidades neutrales — sin código propietario ni datos identificables de compradores.

Powered by YunShow Interactive · ¿Busca validación directa de fabricantes en China? Conozca YunShow Global: https://global.iyunshow.com/services/china-sourcing/
