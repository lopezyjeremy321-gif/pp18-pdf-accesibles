"""Mide el pipeline contra la verdad de referencia (fuente/contenido.py), que el pipeline nunca lee.
Compara lo que sacó la máquina (crudo.json) y lo que quedó tras la revisión humana (modelo.json).
Salida: verificacion/resultados.json"""
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "fuente"))
from contenido import DOCS  # noqa: E402


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s.lower()).strip()


def flat_truth(blocks) -> list[tuple[str, str]]:
    out = []
    for t, v in blocks:
        if t in ("h1", "h2", "p"):
            out.append((t, v))
        elif t == "list":
            out += [("li", x) for x in v]
        elif t == "table":
            out += [("th", x) for x in v["header"]] + [("td", c) for r in v["rows"] for c in r]
        elif t == "figure":
            out.append(("figure", v["truth"]))
        elif t == "form":
            out += [("field", label) for label, _ in v]
        elif t == "columns":
            for col in v:
                out += flat_truth(col)
    return out


def flat_model(blocks) -> list[tuple[str, str]]:
    out = []
    for b in blocks:
        t = b["t"]
        if t in ("h1", "h2", "p"):
            out.append((t, b["text"]))
        elif t == "list":
            out += [("li", x) for x in b["items"]]
        elif t == "table":
            out += [("th", x) for x in b["header"]] + [("td", c) for r in b["rows"] for c in r]
        elif t == "figure":
            out.append(("figure", b.get("alt", "")))
        elif t == "field":
            out.append(("field", b["label"]))
    return out


def cer(ref: str, hyp: str) -> float:
    a, b = norm(ref), norm(hyp)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1] / max(1, len(a))


def score(truth, model) -> dict:
    T, M = flat_truth(truth), flat_model(model["bloques"])
    text_t = " ".join(v for t, v in T if t != "figure")
    text_m = " ".join(v for t, v in M if t != "figure")
    sim = difflib.SequenceMatcher(None, norm(text_t), norm(text_m), autojunk=False).ratio()
    # estructura: cada elemento de la verdad (no imagen) debe aparecer con el MISMO tipo y texto casi igual (≥ 0,9)
    hits, used, pos = 0, set(), []
    struct = [(t, v) for t, v in T if t != "figure"]
    for t, v in struct:
        best, best_k = 0.0, None
        for k, (tm, vm) in enumerate(M):
            if k in used or tm != t:
                continue
            r = difflib.SequenceMatcher(None, norm(v), norm(vm), autojunk=False).ratio()
            if r > best:
                best, best_k = r, k
        if best >= 0.9:
            hits += 1
            used.add(best_k)
            pos.append(best_k)
    # orden de lectura: de los elementos encontrados, qué parte de los pares consecutivos conserva el orden
    order = sum(1 for a, b in zip(pos, pos[1:]) if b > a) / max(1, len(pos) - 1) if len(pos) > 1 else None
    figs_t = sum(1 for t, _ in T if t == "figure")
    figs_alt = sum(1 for t, v in M if t == "figure" and v.strip())
    return {"texto_similitud": round(sim, 3), "estructura": f"{hits}/{len(struct)}", "estructura_pct": round(hits / max(1, len(struct)), 3),
            "orden_lectura": round(order, 3) if order is not None else None, "imagenes": figs_t, "imagenes_con_alt": figs_alt, "_text": text_m}


def main():
    rev = ROOT / "revision"
    despues = json.loads((ROOT / "verificacion" / "despues.json").read_text(encoding="utf-8")) if (ROOT / "verificacion" / "despues.json").exists() else {}
    docs, tot = {}, {"paginas": 0, "hallazgos_antes": 0, "hallazgos_despues": 0, "maquina_s": 0.0}
    for d in sorted(p.name for p in rev.iterdir() if (p / "modelo.json").exists()):
        slug, lang = d.rsplit("-", 1)
        truth = DOCS[slug][lang]
        crudo = json.loads((rev / d / "crudo.json").read_text(encoding="utf-8"))
        final = json.loads((rev / d / "modelo.json").read_text(encoding="utf-8"))
        sc, sf = score(truth, crudo), score(truth, final)
        r = {"tipo": DOCS[slug]["kind"], "origen": crudo["origen"], "paginas": crudo["paginas"], "idioma_detectado_ok": crudo["idioma"] == lang,
             "maquina": {k: v for k, v in sc.items() if not k.startswith("_")}, "tras_revision": {k: v for k, v in sf.items() if not k.startswith("_")},
             "hallazgos_antes": crudo["diagnostico_antes"]["hallazgos"], "tiempos_s": crudo["tiempos_s"],
             "alt_editados_por_revisor": sum(1 for a, b in zip([x for x in crudo["bloques"] if x["t"] == "figure"], [x for x in final["bloques"] if x["t"] == "figure"]) if a.get("alt") != b.get("alt")),
             "aprobado": final.get("aprobado"), "aprobado_por": next((e["by"] for e in reversed(final.get("log", [])) if e.get("aprobado")), None)}
        if crudo["origen"] == "ocr":
            truth_text = " ".join(v for t, v in flat_truth(truth) if t != "figure")
            r["ocr_cer_maquina"] = round(cer(truth_text, sc["_text"]), 4)
            r["ocr_cer_tras_revision"] = round(cer(truth_text, sf["_text"]), 4)
        if d in despues:
            r["hallazgos_despues"] = despues[d]["despues"]["hallazgos"]
            r["etiquetas_despues"] = despues[d]["despues"]["etiquetas"]
            r["html_formulario"] = despues[d]["html"]
            r["verapdf_antes"] = despues[d].get("verapdf_antes")
            r["verapdf_despues"] = despues[d].get("verapdf_despues")
            tot["hallazgos_despues"] += len(r["hallazgos_despues"])
        docs[d] = r
        tot["paginas"] += r["paginas"]
        tot["hallazgos_antes"] += len(r["hallazgos_antes"])
        tot["maquina_s"] += sum(crudo["tiempos_s"].values())
    vals = list(docs.values())
    summary = {
        "documentos": len(vals), "paginas": tot["paginas"],
        "hallazgos_antes": tot["hallazgos_antes"], "hallazgos_despues": tot["hallazgos_despues"] if despues else None,
        "estructura_maquina_pct": round(sum(v["maquina"]["estructura_pct"] for v in vals) / len(vals), 3),
        "estructura_tras_revision_pct": round(sum(v["tras_revision"]["estructura_pct"] for v in vals) / len(vals), 3),
        "texto_similitud_maquina": round(sum(v["maquina"]["texto_similitud"] for v in vals) / len(vals), 3),
        "texto_similitud_tras_revision": round(sum(v["tras_revision"]["texto_similitud"] for v in vals) / len(vals), 3),
        "ocr_cer_maquina": [v["ocr_cer_maquina"] for v in vals if "ocr_cer_maquina" in v],
        "ocr_cer_tras_revision": [v["ocr_cer_tras_revision"] for v in vals if "ocr_cer_tras_revision" in v],
        "imagenes_con_alt": f'{sum(v["tras_revision"]["imagenes_con_alt"] for v in vals)}/{sum(v["tras_revision"]["imagenes"] for v in vals)}',
        "alt_editados_por_revisor": sum(v["alt_editados_por_revisor"] for v in vals),
        "idioma_detectado_ok": f'{sum(v["idioma_detectado_ok"] for v in vals)}/{len(vals)}',
        "maquina_segundos_por_pagina": round(tot["maquina_s"] / max(1, tot["paginas"]), 1),
        "aprobados": f'{sum(1 for v in vals if v["aprobado"])}/{len(vals)}',
        "verapdf_ua1_antes_cumplen": f'{sum(1 for v in vals if (v.get("verapdf_antes") or {}).get("cumple"))}/{len(vals)}' if despues else None,
        "verapdf_ua1_despues_cumplen": f'{sum(1 for v in vals if (v.get("verapdf_despues") or {}).get("cumple"))}/{len(vals)}' if despues else None,
        "verapdf_comprobaciones_fallidas_antes": sum((v.get("verapdf_antes") or {}).get("comprobaciones_fallidas", 0) for v in vals) if despues else None,
        "verapdf_version": "veraPDF 1.30.4, perfil PDF/UA-1",
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps({"resumen": summary, "documentos": docs}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
