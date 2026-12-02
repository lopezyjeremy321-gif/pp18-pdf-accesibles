# AGENTS.md · PP18 PDF accesibles (ADA Title II)

## Comandos (siempre con `.venv/Scripts/python.exe`)
| Qué | Comando |
|---|---|
| 20 PDF demo "antes" | `python fuente/make_docs.py` |
| 1. Diagnóstico, extracción, OCR y propuestas de alt | `python scripts/preparar.py [doc …]` → `revision/<doc>/modelo.json` y `crudo.json` |
| 2. Revisión humana | `python -m remedia.revision Jeremy` → http://127.0.0.1:4370 (la demo se aprobó con `scripts/revision_delegada_2026-12-01.py`, ver DECISIONES 10) |
| 3. Generar PDF/UA-1 y formularios web | `python scripts/remediar.py` (se niega si falta una aprobación) |
| Medición contra la verdad | `python scripts/medir.py` → `verificacion/resultados.json` |
| Página del caso | `python scripts/build_site.py` y `python scripts/verify_site.py` |
| Pruebas | `python -m pytest -q tests` |
| Desplegar | `git push` a `main` (Vercel `pp18-pdf-accesibles`, Root Directory `site`) |

Puertos: 4370–4379. Modelos de OCR en `modelos/` (no van a git).

## Reglas
- El paquete `remedia/` **nunca** lee `fuente/contenido.py` (la verdad de referencia): lo vigila `tests/test_pipeline.py`.
- Nada se genera sin los 20 documentos aprobados por una persona. No agregar "aprobar todo".
- Los textos alternativos de la IA son propuestas; el revisor los aprueba. Con clientes, IA solo con permiso escrito y por la API oficial.
- No certificar cumplimiento. Documentos de clientes bajo NDA, fuera de git y borrados a los 30 días.
- veraPDF 1.30.4 (perfil PDF/UA-1) instalado con autorización de Jeremy el 2026-12-01; lo usa `remedia/verapdf.py` (ruta en la variable `VERAPDF`). El diagnóstico propio es el primer filtro; la validación oficial es veraPDF.
