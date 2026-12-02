"""Propuesta de texto alternativo con Claude (Claude Code sin interfaz, solo con la herramienta de lectura de archivos
para ver la imagen). Es una PROPUESTA: una persona la revisa y aprueba antes de generar el PDF.
Con clientes se usa la API oficial; la suscripción del desarrollador solo para pruebas propias."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

CLAUDE = shutil.which("claude.cmd") or shutil.which("claude")
MAX_ALT = 250


def propose(img: Path, context: dict) -> str:
    lang = "Spanish" if context["idioma"] == "es" else "English"
    prompt = (
        f"Read the image file {img.name} in the current folder. It appears in a public county document titled "
        f"\"{context['titulo']}\". Text right before it: \"{context.get('antes', '')[:300]}\". Text right after it: \"{context.get('despues', '')[:300]}\".\n"
        f"Write alternative text in {lang} for a screen reader user, following WCAG 1.1.1: say what the image communicates in this document, "
        f"include every number or label shown if it is a chart or map, do not start with 'Image of' or 'Picture of', no more than {MAX_ALT} characters. "
        "If the image only repeats nearby text or is decorative, answer with an empty string.\n"
        "Reply with only JSON: {\"alt\": \"...\"}"
    )
    out = subprocess.run([CLAUDE, "-p", "--output-format", "json", "--tools", "Read", "--allowedTools", "Read", "--strict-mcp-config", "--effort", "low"],
                         input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=str(img.parent), timeout=300)
    if out.returncode != 0:
        raise RuntimeError((out.stderr or out.stdout)[:300])
    res = json.loads(out.stdout)["result"]
    m = re.search(r"\{.*\}", res, re.S)
    alt = json.loads(m.group(0))["alt"] if m else res
    return alt.strip()[:MAX_ALT]


def propose_all(model: dict, work: Path) -> int:
    blocks = model["bloques"]
    n = 0
    for k, b in enumerate(blocks):
        if b["t"] != "figure":
            continue
        txt = lambda x: x.get("text") or " ".join(x.get("items", [])) or x.get("caption") or ""  # noqa: E731
        ctx = {"idioma": model["idioma"], "titulo": model["titulo"],
               "antes": txt(blocks[k - 1]) if k else "", "despues": txt(blocks[k + 1]) if k + 1 < len(blocks) else ""}
        b["alt_propuesto"] = propose(work / b["src"], ctx)
        b["alt"] = b["alt_propuesto"]
        n += 1
    return n
