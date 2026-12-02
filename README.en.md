# Accessible PDFs for local government (PP18) · ADA Title II, English and Spanish

A pipeline that turns inaccessible municipal PDFs into **tagged PDF/UA-1 files** and **accessible web forms**, with **per-document approval** before anything is generated and **official validation with veraPDF**. Built to be sold white-label to agencies and accessibility vendors with US local-government clients.

Case page: https://pp18-pdf-accesibles.vercel.app/ · Spanish: https://pp18-pdf-accesibles.vercel.app/es/ · [README en español](README.md)

> **This is a demo.** The 20 PDFs and "Ozama County (demo)" are invented and generated here (`fuente/make_docs.py`). No real government's documents were used. **This is not a compliance certificate.**

## Measured results (`verificacion/resultados.json`)
| Measurement | Result |
|---|---|
| Originals passing PDF/UA-1 in veraPDF 1.30.4 | **0 / 20** (722 failed checks) |
| Remediated files passing PDF/UA-1 in veraPDF 1.30.4 | **20 / 20** (0 failed rules) |
| Own diagnosis findings, before → after | 128 → 0 |
| Structure recovered by the machine before review | 88.7% (all 16 text files at 100%; 3 scans with merged paragraphs) |
| Structure after review | 100% |
| OCR character error rate on the 4 scans, before review | 0.3% to 1.3% |
| Language detected | 20 / 20 |
| Images with alt text (AI draft, reviewed) | 6 / 6 (1 edited) |
| Machine time | 10.1 s per page |
| Case page: axe (WCAG 2.2 AA) on EN, ES and 4 forms, light and dark | 0 violations |
| Tests | 10 |

**About the review:** in this demo it was done by Claude on Jeremy's instruction, looking at each page image. Each document's log says so ([DECISIONES](DECISIONES.md), item 10). With clients, a person approves every document.

## How it works
1. `scripts/preparar.py`: diagnosis, structure extraction, OCR and alt-text drafts.
2. `python -m remedia.revision Jeremy` → http://127.0.0.1:4370: side-by-side review; editing voids approval.
3. `scripts/remediar.py`: refuses unless every document is approved; builds PDF/UA-1 with Typst and HTML forms; validates before and after with veraPDF.
4. `scripts/medir.py`: measures against the ground truth, which the pipeline never reads.
5. `scripts/build_site.py`, `scripts/verify_site.py`: case page and axe check.

## Not solved yet
- Typst can't create fillable fields; the fillable version is the HTML form.
- Print brochures are rebuilt with a clean layout.
- OCR merges paragraphs on scans; review fixes it.
- The manual screen-reader test is still pending.

MIT code. Atkinson Hyperlegible and Fraunces fonts under the SIL Open Font License.
