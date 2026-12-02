"""Paso 1: diagnóstico "antes", extracción (texto u OCR) y propuestas de texto alternativo para los 20 PDF.
Deja revision/<doc>/modelo.json (para editar y aprobar) y revision/<doc>/crudo.json (lo que salió de la máquina, para medir).
Uso: python scripts/preparar.py [doc ...]"""
import copy
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from remedia.alt import propose_all  # noqa: E402
from remedia.diagnostico import diagnose  # noqa: E402
from remedia.extraer import extract  # noqa: E402


def main(only: list[str]):
    pdfs = sorted((ROOT / "muestras" / "antes").glob("*.pdf"))
    if only:
        pdfs = [p for p in pdfs if p.stem in only]
    for p in pdfs:
        work = ROOT / "revision" / p.stem
        work.mkdir(parents=True, exist_ok=True)
        t0 = time.time()
        diag = diagnose(p)
        t1 = time.time()
        model = extract(p, work)
        t2 = time.time()
        n_alt = propose_all(model, work)
        t3 = time.time()
        model["tiempos_s"] = {"diagnostico": round(t1 - t0, 1), "extraccion": round(t2 - t1, 1), "alt_ia": round(t3 - t2, 1)}
        model["diagnostico_antes"] = diag
        model["aprobado"] = False
        model["log"] = []
        (work / "crudo.json").write_text(json.dumps(copy.deepcopy(model), ensure_ascii=False, indent=1), encoding="utf-8")
        (work / "modelo.json").write_text(json.dumps(model, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{p.stem}: {len(diag['hallazgos'])} hallazgos, {model['origen']}, {len(model['bloques'])} bloques, {n_alt} alt, {t3 - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
