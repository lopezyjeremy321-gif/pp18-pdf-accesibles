"""PDF → modelo estructurado (JSON) para remediar. Todo sale del PDF: texto y tamaños de letra, tablas por líneas,
imágenes, campos de formulario y, si es escaneado, OCR (RapidOCR, local).
El modelo pasa por revisión humana antes de generar el PDF accesible."""
from __future__ import annotations

import re
from pathlib import Path

import pymupdf

from .diagnostico import find_tables

ES_WORDS = {"el", "la", "de", "que", "y", "en", "los", "las", "del", "para", "con", "por", "una", "su"}
EN_WORDS = {"the", "and", "of", "to", "in", "for", "on", "with", "your", "by", "is", "are", "at"}
BULLET = re.compile(r"^\s*[•·▪\-–]\s+")


def guess_lang(text: str) -> str:
    w = re.findall(r"[a-záéíóúñü]+", text.lower())
    return "es" if sum(x in ES_WORDS for x in w) >= sum(x in EN_WORDS for x in w) else "en"


def order_columns(items: list[dict], mid: float) -> list[dict]:
    """Orden de lectura con columnas: en cada franja donde hay bloques a izquierda y derecha, primero toda la izquierda."""
    items = sorted(items, key=lambda b: (round(b["y0"]), b["x0"]))
    out, band = [], []

    def flush():
        band.sort(key=lambda b: (0 if b["x1"] <= mid + 10 else 1, b["y0"]))
        out.extend(band)
        band.clear()

    for b in items:
        full = b["x0"] < mid - 10 and b["x1"] > mid + 10
        if full:
            flush()
            out.append(b)
        else:
            band.append(b)
    flush()
    return out


def classify(size: float, bold: bool, y0: float, first_page: bool) -> str:
    if size <= 9.5 and y0 < 90 and first_page:
        return "header"
    if size >= 17:
        return "h1"
    if bold and size >= 12.5:
        return "h2"
    return "p"


def text_page(page, pno: int, work: Path, stem: str) -> list[dict]:
    mid = page.rect.width / 2
    tables = find_tables(page)
    tboxes = [pymupdf.Rect(t.bbox) for t in tables]
    widgets = list(page.widgets())
    items = []
    for b in page.get_text("dict")["blocks"]:
        if b.get("type") != 0:
            continue
        r = pymupdf.Rect(b["bbox"])
        if any(tb.contains(pymupdf.Point((r.x0 + r.x1) / 2, (r.y0 + r.y1) / 2)) for tb in tboxes):
            continue
        spans = [s for ln in b["lines"] for s in ln["spans"] if s["text"].strip()]
        if not spans:
            continue
        lines = [" ".join(s["text"] for s in ln["spans"]).strip() for ln in b["lines"]]
        if sum(bool(BULLET.match(x)) for x in lines) > 1:  # varias viñetas en un bloque: una por elemento
            parts = []
            for x in lines:
                if BULLET.match(x) or not parts:
                    parts.append(x)
                else:
                    parts[-1] += " " + x
            for k, x in enumerate(parts):
                items.append({"t": "p", "text": re.sub(r"\s+", " ", x), "bold": False, "size": spans[0]["size"],
                              "x0": r.x0, "y0": r.y0 + k * 0.01, "x1": r.x1, "y1": r.y1})
            continue
        text = re.sub(r"\s+", " ", " ".join(lines)).strip()
        size = max(s["size"] for s in spans)
        bold = all(s["flags"] & 16 or "Bold" in s["font"] for s in spans)
        items.append({"t": classify(size, bold, r.y0, pno == 0), "text": text, "bold": bold, "size": size,
                      "x0": r.x0, "y0": r.y0, "x1": r.x1, "y1": r.y1})
    for t, tb in zip(tables, tboxes):
        rows = t.rows
        items.append({"t": "table", "header": rows[0], "rows": rows[1:], "caption": None, "x0": tb.x0, "y0": tb.y0, "x1": tb.x1, "y1": tb.y1})
    for k, info in enumerate(page.get_image_info(xrefs=True)):
        r = pymupdf.Rect(info["bbox"])
        img = work / f"{stem}-p{pno + 1}-img{k + 1}.png"
        page.get_pixmap(clip=r, dpi=110).save(img)
        items.append({"t": "figure", "src": img.name, "alt": "", "x0": r.x0, "y0": r.y0, "x1": r.x1, "y1": r.y1,
                      "w": round(r.width), "h": round(r.height)})
    # campos: la etiqueta es el texto inmediatamente encima (texto) o a la derecha (casilla)
    for w in widgets:
        wr = w.rect
        cands = [it for it in items if it["t"] == "p" and abs(it["y1"] - wr.y0) < 16 and it["x0"] <= wr.x0 + 4] if w.field_type_string == "Text" else \
                [it for it in items if it["t"] == "p" and abs((it["y0"] + it["y1"]) / 2 - (wr.y0 + wr.y1) / 2) < 8 and it["x0"] >= wr.x1 - 2]
        label = cands[0]["text"] if cands else (w.field_label or w.field_name)
        for c in cands[:1]:
            items.remove(c)
        items.append({"t": "field", "kind": "check" if w.field_type_string == "CheckBox" else "text", "label": label,
                      "x0": wr.x0, "y0": wr.y0 - 14, "x1": wr.x1, "y1": wr.y1})
    ordered = order_columns(items, mid)
    # leyenda de tabla: línea en negrita pequeña justo antes de la tabla
    for i, it in enumerate(ordered):
        if it["t"] == "table" and i and ordered[i - 1]["t"] == "p" and ordered[i - 1]["bold"]:
            it["caption"] = ordered[i - 1]["text"]
            ordered[i - 1]["t"] = "drop"
    return [b for b in ordered if b["t"] != "drop"]


MODELS = Path(__file__).resolve().parent.parent / "modelos"


def ocr_reader():
    import easyocr
    if not hasattr(ocr_reader, "_r"):
        MODELS.mkdir(exist_ok=True)
        ocr_reader._r = easyocr.Reader(["es", "en"], gpu=False, model_storage_directory=str(MODELS), verbose=False)
    return ocr_reader._r


def skew_angle(img, span: float = 3.0, step: float = 0.1) -> float:
    """Ángulo de inclinación por perfil de proyección: el giro que deja los renglones más "nítidos"."""
    import numpy as np
    from PIL import Image
    small = Image.fromarray(img).resize((img.shape[1] // 4, img.shape[0] // 4))
    ink = 255 - np.asarray(small, dtype=np.float32)
    best, best_a = -1.0, 0.0
    for a in np.arange(-span, span + step / 2, step):
        rows = np.asarray(Image.fromarray(ink).rotate(float(a), resample=Image.BILINEAR), dtype=np.float32).sum(axis=1)
        score = float(np.var(np.diff(rows)))
        if score > best:
            best, best_a = score, float(a)
    return round(best_a, 2)


def deskew(img):
    import numpy as np
    from PIL import Image
    a = skew_angle(img)
    if abs(a) < 0.05:
        return img
    return np.asarray(Image.fromarray(img).rotate(a, resample=Image.BICUBIC, fillcolor=255))


def ocr_page(page, pno: int) -> list[dict]:
    """OCR local con EasyOCR (español e inglés, con acentos). Une líneas en párrafos por la distancia vertical;
    el título se reconoce por la altura de letra. Guarda la confianza media para la revisión humana."""
    import numpy as np
    zoom = 250 / 72
    pix = page.get_pixmap(dpi=250, colorspace=pymupdf.csGRAY)
    img = deskew(np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width))
    res = ocr_reader().readtext(img, paragraph=False)
    lines = []
    for box, text, score in res:
        ys = [p[1] for p in box]
        xs = [p[0] for p in box]
        lines.append({"text": text.strip(), "x0": min(xs) / zoom, "x1": max(xs) / zoom, "y0": min(ys) / zoom, "y1": max(ys) / zoom,
                      "h": (max(ys) - min(ys)) / zoom, "score": float(score)})
    # una línea visual puede venir en varios trozos: agrupar por renglón y ordenar cada renglón de izquierda a derecha
    lines.sort(key=lambda l: (l["y0"] + l["y1"]) / 2)
    rows: list[list[dict]] = []
    for l in lines:
        c = (l["y0"] + l["y1"]) / 2
        if rows and abs(c - sum((x["y0"] + x["y1"]) / 2 for x in rows[-1]) / len(rows[-1])) < l["h"] * 0.5:
            rows[-1].append(l)
        else:
            rows.append([l])
    merged = []
    for r in rows:
        r.sort(key=lambda x: x["x0"])
        merged.append({"text": " ".join(x["text"] for x in r), "x0": min(x["x0"] for x in r), "x1": max(x["x1"] for x in r),
                       "y0": min(x["y0"] for x in r), "y1": max(x["y1"] for x in r), "h": max(x["h"] for x in r),
                       "scores": [x["score"] for x in r]})
    if not merged:
        return []
    hs = sorted(l["h"] for l in merged)
    med = hs[len(hs) // 2]
    gaps = sorted(b["y0"] - a["y1"] for a, b in zip(merged, merged[1:]))
    gap_line = gaps[len(gaps) // 3] if gaps else med * 0.3  # separación típica entre renglones del mismo párrafo
    items, cur = [], None
    for k, l in enumerate(merged):
        if k == 0 and pno == 0 and l["h"] < med * 0.95 and l["y0"] < 90:
            kind = "header"
        else:
            kind = "h1" if l["h"] > med * 1.35 else "p"
        if cur is not None and kind == cur["t"] and kind in ("p", "h1") and l["y0"] - cur["y1"] < gap_line + med * 0.2:
            cur["text"] += " " + l["text"]
            cur["y1"] = l["y1"]
            cur["scores"] += l["scores"]
            continue
        cur = {"t": kind, "text": l["text"], "x0": l["x0"], "y0": l["y0"], "x1": l["x1"], "y1": l["y1"], "scores": list(l["scores"])}
        items.append(cur)
    for it in items:
        it["text"] = re.sub(r"\s+([.,;:])", r"\1", it["text"])
        sc = it.pop("scores")
        it["ocr_conf"] = round(sum(sc) / len(sc), 3)
    return items


def group_lists(blocks: list[dict]) -> list[dict]:
    out = []
    for b in blocks:
        if b["t"] == "p" and BULLET.match(b["text"]):
            item = BULLET.sub("", b["text"])
            if out and out[-1]["t"] == "list":
                out[-1]["items"].append(item)
            else:
                out.append({"t": "list", "items": [item]})
        else:
            out.append(b)
    return out


def extract(path: Path, work: Path) -> dict:
    work.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(path)
    stem = path.stem
    scanned = sum(len(p.get_text().strip()) for p in doc) < 20
    blocks = []
    for pno, page in enumerate(doc):
        blocks += ocr_page(page, pno) if scanned else text_page(page, pno, work, stem)
    blocks = group_lists(blocks)
    for b in blocks:
        for k in ("x0", "y0", "x1", "y1", "bold", "size"):
            b.pop(k, None)
    alltext = " ".join(b.get("text", "") + " " + " ".join(b.get("items", [])) for b in blocks)
    h1 = next((b["text"] for b in blocks if b["t"] == "h1"), path.stem)
    return {"archivo": path.name, "origen": "ocr" if scanned else "texto", "idioma": guess_lang(alltext), "titulo": h1,
            "paginas": len(doc), "bloques": blocks}
