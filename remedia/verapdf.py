"""Validación oficial PDF/UA-1 con veraPDF (instalado con autorización de Jeremy en D:\\ClaudeBrain\\apps\\verapdf).
Devuelve por archivo: cumple o no, reglas fallidas y comprobaciones fallidas, con el id de cada regla (cláusula de ISO 14289-1)."""
from __future__ import annotations

import os
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

VERAPDF = Path(os.environ.get("VERAPDF", r"D:\ClaudeBrain\apps\verapdf\verapdf.bat"))
JAVA_HOME = os.environ.get("JAVA_HOME", r"C:\Program Files\Eclipse Adoptium\jdk-21.0.13.9-hotspot")


def available() -> bool:
    return VERAPDF.exists()


def validate(paths: list[Path]) -> dict[str, dict]:
    env = {**os.environ, "JAVA_HOME": JAVA_HOME}
    out = subprocess.run(["cmd", "/c", str(VERAPDF), "-f", "ua1", "--format", "mrr", *[str(p) for p in paths]],
                         capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=900)
    xml = out.stdout[out.stdout.index("<?xml"):] if "<?xml" in out.stdout else out.stdout
    root = ET.fromstring(xml)
    res = {}
    for job in root.iter("job"):
        item = job.find("item")
        name = Path(item.findtext("name")).name if item is not None else "?"
        rep = job.find("validationReport")
        if rep is None:
            res[name] = {"cumple": False, "error": (job.findtext("taskException/exceptionMessage") or "sin reporte")[:200]}
            continue
        det = rep.find("details")
        rules = sorted({f'{r.get("clause")}-{r.get("testNumber")}' for r in det.iter("rule") if r.get("status") == "failed"})
        res[name] = {"cumple": rep.get("isCompliant") == "true", "reglas_fallidas": int(det.get("failedRules", 0)),
                     "comprobaciones_fallidas": int(det.get("failedChecks", 0)), "reglas": rules}
    return res
