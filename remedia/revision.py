"""Revisión humana de los 20 documentos (solo en esta computadora: 127.0.0.1:4370).
Por documento: página original, bloques extraídos (tipo y texto editables), textos alternativos propuestos y hallazgos.
Aprobar es por documento y queda en la bitácora; editar un documento aprobado anula la aprobación.
Uso: python -m remedia.revision [revisor]"""
from __future__ import annotations

import json
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REV = ROOT / "revision"
UI = Path(__file__).resolve().parent / "revision_ui"
PORT = 4370
MAX_BODY = 200_000
TYPES = {"header", "h1", "h2", "p", "list", "table", "figure", "field"}
_lock = threading.Lock()


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%S")


def validate_blocks(blocks: list, old: list) -> list:
    """Solo se aceptan tipos conocidos y los campos de cada tipo; las imágenes no se pueden inventar ni cambiar de archivo."""
    srcs = {b["src"] for b in old if b["t"] == "figure"}
    out = []
    for b in blocks:
        t = b.get("t")
        if t not in TYPES:
            raise ValueError(f"tipo no válido: {t}")
        if t == "figure":
            if b.get("src") not in srcs:
                raise ValueError("imagen desconocida")
            alt = str(b.get("alt", "")).strip()
            if not alt:
                raise ValueError("toda imagen necesita texto alternativo")
            nb = {**next(x for x in old if x.get("src") == b["src"]), "alt": alt[:600]}
        elif t == "list":
            items = [str(x).strip() for x in b.get("items", []) if str(x).strip()]
            if not items:
                raise ValueError("lista vacía")
            nb = {"t": t, "items": items}
        elif t == "table":
            header = [str(x).strip() for x in b.get("header", [])]
            rows = [[str(c).strip() for c in r] for r in b.get("rows", [])]
            if not header or any(len(r) != len(header) for r in rows):
                raise ValueError("cada fila de la tabla debe tener tantas celdas como el encabezado")
            nb = {"t": t, "header": header, "rows": rows, "caption": (str(b.get("caption") or "").strip() or None)}
        elif t == "field":
            nb = {"t": t, "kind": "check" if b.get("kind") == "check" else "text", "label": str(b.get("label", "")).strip()}
            if not nb["label"]:
                raise ValueError("todo campo necesita etiqueta")
        else:
            text = str(b.get("text", "")).strip()
            if not text:
                continue  # bloque vaciado = eliminado
            nb = {"t": t, "text": text}
            if b.get("ocr_conf") is not None:
                nb["ocr_conf"] = b["ocr_conf"]
        out.append(nb)
    if not any(b["t"] == "h1" for b in out):
        raise ValueError("el documento necesita un título principal (h1)")
    return out


def apply_change(model: dict, change: dict, reviewer: str) -> dict:
    entry = {"at": now(), "by": reviewer}
    if "bloques" in change:
        new = validate_blocks(change["bloques"], model["bloques"])
        if new != model["bloques"]:
            entry["bloques_cambiados"] = sum(1 for a, b in zip(new, model["bloques"]) if a != b) + abs(len(new) - len(model["bloques"]))
            model["bloques"] = new
            model["titulo"] = next(b["text"] for b in new if b["t"] == "h1")
            if model.get("aprobado"):
                model["aprobado"] = False
                entry["aprobacion_anulada"] = True
    if "idioma" in change and change["idioma"] in ("es", "en") and change["idioma"] != model["idioma"]:
        entry["idioma"] = change["idioma"]
        model["idioma"] = change["idioma"]
    if "aprobado" in change and bool(change["aprobado"]) != model.get("aprobado"):
        model["aprobado"] = bool(change["aprobado"])
        entry["aprobado"] = model["aprobado"]
    if len(entry) > 2:
        model.setdefault("log", []).append(entry)
    return model


def docs() -> list[str]:
    return sorted(p.name for p in REV.iterdir() if (p / "modelo.json").exists())


def make_handler(reviewer: str):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _send(self, code, body: bytes, ctype):
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Content-Security-Policy", "default-src 'self'; img-src 'self'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(body)

        def _json(self, code, obj):
            self._send(code, json.dumps(obj, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

        def do_GET(self):
            p = self.path.split("?")[0]
            if p == "/api/docs":
                with _lock:
                    out = []
                    for d in docs():
                        m = json.loads((REV / d / "modelo.json").read_text(encoding="utf-8"))
                        out.append({"slug": d, **{k: m[k] for k in ("archivo", "origen", "idioma", "titulo", "paginas", "bloques", "aprobado", "log")},
                                    "hallazgos": m["diagnostico_antes"]["hallazgos"]})
                return self._json(200, {"docs": out, "revisor": reviewer})
            if p.startswith("/img/"):  # /img/<doc>/<archivo.png> o /img/<doc>/pagina-1.png
                parts = p.split("/")
                if len(parts) != 4 or parts[2] not in docs():
                    return self._send(404, b"no", "text/plain")
                d, name = parts[2], parts[3]
                if name.startswith("pagina-"):
                    import pymupdf
                    f = REV / d / f"_{name}"
                    if not f.exists():
                        pg = int(name.split("-")[1].split(".")[0]) - 1
                        pymupdf.open(ROOT / "muestras" / "antes" / f"{d}.pdf")[pg].get_pixmap(dpi=120).save(f)
                else:
                    f = (REV / d / name).resolve()
                    if f.parent != (REV / d).resolve():
                        return self._send(404, b"no", "text/plain")
                if not f.is_file():
                    return self._send(404, b"no", "text/plain")
                return self._send(200, f.read_bytes(), "image/png")
            name = "index.html" if p == "/" else p.lstrip("/")
            f = (UI / name).resolve()
            if f.parent != UI.resolve() or not f.is_file():
                return self._send(404, b"no", "text/plain")
            types = {".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8"}
            return self._send(200, f.read_bytes(), types.get(f.suffix, "application/octet-stream"))

        def do_POST(self):
            n = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(min(n, MAX_BODY + 1))
            if self.headers.get("X-Revision") != "1" or n > MAX_BODY:
                return self._json(403, {"error": "petición no permitida"})
            d = self.path.rsplit("/", 1)[-1]
            if not self.path.startswith("/api/doc/") or d not in docs():
                return self._json(404, {"error": "documento"})
            try:
                with _lock:
                    path = REV / d / "modelo.json"
                    m = json.loads(path.read_text(encoding="utf-8"))
                    apply_change(m, json.loads(body), reviewer)
                    path.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
                return self._json(200, {"aprobado": m["aprobado"], "bloques": m["bloques"], "log": m["log"], "titulo": m["titulo"]})
            except (ValueError, KeyError) as e:
                return self._json(400, {"error": str(e)})

    return H


if __name__ == "__main__":
    who = sys.argv[1] if len(sys.argv) > 1 else "Jeremy"
    print(f"Revisión en http://127.0.0.1:{PORT} (revisor: {who})")
    ThreadingHTTPServer(("127.0.0.1", PORT), make_handler(who)).serve_forever()
