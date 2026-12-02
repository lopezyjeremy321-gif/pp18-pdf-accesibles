"""Genera los 20 PDF "antes" (inaccesibles a propósito, como muchos PDF municipales reales):
sin etiquetas, sin idioma, título de metadatos de Word, títulos que solo son letra grande, tablas dibujadas con líneas,
imágenes sin texto alternativo, campos de formulario sin nombre accesible, dos columnas, y escaneados (solo imagen).
Salida: muestras/antes/<doc>-<lang>.pdf"""
from __future__ import annotations

import io
import random
import sys
from pathlib import Path

import fitz  # PyMuPDF
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen import canvas

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from contenido import COUNTY, DOCS  # noqa: E402

OUT = HERE.parent / "muestras" / "antes"
W, H = letter
M = 60
FONT = ImageFont.truetype(str(HERE / "fonts" / "AtkinsonHyperlegible-Regular.ttf"), 22)
FONT_B = ImageFont.truetype(str(HERE / "fonts" / "AtkinsonHyperlegible-Bold.ttf"), 24)


def art(kind: str, block: dict, lang: str) -> Image.Image:
    im = Image.new("RGB", (900, 420), "#f4f1e8")
    d = ImageDraw.Draw(im)
    if kind == "map":
        d.rectangle([0, 300, 900, 420], fill="#9cc3d5")
        d.text((20, 360), "Río Ozama" if lang == "es" else "Ozama River", fill="#0f3a4a", font=FONT_B)
        d.rounded_rectangle([120, 60, 780, 290], radius=110, outline="#3d7a3a", width=10)
        d.rectangle([380, 140, 520, 210], fill="#e7b04a")
        d.text((392, 160), "Juegos" if lang == "es" else "Playground", fill="#222", font=FONT)
        d.rectangle([540, 150, 610, 200], fill="#7a8fb5")
        d.text((548, 160), "WC", fill="#fff", font=FONT)
        d.text((20, 20), "Av. Ozama: " + ("entrada" if lang == "es" else "entrance"), fill="#222", font=FONT)
    elif kind == "photo":
        d.rectangle([0, 0, 900, 420], fill="#cfe6f2")
        d.rectangle([0, 330, 900, 420], fill="#8fbf6a")
        d.polygon([(150, 330), (420, 200), (420, 220), (170, 330)], fill="#b8865b")
        d.rectangle([420, 120, 700, 210], fill="#e06a3b")
        d.polygon([(400, 120), (560, 50), (720, 120)], fill="#3b6ea5")
        for x in (430, 690):
            d.rectangle([x, 210, x + 10, 330], fill="#555")
    else:  # gráfico de barras desde la tabla
        rows = block["rows"]
        vals = [float(r[2].replace("$", "").replace("M", "").replace(",", ".")) for r in rows]
        mx = max(vals)
        for k, (r, v) in enumerate(sorted(zip(rows, vals), key=lambda x: -x[1])):
            y = 30 + k * 76
            d.text((20, y + 14), r[0], fill="#222", font=FONT)
            d.rectangle([300, y, 300 + int(560 * v / mx), y + 52], fill=["#1f5a8a", "#2f7bbf", "#5d9fd4", "#8fc0e6", "#b9d9f0"][k])
            d.text((310, y + 12), r[2], fill="#fff" if k < 3 else "#111", font=FONT_B)
    return im


class Doc:
    def __init__(self, c: canvas.Canvas):
        self.c, self.y = c, H - M

    def need(self, h: float):
        if self.y - h < M:
            self.c.showPage()
            self.y = H - M

    def text(self, s: str, size: float, bold=False, x=M, width=W - 2 * M, gap=6, color="#111111"):
        font = "Helvetica-Bold" if bold else "Helvetica"
        lines = simpleSplit(s, font, size, width)
        self.need(len(lines) * size * 1.3 + gap)
        self.c.setFont(font, size)
        self.c.setFillColor(HexColor(color))
        for ln in lines:
            self.y -= size * 1.3
            self.c.drawString(x, self.y, ln)
        self.y -= gap


def draw_blocks(dc: Doc, blocks, lang: str, slug: str, fields: list):
    c = dc.c
    for kind, val in blocks:
        if kind == "h1":
            dc.text(val, 20, bold=True, gap=10, color="#1b3d6d")
        elif kind == "h2":
            dc.text(val, 14, bold=True, gap=4, color="#1b3d6d")
        elif kind == "p":
            dc.text(val, 11)
        elif kind == "list":
            for item in val:
                dc.text("•  " + item, 11, x=M + 12, width=W - 2 * M - 12, gap=2)
            dc.y -= 4
        elif kind == "table":
            dc.text(val["caption"], 11, bold=True, gap=2)
            cols = len(val["header"])
            cw = (W - 2 * M) / cols
            rh = 20
            dc.need(rh * (len(val["rows"]) + 1) + 10)
            for r, row in enumerate([val["header"]] + val["rows"]):
                top = dc.y - r * rh
                if r == 0:
                    c.setFillColor(HexColor("#dfe7f2"))
                    c.rect(M, top - rh, W - 2 * M, rh, fill=1, stroke=0)
                c.setFillColor(HexColor("#111111"))
                c.setFont("Helvetica-Bold" if r == 0 else "Helvetica", 10)
                for k, cell in enumerate(row):
                    c.drawString(M + k * cw + 6, top - 14, cell)
                c.line(M, top - rh, W - M, top - rh)
            dc.y -= rh * (len(val["rows"]) + 1) + 14
        elif kind == "figure":
            src = next((v for k2, v in blocks if k2 == "table"), None)
            im = art(val["art"], src, lang)
            w = W - 2 * M
            h = w * im.height / im.width
            dc.need(h + 10)
            buf = io.BytesIO()
            im.save(buf, "PNG")
            c.drawImage(ImageReader(buf), M, dc.y - h, w, h)
            dc.y -= h + 12
        elif kind == "form":
            for label, typ in val:
                dc.need(40)
                c.setFont("Helvetica", 10)
                c.setFillColor(HexColor("#111111"))
                if typ == "check":
                    c.acroForm.checkbox(name=f"f{len(fields)}", x=M, y=dc.y - 16, size=12, borderWidth=1)  # sin tooltip: sin nombre accesible
                    c.drawString(M + 20, dc.y - 13, label)
                    dc.y -= 26
                else:
                    c.drawString(M, dc.y - 12, label)
                    c.acroForm.textfield(name=f"f{len(fields)}", x=M, y=dc.y - 38, width=W - 2 * M, height=20, borderWidth=1)
                    dc.y -= 46
                fields.append(label)
        elif kind == "columns":
            top, colw = dc.y, (W - 2 * M - 24) / 2
            bottoms = []
            for k, col in enumerate(val):
                dc.y = top
                for k2, v2 in col:
                    dc.text(v2, 14 if k2 == "h2" else 11, bold=(k2 == "h2"), x=M + k * (colw + 24), width=colw, gap=4)
                bottoms.append(dc.y)
            dc.y = min(bottoms) - 6


def make(slug: str, lang: str) -> Path:
    spec = DOCS[slug]
    path = OUT / f"{slug}-{lang}.pdf"
    c = canvas.Canvas(str(path), pagesize=letter)
    c.setTitle(f"Microsoft Word - {slug}_final_v3.docx")  # típico: título de archivo, no del documento
    c.setAuthor("county-user")
    dc = Doc(c)
    dc.text(COUNTY[lang], 9, color="#555555", gap=8)
    fields: list = []
    draw_blocks(dc, spec[lang], lang, slug, fields)
    c.save()
    if spec["kind"] == "escaneado":
        scan(path, slug)
    return path


def scan(path: Path, slug: str):
    """Simula un escaneo: página a imagen a 150 ppp, gris, leve giro y ruido. Queda sin texto."""
    rnd = random.Random(slug)
    src = fitz.open(path)
    out = fitz.open()
    for page in src:
        pix = page.get_pixmap(dpi=150, colorspace=fitz.csGRAY)
        im = Image.frombytes("L", (pix.width, pix.height), pix.samples)
        im = im.rotate(rnd.uniform(-1.2, 1.2), fillcolor=250, resample=Image.BICUBIC)
        noise = Image.effect_noise(im.size, 14).convert("L")
        im = Image.blend(im, noise, 0.08).filter(ImageFilter.GaussianBlur(0.4))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=70)
        p = out.new_page(width=page.rect.width, height=page.rect.height)
        p.insert_image(p.rect, stream=buf.getvalue())
    out.set_metadata({"title": "", "producer": "Scanner XS-200"})
    src.close()
    out.save(path)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for slug in DOCS:
        for lang in ("en", "es"):
            print(make(slug, lang).name)
