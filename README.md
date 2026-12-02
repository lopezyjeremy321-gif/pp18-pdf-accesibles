# PDF accesibles para gobiernos locales (PP18) · ADA Título II, inglés y español

Sistema para convertir PDF municipales inaccesibles en **PDF/UA-1 etiquetados** y **formularios web accesibles**, con **aprobación por documento** antes de generar nada y **validación oficial con veraPDF**. Pensado para venderse en marca blanca a agencias y proveedores de accesibilidad que tienen clientes de gobierno local en EE. UU.

Página del caso: https://pp18-pdf-accesibles.vercel.app/ (inglés) · Español: https://pp18-pdf-accesibles.vercel.app/es/ · [English README](README.en.md)

> **Es una demo.** Los 20 PDF y el "Condado de Ozama (demo)" son inventados y se generan aquí (`fuente/make_docs.py`). No se usó ningún documento de un gobierno real. **No es un certificado de cumplimiento.**

![Página del caso](docs/capturas/pagina-claro.png)

## Resultados medidos (`verificacion/resultados.json`)
| Medición | Resultado |
|---|---|
| Originales que pasan PDF/UA-1 en veraPDF 1.30.4 | **0 / 20** (722 comprobaciones fallidas) |
| Remediados que pasan PDF/UA-1 en veraPDF 1.30.4 | **20 / 20** (0 reglas fallidas) |
| Problemas del diagnóstico propio, antes → después | 128 → 0 |
| Estructura recuperada por la máquina antes de la revisión (títulos, listas, celdas, campos) | 88,7 % (los 16 de texto al 100 %; 3 escaneados con los párrafos unidos) |
| Estructura tras la revisión | 100 % |
| Error por carácter del OCR en los 4 escaneados, antes de la revisión | 0,3 % a 1,3 % (EasyOCR, con enderezado) |
| Idioma detectado | 20 / 20 |
| Imágenes con texto alternativo (propuesto por IA, revisado) | 6 / 6 (1 corregido) |
| Tiempo de máquina | 10,1 s por página |
| Página del caso: axe (WCAG 2.2 AA) en EN, ES y 4 formularios, claro y oscuro | 0 violaciones · sin scroll horizontal en móvil |
| Pruebas | 10 |

**Sobre la revisión:** en esta demo la hizo Claude por instrucción de Jeremy ("apruébalos todos y sigue"), mirando la imagen de cada página. Queda en el registro de cada documento y en [DECISIONES](DECISIONES.md) (punto 10). Con clientes, una persona aprueba cada documento.

## Cómo funciona
1. `scripts/preparar.py`: diagnóstico (basado en PDF/UA-1 y el Protocolo Matterhorn), extracción de estructura, OCR de escaneados y propuesta de texto alternativo.
2. `python -m remedia.revision Jeremy` → http://127.0.0.1:4370: revisión junto a la página original. Editar anula la aprobación.
3. `scripts/remediar.py`: se niega si falta una aprobación. Genera PDF/UA-1 con Typst y formularios HTML, y valida antes y después con veraPDF.
4. `scripts/medir.py`: compara contra la verdad de referencia (`fuente/contenido.py`, que el sistema nunca lee).
5. `scripts/build_site.py` y `scripts/verify_site.py`: página del caso y verificación con axe.

Comandos y reglas: [AGENTS.md](AGENTS.md). Decisiones: [DECISIONES.md](DECISIONES.md). Pendientes: [PENDIENTES.md](PENDIENTES.md).

## Plantillas
- [Subcontrato y NDA (ES/EN)](docs/PLANTILLA-SUBCONTRATO.md)
- [Protocolo de prueba con lector de pantalla (NVDA)](docs/PRUEBA-LECTOR-DE-PANTALLA.md)

## Lo que todavía no está resuelto
- Typst no crea campos rellenables: el PDF accesible muestra casillas para imprimir y la versión rellenable es el formulario HTML.
- Los folletos de imprenta se reconstruyen con un diseño limpio, no con el diseño original.
- El OCR une párrafos en los escaneados; lo arregla la revisión.
- Falta la prueba manual con lector de pantalla.

## Licencia
Código MIT. Fuentes Atkinson Hyperlegible y Fraunces bajo SIL Open Font License.

Jeremy López · Jeiperd Solutions · jeremy@jeiperdservices.com
