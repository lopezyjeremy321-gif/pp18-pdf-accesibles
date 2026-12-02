# Prueba con lector de pantalla (NVDA) · protocolo

> La hace una persona. Las comprobaciones automáticas no sustituyen escuchar el documento.

**Equipo:** Windows 11, NVDA 2026 (gratis, nvaccess.org), Adobe Acrobat Reader actualizado (preferencia: "Leer siempre como documento etiquetado").
**Muestra mínima por paquete:** 1 documento de cada tipo (texto, tabla, imágenes, formulario, escaneado, dos columnas) en cada idioma.

| # | Paso | Qué debe pasar | Resultado |
|---|---|---|---|
| 1 | Abrir el PDF | NVDA anuncia el **título del documento** (no el nombre del archivo) | |
| 2 | `Insert+F7` → Encabezados | Aparecen el H1 y los H2 en orden, con su nivel | |
| 3 | `H` / `Shift+H` | Salta entre títulos | |
| 4 | Lectura continua (`Insert+↓`) | Lee en el orden lógico; en dos columnas, termina la izquierda antes de la derecha; no lee el encabezado de página repetido | |
| 5 | Idioma | En el documento en español, la voz cambia a español sola | |
| 6 | `L` en una lista | Anuncia "lista con N elementos" | |
| 7 | `T` en una tabla, luego `Ctrl+Alt+flechas` | Anuncia filas y columnas y lee el **encabezado de columna** al moverse | |
| 8 | `G` en una imagen | Lee el texto alternativo aprobado; nunca "imagen" a secas | |
| 9 | Formulario web (versión HTML) con `Tab` | Cada campo anuncia su etiqueta y tipo; la casilla anuncia "casilla de verificación no marcada" | |
| 10 | Documento escaneado | Se lee como texto normal (ya no es una imagen) | |

**Registro:** fecha, versión de NVDA y Reader, documento, resultado por paso, observaciones. Se guarda en `verificacion/nvda.md`.

---

# Screen reader test (NVDA) · protocol

A person runs it. Automated checks don't replace listening to the document. Same steps as above: title announced, heading list (`Insert+F7`), heading navigation, logical reading order (two columns read left then right, running header skipped), automatic language switch, lists (`L`), tables with column headers (`T`, `Ctrl+Alt+arrows`), images read with their approved alt text (`G`), web form fields announced with label and type, scanned documents read as real text.
