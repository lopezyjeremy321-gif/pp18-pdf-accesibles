"""Paso 3 (solo con los 20 documentos aprobados): genera el PDF accesible (PDF/UA-1) de cada uno, la versión web de los
formularios, y el diagnóstico "después". Uso: python scripts/remediar.py"""
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from remedia.diagnostico import diagnose  # noqa: E402
from remedia.generar import build_form_html, build_pdf  # noqa: E402
from remedia.verapdf import available, validate  # noqa: E402


class NoAprobado(RuntimeError):
    pass


def main():
    rev = ROOT / "revision"
    models = {p.name: json.loads((p / "modelo.json").read_text(encoding="utf-8")) for p in sorted(rev.iterdir()) if (p / "modelo.json").exists()}
    pend = [k for k, m in models.items() if not m.get("aprobado")]
    if pend:
        raise NoAprobado(f"faltan {len(pend)} aprobaciones humanas: {pend}")
    out = ROOT / "muestras" / "despues"
    res = {}
    for slug, m in models.items():
        t0 = time.time()
        pdf = build_pdf(m, rev / slug, out / f"{slug}.pdf")
        html = build_form_html(m, ROOT / "site" / "formularios" / f"{slug}.html")
        res[slug] = {"generacion_s": round(time.time() - t0, 1), "despues": diagnose(pdf), "html": html.name if html else None}
        print(slug, res[slug]["despues"]["hallazgos"], flush=True)
    if available():  # validación oficial PDF/UA-1, antes y después
        va = validate(sorted((ROOT / "muestras" / "antes").glob("*.pdf")))
        vd = validate([out / f"{slug}.pdf" for slug in models])
        for slug in models:
            res[slug]["verapdf_antes"] = va.get(f"{slug}.pdf")
            res[slug]["verapdf_despues"] = vd.get(f"{slug}.pdf")
            print(slug, "veraPDF después:", "cumple" if vd.get(f"{slug}.pdf", {}).get("cumple") else vd.get(f"{slug}.pdf"), flush=True)
    (ROOT / "verificacion" / "despues.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
