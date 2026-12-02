# /workspace/artifacts/indie – EcoMate components inventory

| File | What it is |
|---|---|
| `components_inventory.xlsx` | Main workbook. Sheets: **Summary**, **Budget Flags**, one sheet per phase (1–11), **Maintenance Package** (Clean Shop), **Price Points** (every supplier price used, with URL), **Suppliers**, **Supplier Docs**, Tanks & Pipe, Compliance |
| `components_summary.md` | One-page summary of the totals, flags and caveats |
| `suppliers_database.csv` / `.json` | 46 SA suppliers: website, categories, local availability (Plett/Knysna/George), channels, outlets, contact, delivery notes |
| `supplier_docs/<supplier>/` | 16 downloaded PDFs (brochures, catalogues, spec sheets; each ≤25 MB) |
| `supplier_docs/index.csv` | Index of 19 documents (16 downloaded, 3 link-only) |

`pumps_electrical_catalog.xlsx` belongs to another executor and was not touched.

## Method
- **Prices:** collected on 2026-11-01 from product pages and search results at Plumblink B2B, Cashbuild, Takealot, BUCO, Leroy Merlin (product pages only), Clean Shop and others. The Spec Scraper DB (`/workspace/artifacts/spec_scraper/specs.xlsx`) was used as an extra source and to cross-check outliers. All prices include VAT; ex-VAT listings were multiplied by 1.15. Pack and roll prices were converted to the line unit (e.g. per 4 m gutter, per 6 m pipe, per m guard).
- **Cost base:** the median of all valid points. Phase-sheet columns: number of sources, Min/Median/Max, Confidence. Single-source rows are orange. Rows with no online price are yellow ESTIMATEs and are still included.
- **Excluded outliers:** Brits Bros HDPE 50 mm R284.52/m, Plumblink HDPE 110 mm R201.64/m, M Bond Grundfos SQ 3-55 R27,676, Leroy Merlin JoJo 10 kL low-profile R28,399, Builders Merchant Loffelstein R145, Takealot items flagged HIGH/LOW, an expired Chamberlain promo and a BUCO stone listing with a data error.
- **Markup:** 15% / 17.5% / 20% on rows with Cost type = Material only. Service, hire and delivery rows have 0% markup. Line and phase totals are live Excel formulas.
- **Scope:** Base rows are counted. Conditional rows are subtotalled separately. Alternative rows have qty 0 and are for comparison only.
- **Budget Flags:** compares the marked-up Base cost to the anchors (rainwater R100k, header R40k, treatment R120k, irrigation R30k, fire R60k+) and gives WITHIN/OVER at 15% and 20%, plus Base+Conditional at 20%.
- **Maintenance Package:** Clean Shop listed retail is the cost base. It has a single source, so no median. The 15/17.5/20% markup applies to product only; courier is separate and not marked up. All 19 prices and URLs were checked live on cleanshop.co.za.

## Assumptions and confidence
Labour, contingency and most delivery costs are excluded. Quantities follow the first-pass design: 4 × 5,250 L rain tanks, about 20 m² of retaining wall, 50 m of gutter, 600 m of dripline and so on. Prices tagged `[listing]` in the Price Points sheet come from search snippets and are lower confidence.

## How to refresh
The working scripts are in `/workspace/indie_work/`:
- `harvest.py` + `q1.json`/`q2.json`: re-scrape searches into `harvest.json`
- `lm.py`: Leroy Merlin product pages
- `cs_verify.json`: Clean Shop prices
- `dl.sh` + `docs.tsv`: re-download PDFs
- `comps.py`: components, quantities and price points
- `suppliers.py`: the supplier database

Run `python3 build.py` from `/workspace/indie_work` to rebuild the workbook, CSV and JSON. Open the workbook in Excel or LibreOffice so the formulas recalculate.

---

## Google Drive export

Full package (including `components_inventory.xlsx` and supplier PDFs) lives in Drive:

https://drive.google.com/drive/folders/1MZsBsPIVrUmtidhKQyW0x6UlcHwkV_xR

This GitHub `indie/` tree holds text/docs/scripts under ~1 MB only. Binaries stay on Drive.
