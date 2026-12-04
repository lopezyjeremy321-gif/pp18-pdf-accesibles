"""Genera site/ (página del caso en inglés en / y en español en /es/) desde los archivos reales:
verificacion/resultados.json, revision/*/modelo.json y los PDF de muestras/. Uso: python scripts/build_site.py"""
import html
import json
import shutil
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
URL = "https://pp18-pdf-accesibles.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/pp18-pdf-accesibles"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape

KIND = {"es": {"texto": "Texto", "tabla": "Tabla", "imagenes": "Imágenes", "formulario": "Formulario", "escaneado": "Escaneado", "columnas": "Dos columnas"},
        "en": {"texto": "Text", "tabla": "Table", "imagenes": "Images", "formulario": "Form", "escaneado": "Scanned", "columnas": "Two columns"}}
FIND = {"es": {"sin_etiquetas": "sin etiquetas", "sin_idioma": "sin idioma", "titulo": "título “Microsoft Word…”", "escaneado": "solo imagen, sin texto",
               "imagen_sin_alt": "imagen sin texto alternativo", "campo_sin_nombre": "campo sin nombre", "tabla_sin_encabezados": "tabla sin encabezados",
               "fuentes_no_incrustadas": "fuentes sin incrustar", "sin_titulos": "sin títulos", "no_pdfua": "no declara PDF/UA"},
        "en": {"sin_etiquetas": "untagged", "sin_idioma": "no language", "titulo": "“Microsoft Word…” title", "escaneado": "image only, no text",
               "imagen_sin_alt": "image without alt text", "campo_sin_nombre": "unnamed field", "tabla_sin_encabezados": "table without headers",
               "fuentes_no_incrustadas": "fonts not embedded", "sin_titulos": "no headings", "no_pdfua": "no PDF/UA claim"}}

T = {
    "en": {
        "lang": "en", "path": "/", "other": "/es/", "other_label": "Español",
        "title": "Accessible PDF remediation for ADA Title II · PP18",
        "desc": "White-label PDF remediation for agencies and vendors serving US local governments: tagged PDF/UA-1, validated with veraPDF, English and Spanish, with a person approving every document.",
        "skip": "Skip to content", "tag": "Accessible PDFs",
        "h1": "Accessible PDF remediation for local governments (ADA Title II), in English and Spanish",
        "hero": "For web agencies and accessibility vendors with ADA Title II work: I take the backlog of municipal PDFs (minutes, fee tables, forms, scanned notices) and return tagged PDF/UA-1 files plus HTML versions of the forms. White-label, under NDA.",
        "chip": "Checked against WCAG 2.1 AA and PDF/UA-1 with veraPDF.",
        "cta": "Send 3 PDFs for a free sample",
        "before": "Before", "after": "After",
        "res_h": "Measured on 20 demo documents",
        "res_p": "Twenty PDFs from a fictional county (“Ozama County (demo)”), ten in English and ten in Spanish, built with the usual defects: no tags, “Microsoft Word” titles, tables drawn with lines, images without alt text, unnamed form fields, two columns and crooked scans. Every figure comes from verificacion/resultados.json.",
        "stats": [("verapdf_antes", "originals pass PDF/UA-1 (veraPDF)"), ("verapdf_despues", "remediated files pass PDF/UA-1 (veraPDF)"),
                  ("hallazgos", "plain-language findings before → after"), ("estructura", "headings, list items, table cells and fields recovered by the machine, before review"),
                  ("cer", "worst OCR character error rate on the scans, before review"), ("alt", "images with reviewed alt text")],
        "tbl_cap": "The 20 documents: what was wrong and what veraPDF says now",
        "th": ["Document", "Type", "Problems found", "veraPDF before", "veraPDF after", "Files"],
        "fails": "{r} rules failed", "pass": "passes", "pdf_b": "before", "pdf_a": "after", "form": "web form",
        "pair_h": "What changes for a screen reader user",
        "pair_p": "The scanned notice was a photo of a page. Now it is text with a heading, three paragraphs, a language and a real title; it still looks like the original.",
        "forms_h": "Forms become web pages", "forms_p": "A PDF form is hard to fill with assistive technology. Each form also ships as an HTML page with labels, field types and autocomplete. These demo forms send nothing.",
        "how_h": "How I work",
        "steps": ["You send the PDFs under NDA. Client files never go to git and are deleted 30 days after delivery.",
                  "The pipeline diagnoses each file, extracts the structure, runs OCR on scans and drafts alt text for images.",
                  "A person checks every document side by side with the original page and approves it. Nothing is generated until every document is approved.",
                  "The system builds tagged PDF/UA-1 files and HTML forms, and veraPDF validates them.",
                  "You get the files, the veraPDF report and a list of anything that needs a decision from the content owner."],
        "price_h": "Price", "price": "Batches of 20 short documents (1–3 pages) from US$300 to US$900 depending on tables, forms and scans; longer files quoted per page. The 3-document sample is free.",
        "note_h": "What this is not",
        "notes": ["Not a compliance certificate. veraPDF checks the machine-verifiable rules of PDF/UA-1; a screen-reader pass (NVDA) is still needed and the protocol is in the repo.",
                  "The demo documents and county are invented. No real government's files were used.",
                  "In this demo the review step was done by Claude on Jeremy's instruction, and each document's log says so. With clients, a person reviews and approves every document."],
        "limits_h": "What isn't solved yet",
        "limits": ["Typst cannot create fillable PDF fields, so the accessible PDF shows labeled boxes for printing and the fillable version is the HTML form.",
                   "Print-designed brochures are rebuilt with a clean layout; keeping the exact original design would need tagging the original in a PDF editor.",
                   "On the scans, OCR merged paragraphs and mixed up punctuation (“resident;”); the review fixed it, which is why the review step exists."],
        "docs": "Templates: <a href=\"{r}/blob/main/docs/PLANTILLA-SUBCONTRATO.md\">subcontract and NDA</a> · <a href=\"{r}/blob/main/docs/PRUEBA-LECTOR-DE-PANTALLA.md\">screen-reader test protocol</a> · <a href=\"{r}\">code on GitHub</a>",
        "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4) · Demo with invented documents",
        "back": "Back to the case",
    },
    "es": {
        "lang": "es", "path": "/es/", "other": "/", "other_label": "English",
        "title": "PDF accesibles para gobiernos locales (ADA Título II) · PP18",
        "desc": "Remediación de PDF en marca blanca para agencias y proveedores que trabajan con gobiernos locales de EE. UU.: PDF/UA-1 etiquetado, validado con veraPDF, en inglés y español, con una persona aprobando cada documento.",
        "skip": "Saltar al contenido", "tag": "PDF accesibles",
        "h1": "Remediación de PDF accesibles para gobiernos locales (ADA Título II), en inglés y español",
        "hero": "Para agencias web y proveedores de accesibilidad con trabajo de ADA Título II: tomo el montón de PDF municipales (actas, tablas de tarifas, formularios, avisos escaneados) y devuelvo archivos PDF/UA-1 etiquetados y versiones HTML de los formularios. En marca blanca y bajo NDA.",
        "chip": "Revisado contra WCAG 2.1 AA y PDF/UA-1 con veraPDF.",
        "cta": "Envía 3 PDF para una muestra gratis",
        "before": "Antes", "after": "Después",
        "res_h": "Medido en 20 documentos demo",
        "res_p": "Veinte PDF de un condado ficticio (“Condado de Ozama (demo)”), diez en inglés y diez en español, hechos con los defectos de siempre: sin etiquetas, títulos “Microsoft Word”, tablas dibujadas con líneas, imágenes sin texto alternativo, campos sin nombre, dos columnas y escaneados torcidos. Todas las cifras salen de verificacion/resultados.json.",
        "stats": [("verapdf_antes", "originales que pasan PDF/UA-1 (veraPDF)"), ("verapdf_despues", "remediados que pasan PDF/UA-1 (veraPDF)"),
                  ("hallazgos", "problemas en lenguaje llano, antes → después"), ("estructura", "títulos, elementos de lista, celdas y campos que la máquina recuperó, antes de la revisión"),
                  ("cer", "peor tasa de error por carácter del OCR en los escaneados, antes de la revisión"), ("alt", "imágenes con texto alternativo revisado")],
        "tbl_cap": "Los 20 documentos: qué fallaba y qué dice veraPDF ahora",
        "th": ["Documento", "Tipo", "Problemas encontrados", "veraPDF antes", "veraPDF después", "Archivos"],
        "fails": "{r} reglas fallan", "pass": "cumple", "pdf_b": "antes", "pdf_a": "después", "form": "formulario web",
        "pair_h": "Lo que cambia para quien usa lector de pantalla",
        "pair_p": "El aviso escaneado era la foto de una página. Ahora es texto con un título, tres párrafos, idioma y un título de documento real, y se sigue viendo como el original.",
        "forms_h": "Los formularios pasan a ser páginas web", "forms_p": "Un formulario PDF es difícil de llenar con tecnología de apoyo. Cada formulario sale también como página HTML con etiquetas, tipos de campo y autocompletado. Estos formularios demo no envían nada.",
        "how_h": "Cómo trabajo",
        "steps": ["Me envías los PDF bajo NDA. Los archivos del cliente nunca van a git y se borran 30 días después de la entrega.",
                  "El sistema diagnostica cada archivo, extrae la estructura, pasa OCR a los escaneados y propone texto alternativo para las imágenes.",
                  "Una persona revisa cada documento junto a la página original y lo aprueba. No se genera nada hasta que todos estén aprobados.",
                  "El sistema genera los PDF/UA-1 etiquetados y los formularios HTML, y veraPDF los valida.",
                  "Recibes los archivos, el informe de veraPDF y la lista de lo que necesita una decisión del dueño del contenido."],
        "price_h": "Precio", "price": "Lotes de 20 documentos cortos (1–3 páginas) de US$300 a US$900 según tablas, formularios y escaneados; los largos se cotizan por página. La muestra de 3 documentos es gratis.",
        "note_h": "Lo que esto no es",
        "notes": ["No es un certificado de cumplimiento. veraPDF revisa las reglas de PDF/UA-1 que una máquina puede comprobar; sigue haciendo falta una prueba con lector de pantalla (NVDA), y el protocolo está en el repositorio.",
                  "Los documentos y el condado son inventados. No se usaron archivos de ningún gobierno real.",
                  "En esta demo el paso de revisión lo hizo Claude por instrucción de Jeremy, y el registro de cada documento lo dice. Con clientes, una persona revisa y aprueba cada documento."],
        "limits_h": "Lo que todavía no está resuelto",
        "limits": ["Typst no crea campos rellenables en el PDF, así que el PDF accesible muestra casillas con su etiqueta para imprimir y la versión rellenable es el formulario HTML.",
                   "Los folletos de imprenta se rehacen con un diseño limpio; conservar el diseño exacto exigiría etiquetar el original en un editor de PDF.",
                   "En los escaneados, el OCR juntó párrafos y confundió signos (“resident;”); la revisión lo corrigió, y para eso existe ese paso."],
        "docs": "Plantillas: <a href=\"{r}/blob/main/docs/PLANTILLA-SUBCONTRATO.md\">subcontrato y NDA</a> · <a href=\"{r}/blob/main/docs/PRUEBA-LECTOR-DE-PANTALLA.md\">protocolo de prueba con lector de pantalla</a> · <a href=\"{r}\">código en GitHub</a>",
        "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4) · Demo con documentos inventados",
        "back": "Volver al caso",
    },
}


def thumb(pdf: Path, out: Path, width: int = 520):
    page = pymupdf.open(pdf)[0]
    page.get_pixmap(matrix=pymupdf.Matrix(width / page.rect.width, width / page.rect.width)).save(out)


def stat_values(s: dict, lang: str) -> dict:
    cers = s["ocr_cer_maquina"]
    return {"verapdf_antes": s["verapdf_ua1_antes_cumplen"].replace("/", " / "), "verapdf_despues": s["verapdf_ua1_despues_cumplen"].replace("/", " / "),
            "hallazgos": f'{s["hallazgos_antes"]} → {s["hallazgos_despues"]}', "estructura": f'{round(s["estructura_maquina_pct"] * 100)} %',
            "cer": (f'{max(cers) * 100:.1f} %'.replace(".", ",") if lang == "es" else f'{max(cers) * 100:.1f} %'), "alt": s["imagenes_con_alt"].replace("/", " / ")}


def page(lang: str, res: dict, models: dict) -> str:
    t = T[lang]
    s, docs = res["resumen"], res["documentos"]
    sv = stat_values(s, lang)
    pre = "../" if lang == "es" else ""
    rows = []
    for d, r in docs.items():
        m = models[d]
        va, vd = r.get("verapdf_antes") or {}, r.get("verapdf_despues") or {}
        probs = ", ".join(FIND[lang][f] for f in r["hallazgos_antes"])
        files = [f'<a href="/media/antes/{d}.pdf">{t["pdf_b"]}</a>', f'<a href="/media/despues/{d}.pdf">{t["pdf_a"]}</a>']
        if r.get("html_formulario"):
            files.append(f'<a href="/formularios/{d}.html">{t["form"]}</a>')
        dl = d.rsplit("-", 1)[1]
        rows.append(f'<tr><th scope="row"><span lang="{dl}">{E(m["titulo"])}</span> <span class="lang">({dl.upper()})</span></th><td>{KIND[lang][r["tipo"]]}</td>'
                    f'<td>{E(probs)}</td><td class="bad num">{t["fails"].format(r=va.get("reglas_fallidas", "?"))}</td>'
                    f'<td class="{"good" if vd.get("cumple") else "bad"} num">{t["pass"] if vd.get("cumple") else t["fails"].format(r=vd.get("reglas_fallidas", "?"))}</td>'
                    f'<td>{" · ".join(files)}</td></tr>')
    stats = "".join(f'<div class="stat"><b>{E(sv[k])}</b><span>{E(label)}</span></div>' for k, label in t["stats"])
    forms = "".join(f'<li><a href="/formularios/{d}.html" lang="{d[-2:]}">{E(models[d]["titulo"])}</a> ({d.rsplit("-", 1)[1].upper()})</li>' for d, r in docs.items() if r.get("html_formulario"))
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "areaServed": "US",
          "availableLanguage": ["en", "es"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}, "url": URL + t["path"]}
    hero_doc = "aviso-en" if lang == "en" else "aviso-es"
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(t["title"])}</title><meta name="description" content="{E(t["desc"])}">
<link rel="canonical" href="{URL}{t["path"]}"><link rel="alternate" hreflang="en" href="{URL}/"><link rel="alternate" hreflang="es" href="{URL}/es/">
<meta property="og:title" content="{E(t["title"])}"><meta property="og:description" content="{E(t["desc"])}"><meta property="og:type" content="website">
<meta property="og:url" content="{URL}{t["path"]}"><meta property="og:image" content="{URL}/media/og.png"><meta name="theme-color" content="#0c1a2b">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preload" href="/fonts/fraunces-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag"><span class="seal" aria-hidden="true"></span>{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["other_label"]}</a></div>
<div class="hero"><div><h1>{t["h1"]}</h1><p>{E(t["hero"])}</p><p class="deadline">{t["chip"]}</p>
<p><a class="cta" href="mailto:{MAIL}?subject=PDF%20sample">{t["cta"]}</a></p></div>
<div class="pages"><figure><img src="/media/{hero_doc}-antes.png" width="260" height="336" alt=""><figcaption>{t["before"]}</figcaption></figure>
<figure><img src="/media/{hero_doc}-despues.png" width="260" height="336" alt=""><figcaption>{t["after"]}</figcaption></figure></div></div></header>
<main id="main" class="wrap">
<section><h2>{t["res_h"]}</h2><p class="lead">{E(t["res_p"])}</p><div class="stats">{stats}</div>
<div class="scroll"><table><caption>{t["tbl_cap"]}</caption><thead><tr>{"".join(f'<th scope="col">{h}</th>' for h in t["th"])}</tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>
<section><h2>{t["pair_h"]}</h2><p class="lead">{E(t["pair_p"])}</p>
<div class="pair"><figure><img src="/media/{hero_doc}-antes.png" width="520" height="673" alt="" loading="lazy"><figcaption>{t["before"]}: {E(", ".join(FIND[lang][f] for f in docs[hero_doc]["hallazgos_antes"]))}.</figcaption></figure>
<figure><img src="/media/{hero_doc}-despues.png" width="520" height="673" alt="" loading="lazy"><figcaption>{t["after"]}: {E(" · ".join(f"{k} {v}" for k, v in docs[hero_doc]["etiquetas_despues"].items()))}. veraPDF: {t["pass"]}.</figcaption></figure></div></section>
<section><h2>{t["forms_h"]}</h2><p class="lead">{E(t["forms_p"])}</p><ul>{forms}</ul></section>
<section><h2>{t["how_h"]}</h2><ol class="steps">{"".join(f"<li>{E(x)}</li>" for x in t["steps"])}</ol></section>
<section><h2>{t["price_h"]}</h2><p>{E(t["price"])}</p><p><a class="cta sec" href="{CAL}">{"Book 15 minutes" if lang == "en" else "Agenda 15 minutos"}</a></p></section>
<section><h2>{t["note_h"]}</h2><ul class="note">{"".join(f"<li>{E(x)}</li>" for x in t["notes"])}</ul>
<h2 class="h-sub">{t["limits_h"]}</h2><ul>{"".join(f"<li>{E(x)}</li>" for x in t["limits"])}</ul>
<p>{t["docs"].format(r=REPO)}</p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="mailto:{MAIL}">{MAIL}</a></p></footer></body></html>
"""


def main():
    res = json.loads((ROOT / "verificacion" / "resultados.json").read_text(encoding="utf-8"))
    rev = ROOT / "revision"
    models = {d: json.loads((rev / d / "modelo.json").read_text(encoding="utf-8")) for d in res["documentos"]}
    forms = SITE / "formularios"
    keep = {p.name: p.read_text(encoding="utf-8") for p in forms.glob("*.html")} if forms.exists() else {}
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "es").mkdir(parents=True)
    for d in ("antes", "despues"):
        shutil.copytree(ROOT / "muestras" / d, SITE / "media" / d)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "form.css", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    for doc in ("aviso-en", "aviso-es"):
        thumb(ROOT / "muestras" / "antes" / f"{doc}.pdf", SITE / "media" / f"{doc}-antes.png")
        thumb(ROOT / "muestras" / "despues" / f"{doc}.pdf", SITE / "media" / f"{doc}-despues.png")
    thumb(ROOT / "muestras" / "despues" / "presupuesto-en.pdf", SITE / "media" / "og.png", 600)
    forms.mkdir()
    for name, text in keep.items():  # formularios de remediar.py, con enlace de vuelta al caso
        lang = "es" if name.endswith("-es.html") else "en"
        back = f'<p class="back"><a href="{T[lang]["path"]}">← {T[lang]["back"]}</a></p>'
        (forms / name).write_text(text.replace("<body><main>", f"<body><main>{back}", 1), encoding="utf-8")
    (SITE / "index.html").write_text(page("en", res, models), encoding="utf-8")
    (SITE / "es" / "index.html").write_text(page("es", res, models), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/", "/es/")) + "</urlset>\n", encoding="utf-8")
    s = res["resumen"]
    (SITE / "llms.txt").write_text(f"""# PP18 · Accessible PDF remediation (ADA Title II)
> {T["en"]["desc"]}

- Demo: 20 invented county PDFs (10 EN, 10 ES). veraPDF PDF/UA-1: {s["verapdf_ua1_antes_cumplen"]} originals pass, {s["verapdf_ua1_despues_cumplen"]} remediated pass.
- Not a compliance certificate; screen-reader testing is a separate manual step.
- Contact: {MAIL}
- Code: {REPO}
""", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos")


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
