"""Revisión del 2026-12-01, hecha por Claude por instrucción de Jeremy en el chat ("apruébalos todos y sigue").
Queda registrada así en el log de cada documento: no es una revisión humana. Las correcciones salen de mirar la imagen
de cada página escaneada (lo mismo que ve un revisor), nunca de fuente/contenido.py.
Uso (una sola vez): python scripts/revision_delegada_2026-12-01.py"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from remedia.revision import apply_change  # noqa: E402

REVISOR = "Claude (delegado por Jeremy en el chat, 2026-12-01)"

# Escaneados: el OCR juntó los párrafos y confundió signos. Texto según la imagen de la página.
PARRAFOS = {
    "aviso-en": [
        "The Public Works Department will repair the water main on Duarte Street between 4th and 7th Avenue on April 20, 2027.",
        "Water service will be interrupted from 9 a.m. to 3 p.m. Bottled water will be available at the fire station on 5th Avenue.",
        "For questions, call the Public Works line during business hours.",
    ],
    "aviso-es": [
        "El Departamento de Obras Públicas reparará la tubería principal de la calle Duarte entre las avenidas 4 y 7 el 20 de abril de 2027.",
        "El servicio de agua se cortará de 9 a. m. a 3 p. m. Habrá agua embotellada en la estación de bomberos de la avenida 5.",
        "Para preguntas, llame a la línea de Obras Públicas en horario de oficina.",
    ],
    "carta-en": [
        "Dear resident, the County will update property values in 2027. You will receive your new assessment by mail in June.",
        "If you disagree with the value, you can file an appeal within 30 days. The appeal is free and can be filed online or in person.",
        "Sincerely, Office of the Property Appraiser.",
    ],
    "carta-es": [
        "Estimado residente: el Condado actualizará el valor de las propiedades en 2027. Recibirá su nueva evaluación por correo en junio.",
        "Si no está de acuerdo con el valor, puede apelar en un plazo de 30 días. La apelación es gratuita y se presenta en línea o en persona.",
        "Atentamente, Oficina del Tasador de Propiedades.",
    ],
}
# Texto alternativo: una mayúscula de más.
ALT = {"folleto-es": [("área de Juegos", "área de juegos")]}


def main():
    rev = ROOT / "revision"
    for d in sorted(p for p in rev.iterdir() if (p / "modelo.json").exists()):
        path = d / "modelo.json"
        m = json.loads(path.read_text(encoding="utf-8"))
        blocks = [dict(b) for b in m["bloques"]]
        if d.name in PARRAFOS:
            keep = [b for b in blocks if b["t"] != "p"]
            blocks = keep + [{"t": "p", "text": t} for t in PARRAFOS[d.name]]
        for old, new in ALT.get(d.name, []):
            for b in blocks:
                if b["t"] == "figure":
                    b["alt"] = b["alt"].replace(old, new)
        apply_change(m, {"bloques": blocks}, REVISOR)
        apply_change(m, {"aprobado": True}, REVISOR)
        path.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
        print(d.name, "aprobado", m["aprobado"], "cambios:", m["log"][-2].get("bloques_cambiados", 0) if len(m["log"]) > 1 else 0)


if __name__ == "__main__":
    main()
