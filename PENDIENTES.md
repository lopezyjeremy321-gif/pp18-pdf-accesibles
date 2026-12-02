# Pendientes · PP18

- [ ] **Prueba con lector de pantalla (NVDA)** de al menos 4 PDF (escaneado, tabla, imágenes, formulario) siguiendo `docs/PRUEBA-LECTOR-DE-PANTALLA.md`. Es manual y la hace una persona.
- [ ] **Revisión humana real.** En esta demo la aprobación la hizo Claude por instrucción de Jeremy (DECISIONES 10). Si Jeremy quiere, puede revisar en http://127.0.0.1:4370 (`python -m remedia.revision Jeremy`); cualquier edición anula la aprobación y obliga a regenerar.
- [ ] **Campos rellenables en el PDF.** Typst no los crea; hoy la versión rellenable es el formulario HTML. Opción: agregar los campos con pikepdf y etiquetarlos como `Form` con `TU`.
- [ ] **Folletos de imprenta:** etiquetar el original en vez de reconstruirlo, para conservar el diseño exacto.
- [ ] **OCR:** el corte de párrafos en escaneados falla (unió los párrafos en 3 de 4 escaneados). Probar con la distancia entre renglones relativa a la altura de letra.
- [ ] Lighthouse de la página en producción.
- [ ] Probar con PDF largos (más de 20 páginas) y medir segundos por página.
