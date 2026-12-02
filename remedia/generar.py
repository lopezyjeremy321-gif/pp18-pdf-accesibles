"""Modelo revisado → PDF accesible etiquetado (PDF/UA-1) con Typst, y formulario HTML accesible cuando el original es un formulario.
Typst etiqueta títulos, listas, tablas (con encabezados), figuras (con texto alternativo), idioma y título del documento.
Todo el texto va como cadena de Typst (#"…") para que ningún carácter ($, #, *, _) se interprete como código."""
from __future__ import annotations

import html
import json
from pathlib import Path

import typst

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fuente" / "fonts"
COUNTY = {"en": "Ozama County (demo)", "es": "Condado de Ozama (demo)"}


def s(text: str) -> str:
    """Cadena literal de Typst."""
    return "#" + json.dumps(text, ensure_ascii=False)


def typst_source(model: dict) -> str:
    lang = model["idioma"]
    out = [
        f'#set document(title: {json.dumps(model["titulo"], ensure_ascii=False)}, author: {json.dumps(COUNTY[lang], ensure_ascii=False)})',
        f'#set text(lang: "{lang}", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))',
        '#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", '
        f'header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), {json.dumps(COUNTY[lang], ensure_ascii=False)})))',
        '#set par(leading: 0.72em, spacing: 1.05em, justify: false)',
        '#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))',
        '#show heading.where(level: 1): set text(size: 21pt)',
        '#show heading.where(level: 2): set text(size: 14.5pt)',
        '#show heading: set block(above: 1.3em, below: 0.7em)',
        '#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })',
        '#show table.cell.where(y: 0): set text(weight: "bold")',
        "",
    ]
    fields = []
    for b in model["bloques"]:
        t = b["t"]
        if t == "header":
            continue  # el nombre del condado ya va en el encabezado de página (artefacto) y en el autor
        if t == "h1":
            out.append(f"= {s(b['text'])}\n")
        elif t == "h2":
            out.append(f"== {s(b['text'])}\n")
        elif t == "p":
            out.append(s(b["text"]) + "\n")
        elif t == "list":
            out += [f"- {s(x)}" for x in b["items"]] + [""]
        elif t == "table":
            n = len(b["header"])
            head = ", ".join(f"[{s(c)}]" for c in b["header"])
            body = ", ".join(f"[{s(c)}]" for row in b["rows"] for c in row)
            cap = f", caption: [{s(b['caption'])}]" if b.get("caption") else ""
            out.append(f"#figure(table(columns: {n}, align: left, table.header({head}), {body}){cap})\n")
        elif t == "figure":
            out.append(f'#figure(image({json.dumps(b["src"])}, width: 100%, alt: {json.dumps(b["alt"], ensure_ascii=False)}))\n')
        elif t == "field":
            fields.append(b)
            line = '#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)'
            if b["kind"] == "check":
                out.append(f'#box(width: 0.9em, height: 0.9em, stroke: 0.8pt + rgb("#33414f")) {s(b["label"])}\n')
            else:
                out.append(f"*{s(b['label'])}* \\\n{line}\n")
    if fields:
        note = {"es": "Este formulario también está disponible en versión web accesible para llenarlo en línea.",
                "en": "This form is also available as an accessible web version you can fill out online."}[lang]
        out.append(f'#text(size: 10pt, fill: rgb("#4a5662"), {json.dumps(note, ensure_ascii=False)})\n')
    return "\n".join(out)


def build_pdf(model: dict, work: Path, out_pdf: Path) -> Path:
    src = work / "doc.typ"
    src.write_text(typst_source(model), encoding="utf-8")
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    typst.compile(str(src), output=str(out_pdf), root=str(work), font_paths=[str(FONTS)], ignore_system_fonts=True,
                  pdf_standards=["ua-1"], pdf_tags=True)
    return out_pdf


def field_html(fid: str, label: str) -> str:
    """Tipo de campo y autocompletado según la etiqueta (WCAG 1.3.5). Sin JavaScript: la demo no envía nada."""
    low = label.lower()
    has = lambda *w: any(x in low for x in w)  # noqa: E731
    e = html.escape
    lab = f'<label for="{fid}">{e(label)}</label>'
    if has("describ"):
        return f'<div class="field">{lab}<textarea id="{fid}" name="{fid}" rows="5"></textarea></div>'
    if has("phone", "teléfono") and has("mail", "correo"):
        typ, auto = "text", ""
    elif has("mail", "correo"):
        typ, auto = "email", "email"
    elif has("phone", "teléfono"):
        typ, auto = "tel", "tel"
    elif has("date", "fecha"):
        typ, auto = "date", ""
    elif has("address", "dirección"):
        typ, auto = "text", "street-address"
    elif has("name", "nombre"):
        typ, auto = "text", "name"
    elif has("feet", "pies"):
        typ, auto = "number", ""
    else:
        typ, auto = "text", ""
    a = f' autocomplete="{auto}"' if auto else ""
    extra = ' inputmode="decimal" min="0" step="0.5"' if typ == "number" else ""
    return f'<div class="field">{lab}<input type="{typ}" id="{fid}" name="{fid}"{a}{extra}></div>'


def build_form_html(model: dict, out_html: Path) -> Path | None:
    fields = [b for b in model["bloques"] if b["t"] == "field"]
    if not fields:
        return None
    lang = model["idioma"]
    e = html.escape
    rows = []
    for k, f in enumerate(fields):
        fid = f"f{k}"
        if f["kind"] == "check":
            rows.append(f'<div class="check"><input type="checkbox" id="{fid}" name="{fid}"><label for="{fid}">{e(f["label"])}</label></div>')
        else:
            rows.append(field_html(fid, f["label"]))
    intro = [e(b["text"]) for b in model["bloques"] if b["t"] == "p"]
    send = {"es": "Enviar (demo: no se envía nada)", "en": "Submit (demo: nothing is sent)"}[lang]
    page = f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(model["titulo"])} · {e(COUNTY[lang])}</title><link rel="stylesheet" href="/form.css"></head>
<body><main><p class="county">{e(COUNTY[lang])}</p><h1>{e(model["titulo"])}</h1>{''.join(f'<p>{x}</p>' for x in intro[:1])}
<form>{''.join(rows)}<button type="button">{send}</button></form>
{''.join(f'<p>{x}</p>' for x in intro[1:])}</main></body></html>
"""
    out_html.parent.mkdir(parents=True, exist_ok=True)
    out_html.write_text(page, encoding="utf-8")
    return out_html
