import copy
import json
import re
import sys
from pathlib import Path

import pymupdf
import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from remedia.diagnostico import diagnose, find_tables  # noqa: E402
from remedia.extraer import group_lists, guess_lang, order_columns  # noqa: E402
from remedia.generar import build_pdf, s, typst_source  # noqa: E402
from remedia.revision import apply_change, validate_blocks  # noqa: E402

ANTES = ROOT / "muestras" / "antes"


def test_el_pipeline_no_lee_la_verdad():
    """El pipeline no puede "hacer trampa" leyendo el contenido original: solo el PDF."""
    for f in (ROOT / "remedia").rglob("*.py"):
        assert not re.search(r"\bcontenido\b|fuente\.contenido|DOCS\[", f.read_text(encoding="utf-8")), f.name


def test_diagnostico_encuentra_lo_tipico():
    d = diagnose(ANTES / "permiso-en.pdf")
    assert {"sin_etiquetas", "sin_idioma", "titulo", "campo_sin_nombre", "sin_titulos"} <= set(d["hallazgos"])
    assert "tabla_sin_encabezados" not in d["hallazgos"], "las cajas del formulario no son una tabla"
    assert "escaneado" in diagnose(ANTES / "aviso-es.pdf")["hallazgos"]


def test_tabla_por_reglas():
    t = find_tables(pymupdf.open(ANTES / "tarifas-es.pdf")[0])
    assert len(t) == 1 and t[0].rows[0] == ["Tipo de permiso", "Tarifa base", "Por inspección", "Plazo"] and len(t[0].rows) == 6


def test_orden_de_columnas():
    b = lambda x0, x1, y, n: {"x0": x0, "x1": x1, "y0": y, "y1": y + 10, "n": n}  # noqa: E731
    items = [b(60, 500, 10, "titulo"), b(60, 250, 30, "izq1"), b(320, 500, 30, "der1"), b(60, 250, 50, "izq2"), b(320, 500, 50, "der2"), b(60, 500, 80, "pie")]
    assert [x["n"] for x in order_columns(items, 290)] == ["titulo", "izq1", "izq2", "der1", "der2", "pie"]


def test_listas_e_idioma():
    out = group_lists([{"t": "p", "text": "• uno"}, {"t": "p", "text": "• dos"}, {"t": "p", "text": "fin"}])
    assert out[0] == {"t": "list", "items": ["uno", "dos"]} and out[1]["t"] == "p"
    assert guess_lang("La sesión de la Junta del condado") == "es" and guess_lang("The meeting of the Board and the public") == "en"


def test_typst_no_interpreta_simbolos():
    assert s('Tarifa $45 #1 *nota* _x_') == '#"Tarifa $45 #1 *nota* _x_"'
    src = typst_source({"idioma": "es", "titulo": "T", "bloques": [{"t": "h1", "text": "T $"}, {"t": "p", "text": "precio $45 #a"}]})
    assert '#"precio $45 #a"' in src and 'lang: "es"' in src


def test_pdf_generado_pasa_el_diagnostico(tmp_path):
    model = {"idioma": "es", "titulo": "Prueba", "bloques": [
        {"t": "h1", "text": "Prueba"}, {"t": "p", "text": "Texto con $ y #."}, {"t": "list", "items": ["a", "b"]},
        {"t": "table", "caption": "Tabla", "header": ["A", "B", "C"], "rows": [["1", "2", "3"], ["4", "5", "6"]]}]}
    d = diagnose(build_pdf(model, tmp_path, tmp_path / "o.pdf"))
    assert d["hallazgos"] == [], d["hallazgos"]
    assert d["idioma"] == "es" and d["etiquetas"].get("TH") == 3 and d["etiquetas"].get("H1") == 1


BASE = {"idioma": "es", "titulo": "T", "aprobado": False, "log": [], "bloques": [
    {"t": "h1", "text": "T"}, {"t": "figure", "src": "a.png", "alt": "Mapa", "w": 1, "h": 1}, {"t": "p", "text": "x", "ocr_conf": 0.8}]}


def test_editar_documento_aprobado_anula_aprobacion():
    m = copy.deepcopy(BASE)
    apply_change(m, {"aprobado": True}, "Jeremy")
    b = copy.deepcopy(m["bloques"])
    b[2]["text"] = "y"
    apply_change(m, {"bloques": b}, "Jeremy")
    assert m["aprobado"] is False and m["log"][-1]["aprobacion_anulada"] and m["log"][-1]["by"] == "Jeremy"


def test_validaciones_de_revision():
    with pytest.raises(ValueError):
        validate_blocks([{"t": "p", "text": "sin título"}], BASE["bloques"])
    with pytest.raises(ValueError):
        validate_blocks([{"t": "h1", "text": "T"}, {"t": "figure", "src": "a.png", "alt": " "}], BASE["bloques"])
    with pytest.raises(ValueError):
        validate_blocks([{"t": "h1", "text": "T"}, {"t": "figure", "src": "../../secreto.png", "alt": "x"}], BASE["bloques"])
    with pytest.raises(ValueError):
        validate_blocks([{"t": "h1", "text": "T"}, {"t": "table", "header": ["a", "b"], "rows": [["1"]]}], BASE["bloques"])
    out = validate_blocks([{"t": "h1", "text": "T"}, {"t": "p", "text": "  "}], BASE["bloques"])
    assert out == [{"t": "h1", "text": "T"}], "un bloque vaciado se elimina"


def test_remediar_exige_todo_aprobado(tmp_path, monkeypatch):
    import scripts.remediar as rm
    d = tmp_path / "revision" / "x-es"
    d.mkdir(parents=True)
    (d / "modelo.json").write_text(json.dumps(BASE), encoding="utf-8")
    monkeypatch.setattr(rm, "ROOT", tmp_path)
    with pytest.raises(rm.NoAprobado):
        rm.main()
    assert not (tmp_path / "muestras").exists()
