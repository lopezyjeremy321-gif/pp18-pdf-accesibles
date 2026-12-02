"""Diagnóstico automático de accesibilidad de un PDF (comprobaciones propias, inspiradas en PDF/UA-1 y el
Protocolo Matterhorn). No reemplaza a veraPDF ni a la prueba con lector de pantalla: es el primer filtro.
Cada hallazgo lleva su referencia (WCAG 2.1 / Matterhorn) y una severidad."""
from __future__ import annotations

import re
from pathlib import Path

import pikepdf
import pymupdf

# id: (texto ES, texto EN, referencia, severidad)
CHECKS = {
    "sin_etiquetas": ("El PDF no tiene etiquetas: el lector de pantalla no sabe qué es título, lista o tabla.",
                      "The PDF has no tags: screen readers can't tell headings, lists or tables apart.", "WCAG 1.3.1 · Matterhorn 01", "crítico"),
    "sin_idioma": ("No declara el idioma del documento.", "No document language is declared.", "WCAG 3.1.1 · Matterhorn 11", "alto"),
    "titulo": ("Falta un título real del documento o no se muestra en la ventana.", "Missing a real document title, or it isn't shown in the window.",
               "WCAG 2.4.2 · Matterhorn 06", "medio"),
    "escaneado": ("Es una imagen escaneada: no tiene texto que se pueda leer, buscar ni ampliar.", "It's a scanned image: no text to read, search or enlarge.",
                  "WCAG 1.4.5 · 1.1.1", "crítico"),
    "imagen_sin_alt": ("Imágenes sin texto alternativo.", "Images without alternative text.", "WCAG 1.1.1 · Matterhorn 13", "alto"),
    "campo_sin_nombre": ("Campos de formulario sin nombre accesible.", "Form fields without an accessible name.", "WCAG 4.1.2 · Matterhorn 28", "crítico"),
    "tabla_sin_encabezados": ("Tablas sin celdas de encabezado marcadas.", "Tables without marked header cells.", "WCAG 1.3.1 · Matterhorn 15", "alto"),
    "fuentes_no_incrustadas": ("Fuentes no incrustadas.", "Fonts are not embedded.", "Matterhorn 31", "medio"),
    "sin_titulos": ("No hay títulos (H1, H2) marcados para navegar.", "No headings (H1, H2) are marked for navigation.", "WCAG 2.4.6 · 1.3.1", "alto"),
    "no_pdfua": ("No declara conformidad PDF/UA.", "Doesn't declare PDF/UA conformance.", "PDF/UA-1 §5", "bajo"),
}

BAD_TITLE = re.compile(r"(microsoft word|\.docx?\b|untitled|sin título|^\s*$)", re.I)


def struct_tags(pdf: pikepdf.Pdf) -> list[tuple[str, dict]]:
    """Recorre el árbol de estructura y devuelve (tipo, atributos) en orden de lectura."""
    root = pdf.Root.get("/StructTreeRoot")
    out: list = []
    if root is None:
        return out
    rolemap = {str(k): str(v) for k, v in (root.get("/RoleMap") or {}).items()}

    def walk(node, depth=0):
        if depth > 60:
            return
        if isinstance(node, pikepdf.Array):
            for n in node:
                walk(n, depth + 1)
            return
        if not isinstance(node, pikepdf.Dictionary):
            return
        s = node.get("/S")
        if s is not None:
            name = str(s)
            name = rolemap.get(name, name).lstrip("/")
            out.append((name, {"alt": str(node.get("/Alt")) if node.get("/Alt") is not None else None,
                               "lang": str(node.get("/Lang")) if node.get("/Lang") is not None else None}))
        k = node.get("/K")
        if k is not None:
            walk(k, depth + 1)

    walk(root.get("/K"))
    return out


class Grid:
    def __init__(self, bbox, rows):
        self.bbox, self.rows = bbox, rows


def find_tables(page) -> list[Grid]:
    """Tablas de datos dibujadas con reglas horizontales (lo más común en PDF de oficina).
    Filas: entre reglas consecutivas. Columnas: celdas del encabezado (palabras separadas por más de 10 pt).
    Se descartan las cajas de formulario y las rejillas de menos de 3×3."""
    boxes = [w.rect for w in page.widgets()]
    ys_by_span: dict = {}
    for d in page.get_drawings():
        r = d["rect"]
        if r.width < 150:
            continue
        key = (round(r.x0 / 5), round(r.x1 / 5))
        if r.height < 1.5:
            ys_by_span.setdefault(key, set()).add(round(r.y0, 1))
        elif r.height < 40 and d.get("fill") is not None:  # banda de color del encabezado
            ys_by_span.setdefault(key, set()).update({round(r.y0, 1), round(r.y1, 1)})
    words = page.get_text("words")
    out = []
    for (kx0, kx1), ys in ys_by_span.items():
        ys = sorted(ys)
        # cortar en grupos de reglas cercanas (una tabla)
        groups, cur = [], [ys[0]]
        for y in ys[1:]:
            if y - cur[-1] <= 45:
                cur.append(y)
            else:
                groups.append(cur)
                cur = [y]
        groups.append(cur)
        x0, x1 = kx0 * 5 - 5, kx1 * 5 + 5
        for g in groups:
            g = sorted(set(round(y) for y in g))
            if len(g) < 4:
                continue
            bbox = pymupdf.Rect(x0, g[0], x1, g[-1])
            if any(bbox.intersects(b) for b in boxes):
                continue
            rows_words = [[w for w in words if a - 1 <= (w[1] + w[3]) / 2 <= b + 1 and x0 <= w[0] <= x1] for a, b in zip(g, g[1:])]
            rows_words = [r for r in rows_words if r]
            if len(rows_words) < 3:
                continue
            head = sorted(rows_words[0], key=lambda w: w[0])
            starts = [head[0][0]]
            for a, b in zip(head, head[1:]):
                if b[0] - a[2] > 10:
                    starts.append(b[0])
            if len(starts) < 2:
                continue
            rows = []
            for rw in rows_words:
                cells = [[] for _ in starts]
                for w in sorted(rw, key=lambda w: w[0]):
                    k = max(i for i, s0 in enumerate(starts) if w[0] >= s0 - 3) if w[0] >= starts[0] - 3 else 0
                    cells[k].append(w[4])
                rows.append([" ".join(c) for c in cells])
            if len(rows) >= 3 and len(starts) >= 3:
                out.append(Grid(tuple(bbox), rows))
    return out


def diagnose(path: Path) -> dict:
    pdf = pikepdf.open(path)
    doc = pymupdf.open(path)
    root = pdf.Root
    tags = struct_tags(pdf)
    names = [t for t, _ in tags]
    marked = bool(root.get("/MarkInfo") and root.MarkInfo.get("/Marked"))
    tagged = marked and "/StructTreeRoot" in root and len(tags) > 1
    lang = str(root.get("/Lang")) if root.get("/Lang") is not None else None
    title = (doc.metadata or {}).get("title") or ""
    display = bool(root.get("/ViewerPreferences") and root.ViewerPreferences.get("/DisplayDocTitle"))
    text_chars = sum(len(p.get_text().strip()) for p in doc)
    n_images = sum(len(p.get_images(full=True)) for p in doc)
    widgets = [w for p in doc for w in p.widgets()]
    fields_unnamed = sum(1 for w in widgets if not (w.field_label or "").strip())
    tables = sum(len(find_tables(p)) for p in doc) if text_chars else 0
    figs = [(t, a) for t, a in tags if t == "Figure"]
    figs_alt = sum(1 for _, a in figs if a["alt"] and a["alt"].strip())
    fonts = {f[3]: f[1] for p in doc for f in p.get_fonts(full=True)}
    not_embedded = sorted(n for n, ext in fonts.items() if ext in ("", "n/a"))
    meta = pdf.open_metadata()
    pdfua = any("pdfua" in str(k).lower() for k in meta.keys()) if meta is not None else False

    issues = []
    if not tagged:
        issues.append("sin_etiquetas")
    if not lang:
        issues.append("sin_idioma")
    if BAD_TITLE.search(title) or not display:
        issues.append("titulo")
    if text_chars < 20 and n_images:
        issues.append("escaneado")
    if n_images and (not tagged or figs_alt < len(figs) or len(figs) == 0) and "escaneado" not in issues:
        issues.append("imagen_sin_alt")
    if fields_unnamed:
        issues.append("campo_sin_nombre")
    if tables and "TH" not in names:
        issues.append("tabla_sin_encabezados")
    if not_embedded:
        issues.append("fuentes_no_incrustadas")
    if text_chars and not any(n in ("H1", "H2", "H3", "H") for n in names):
        issues.append("sin_titulos")
    if not pdfua:
        issues.append("no_pdfua")
    return {
        "archivo": path.name, "paginas": len(doc), "etiquetado": tagged, "idioma": lang, "titulo": title,
        "caracteres_texto": text_chars, "imagenes": n_images, "figuras_con_alt": figs_alt, "campos": len(widgets),
        "campos_sin_nombre": fields_unnamed, "tablas": tables, "fuentes_no_incrustadas": not_embedded, "pdfua_declarado": pdfua,
        "etiquetas": {t: names.count(t) for t in sorted(set(names))}, "hallazgos": issues,
    }
