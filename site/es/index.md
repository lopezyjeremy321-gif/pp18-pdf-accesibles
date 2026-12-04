---
title: "PDF accesibles en marca blanca para agencias | Jeiperd"
description: "Remediación de PDF en marca blanca para agencias con gobiernos locales de EE. UU.: PDF/UA-1 validado con veraPDF, inglés y español. Pide la muestra gratis."
url: "https://pp18-pdf-accesibles.vercel.app/es/"
lang: "es"
updated: "2026-12-04"
---

## Medido en 20 documentos demo

Veinte PDF de un condado ficticio (“Condado de Ozama (demo)”), diez en inglés y diez en español, hechos con los defectos de siempre: sin etiquetas, títulos “Microsoft Word”, tablas dibujadas con líneas, imágenes sin texto alternativo, campos sin nombre, dos columnas y escaneados torcidos. Todas las cifras salen de verificacion/resultados.json.

**0 / 20**originales que pasan PDF/UA-1 (veraPDF)

**20 / 20**remediados que pasan PDF/UA-1 (veraPDF)

**128 → 0**problemas en lenguaje llano, antes → después

**89 %**títulos, elementos de lista, celdas y campos que la máquina recuperó, antes de la revisión

**1,3 %**peor tasa de error por carácter del OCR en los escaneados, antes de la revisión

**6 / 6**imágenes con texto alternativo revisado

Los 20 documentos: qué fallaba y qué dice veraPDF ahora
| Documento | Tipo | Problemas encontrados | veraPDF antes | veraPDF después | Archivos |
| Board of Commissioners — Regular Meeting Minutes (EN) | Texto | sin etiquetas, sin idioma, título “Microsoft Word…”, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/acta-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/acta-en.pdf) |
| Junta de Comisionados — Acta de sesión ordinaria (ES) | Texto | sin etiquetas, sin idioma, título “Microsoft Word…”, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/acta-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/acta-es.pdf) |
| Public Notice: Water Main Repair (EN) | Escaneado | sin etiquetas, sin idioma, título “Microsoft Word…”, solo imagen, sin texto, no declara PDF/UA | 5 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/aviso-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/aviso-en.pdf) |
| Aviso público: reparación de tubería de agua (ES) | Escaneado | sin etiquetas, sin idioma, título “Microsoft Word…”, solo imagen, sin texto, no declara PDF/UA | 5 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/aviso-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/aviso-es.pdf) |
| Letter to Residents About Property Reassessment (EN) | Escaneado | sin etiquetas, sin idioma, título “Microsoft Word…”, solo imagen, sin texto, no declara PDF/UA | 5 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/carta-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/carta-en.pdf) |
| Carta a los residentes sobre la reevaluación de propiedades (ES) | Escaneado | sin etiquetas, sin idioma, título “Microsoft Word…”, solo imagen, sin texto, no declara PDF/UA | 5 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/carta-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/carta-es.pdf) |
| Ozama River Park Reopens (EN) | Imágenes | sin etiquetas, sin idioma, título “Microsoft Word…”, imagen sin texto alternativo, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/folleto-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/folleto-en.pdf) |
| Reabre el Parque del Río Ozama (ES) | Imágenes | sin etiquetas, sin idioma, título “Microsoft Word…”, imagen sin texto alternativo, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/folleto-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/folleto-es.pdf) |
| Fence Permit Application (EN) | Formulario | sin etiquetas, sin idioma, título “Microsoft Word…”, campo sin nombre, fuentes sin incrustar, sin títulos, no declara PDF/UA | 10 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/permiso-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/permiso-en.pdf) · [formulario web](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-en.html) |
| Solicitud de permiso de verja (ES) | Formulario | sin etiquetas, sin idioma, título “Microsoft Word…”, campo sin nombre, fuentes sin incrustar, sin títulos, no declara PDF/UA | 10 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/permiso-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/permiso-es.pdf) · [formulario web](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-es.html) |
| Budget Summary, Fiscal Year 2027 (EN) | Tabla | sin etiquetas, sin idioma, título “Microsoft Word…”, imagen sin texto alternativo, tabla sin encabezados, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/presupuesto-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/presupuesto-en.pdf) |
| Resumen del presupuesto, año fiscal 2027 (ES) | Tabla | sin etiquetas, sin idioma, título “Microsoft Word…”, imagen sin texto alternativo, tabla sin encabezados, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/presupuesto-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/presupuesto-es.pdf) |
| ADA Grievance Form (EN) | Formulario | sin etiquetas, sin idioma, título “Microsoft Word…”, campo sin nombre, fuentes sin incrustar, sin títulos, no declara PDF/UA | 10 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/queja-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/queja-en.pdf) · [formulario web](https://pp18-pdf-accesibles.vercel.app/formularios/queja-en.html) |
| Formulario de queja ADA (ES) | Formulario | sin etiquetas, sin idioma, título “Microsoft Word…”, campo sin nombre, fuentes sin incrustar, sin títulos, no declara PDF/UA | 10 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/queja-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/queja-es.pdf) · [formulario web](https://pp18-pdf-accesibles.vercel.app/formularios/queja-es.html) |
| Trash and Recycling Pickup Schedule (EN) | Dos columnas | sin etiquetas, sin idioma, título “Microsoft Word…”, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/recoleccion-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/recoleccion-en.pdf) |
| Calendario de recogida de basura y reciclaje (ES) | Dos columnas | sin etiquetas, sin idioma, título “Microsoft Word…”, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/recoleccion-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/recoleccion-es.pdf) |
| Permit Fee Schedule 2027 (EN) | Tabla | sin etiquetas, sin idioma, título “Microsoft Word…”, tabla sin encabezados, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/tarifas-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/tarifas-en.pdf) |
| Tarifas de permisos 2027 (ES) | Tabla | sin etiquetas, sin idioma, título “Microsoft Word…”, tabla sin encabezados, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/tarifas-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/tarifas-es.pdf) |
| Voter Guide: How to Vote in the County Election (EN) | Texto | sin etiquetas, sin idioma, título “Microsoft Word…”, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/votacion-en.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/votacion-en.pdf) |
| Guía del votante: cómo votar en la elección del condado (ES) | Texto | sin etiquetas, sin idioma, título “Microsoft Word…”, fuentes sin incrustar, sin títulos, no declara PDF/UA | 7 reglas fallan | cumple | [antes](https://pp18-pdf-accesibles.vercel.app/media/antes/votacion-es.pdf) · [después](https://pp18-pdf-accesibles.vercel.app/media/despues/votacion-es.pdf) |

## Lo que cambia para quien usa lector de pantalla

El aviso escaneado era la foto de una página. Ahora es texto con un título, tres párrafos, idioma y un título de documento real, y se sigue viendo como el original.

Antes: sin etiquetas, sin idioma, título “Microsoft Word…”, solo imagen, sin texto, no declara PDF/UA.

Después: Document 1 · H1 1 · P 3. veraPDF: cumple.

## Los formularios pasan a ser páginas web

Un formulario PDF es difícil de llenar con tecnología de apoyo. Cada formulario sale también como página HTML con etiquetas, tipos de campo y autocompletado. Estos formularios demo no envían nada.

- [Fence Permit Application](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-en.html) (EN)
- [Solicitud de permiso de verja](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-es.html) (ES)
- [ADA Grievance Form](https://pp18-pdf-accesibles.vercel.app/formularios/queja-en.html) (EN)
- [Formulario de queja ADA](https://pp18-pdf-accesibles.vercel.app/formularios/queja-es.html) (ES)

## Cómo trabajo

- Me envías los PDF bajo NDA. Los archivos del cliente nunca van a git y se borran 30 días después de la entrega.
- El sistema diagnostica cada archivo, extrae la estructura, pasa OCR a los escaneados y propone texto alternativo para las imágenes.
- Una persona revisa cada documento junto a la página original y lo aprueba. No se genera nada hasta que todos estén aprobados.
- El sistema genera los PDF/UA-1 etiquetados y los formularios HTML, y veraPDF los valida.
- Recibes los archivos, el informe de veraPDF y la lista de lo que necesita una decisión del dueño del contenido.

## Precio

Lotes de 20 documentos cortos (1–3 páginas) de US$300 a US$900 según tablas, formularios y escaneados; los largos se cotizan por página. La muestra de 3 documentos es gratis.

[Agenda 15 minutos](https://cal.com/viralclip-studio/15min)

## Lo que esto no es

- No es un certificado de cumplimiento. veraPDF revisa las reglas de PDF/UA-1 que una máquina puede comprobar; sigue haciendo falta una prueba con lector de pantalla (NVDA), y el protocolo está en el repositorio.
- Los documentos y el condado son inventados. No se usaron archivos de ningún gobierno real.
- En esta demo el paso de revisión lo hizo Claude por instrucción de Jeremy, y el registro de cada documento lo dice. Con clientes, una persona revisa y aprueba cada documento.

## Lo que todavía no está resuelto

- Typst no crea campos rellenables en el PDF, así que el PDF accesible muestra casillas con su etiqueta para imprimir y la versión rellenable es el formulario HTML.
- Los folletos de imprenta se rehacen con un diseño limpio; conservar el diseño exacto exigiría etiquetar el original en un editor de PDF.
- En los escaneados, el OCR juntó párrafos y confundió signos (“resident;”); la revisión lo corrigió, y para eso existe ese paso.

Plantillas: [subcontrato y NDA](https://github.com/lopezyjeremy321-gif/pp18-pdf-accesibles/blob/main/docs/PLANTILLA-SUBCONTRATO.md) · [protocolo de prueba con lector de pantalla](https://github.com/lopezyjeremy321-gif/pp18-pdf-accesibles/blob/main/docs/PRUEBA-LECTOR-DE-PANTALLA.md) · [código en GitHub](https://github.com/lopezyjeremy321-gif/pp18-pdf-accesibles)

## Preguntas frecuentes

### ¿Cuánto cuesta corregir un lote de PDF municipales para ADA Título II?

Los lotes de 20 documentos cortos (1 a 3 páginas) cuestan de US$300 a US$900 según tablas, formularios y escaneados; los largos se cotizan por página. La muestra de 3 documentos es gratis.

### ¿Mi agencia web puede revender la corrección de PDF accesibles con su propia marca?

Sí. El trabajo es en marca blanca y bajo NDA, pensado para agencias web y proveedores de accesibilidad con trabajo de ADA Título II. Las plantillas de subcontrato y NDA están en el repositorio.

### ¿Qué recibo exactamente cuando envío un lote de PDF?

Archivos PDF/UA-1 etiquetados, versiones HTML de los formularios, el informe de veraPDF y la lista de lo que necesita una decisión del dueño del contenido.

### ¿Pasar veraPDF significa que el PDF es totalmente accesible para quien usa lector de pantalla?

No. veraPDF revisa las reglas de PDF/UA-1 que una máquina puede comprobar; sigue haciendo falta una prueba con lector de pantalla (NVDA), y el protocolo está en el repositorio.

### ¿Qué pasa con los PDF de nuestro condado después de entregar el trabajo?

Los archivos del cliente se envían bajo NDA, nunca van a git y se borran 30 días después de la entrega.

### ¿Los formularios PDF corregidos se pueden seguir llenando?

La versión rellenable es el formulario HTML, con etiquetas, tipos de campo y autocompletado. El PDF accesible muestra casillas con su etiqueta para imprimir, porque Typst no crea campos rellenables.

### ¿Qué es PDF/UA-1 y en qué se diferencia de WCAG 2.1 AA?

PDF/UA-1 es la norma ISO para PDF accesibles: etiquetas, orden de lectura, idioma, texto alternativo y encabezados de tabla. WCAG 2.1 AA abarca el contenido web en general; un PDF/UA-1 etiquetado es la forma habitual de cumplir esos criterios dentro de un PDF.

### ¿Qué es veraPDF y con qué versión y perfil validas?

veraPDF es un validador de código abierto para normas PDF. Los archivos se revisan con veraPDF 1.30.4 y el perfil PDF/UA-1, antes y después de la corrección.

### ¿Qué significa que un PDF esté etiquetado?

Un PDF etiquetado lleva una estructura oculta que le dice a la tecnología de apoyo qué es título, párrafo, lista, tabla o imagen, y en qué orden leerlo. Sin etiquetas, el lector de pantalla tiene que adivinar.

### ¿Puedes arreglar PDF escaneados que son solo la foto de una página?

Sí. Los escaneados pasan por OCR y se convierten en texto real con títulos, párrafos, idioma y título de documento, y el resultado se sigue viendo como la página original.

### ¿Qué tan preciso es el OCR con escaneados torcidos o de baja calidad?

En la demo, el peor error por carácter fue 1,3 % antes de la revisión, con EasyOCR local y enderezado de página. El OCR unió párrafos y confundió signos, y la revisión humana lo corrigió.

### ¿Nuestros documentos se suben a una IA en la nube durante la corrección?

El OCR corre en local. Según la plantilla de subcontrato, la IA en la nube solo se usa con permiso escrito del contratista principal y con proveedores que no entrenan con los datos.

### ¿Quién escribe el texto alternativo de gráficos y fotos de nuestros PDF?

La IA lo propone a partir de la imagen y el texto de alrededor, incluidos los números de los gráficos, y una persona revisa y aprueba cada descripción. En la demo, 6 de 6 imágenes quedaron con texto revisado y uno se corrigió.

### ¿Una persona revisa cada documento corregido antes de entregarlo?

Sí. Una persona compara cada documento con la página original y lo aprueba, y no se genera nada hasta que todos los documentos del lote están aprobados. Si se edita un documento ya aprobado, la aprobación se anula.

### ¿El PDF corregido se verá igual que nuestro original?

En general sí: el aviso escaneado de la demo se sigue viendo como el original. El archivo se reconstruye con un diseño limpio en vez de parchearse, así que los folletos de imprenta no conservan su diseño exacto.

### ¿Puedes conservar el diseño exacto de un folleto de imprenta y hacerlo accesible?

Con este sistema todavía no. Conservar el diseño original exacto exigiría etiquetar el archivo original en un editor de PDF, y eso figura como no resuelto.

### ¿Por qué reconstruir el PDF en vez de parchear las etiquetas del original?

Reconstruir desde la estructura extraída da un archivo etiquetado limpio, con títulos, listas, encabezados de tabla, texto alternativo, idioma y título bien puestos. Se hace con Typst, y a cambio los diseños de imprenta complejos se simplifican.

### ¿Cómo tratas las tablas de tarifas y presupuestos dibujadas con líneas?

La tabla se detecta por sus líneas y las celdas del encabezado y se reconstruye como tabla real con encabezados de columna, para que el lector de pantalla anuncie el encabezado al moverse entre celdas.

### ¿Corriges el orden de lectura en boletines y calendarios a dos columnas?

Sí. Los documentos a dos columnas se etiquetan para que el lector de pantalla termine la columna izquierda antes de la derecha y no lea el encabezado repetido de cada página.

### ¿Por qué es un problema que un PDF tenga como título «Microsoft Word - documento.docx»?

El lector de pantalla anuncia el título del documento al abrirlo, así que un nombre de archivo de Word no le dice nada a la persona. La corrección pone un título real y descriptivo.

### ¿Por qué un PDF necesita idioma definido para los lectores de pantalla?

El idioma le indica al lector de pantalla qué voz y pronunciación usar. Sin él, un aviso en español puede leerse con pronunciación inglesa; en la demo se detectó el idioma en 20 de 20 archivos.

### ¿Un lector de pantalla puede leer un PDF sin etiquetas?

A menudo puede leer el texto suelto, pero sin títulos, listas, encabezados de tabla ni un orden fiable. Un escaneado que es solo imagen no tiene texto, así que no hay nada que leer hasta hacer OCR.

### ¿Qué es el Protocolo Matterhorn y cómo se usa aquí?

El Protocolo Matterhorn es una lista publicada de condiciones de fallo para revisar PDF/UA. El diagnóstico rápido propio se basa en él y explica cada problema en lenguaje llano antes de la validación oficial con veraPDF.

### ¿Un overlay de accesibilidad en la web del condado arregla los PDF que enlaza?

No. Un overlay actúa sobre la página web y no añade etiquetas, orden de lectura, idioma ni texto alternativo dentro de un PDF; hay que corregir el archivo en sí.

### ¿La Sección 508 es lo mismo que el Título II de la ADA para PDF accesibles?

No. La Sección 508 aplica a agencias federales y el Título II de la ADA a gobiernos estatales y locales. Ambas remiten a criterios basados en WCAG; esto es información general, no asesoría legal.

### ¿Firmas que nuestros PDF cumplen con la ADA o la Sección 508?

No. Recibes los archivos corregidos, el informe de antes y después y la prueba con lector de pantalla, pero el cumplimiento legal queda en manos del contratista principal y del cliente final. No es asesoría legal.

### ¿Cómo se hace la prueba manual con el lector de pantalla NVDA?

Una persona usa NVDA en Windows 11 con Adobe Acrobat Reader y comprueba 10 pasos: título, encabezados, orden de lectura, idioma, listas, tablas, imágenes, campos de formulario y escaneados leídos como texto.

### ¿Cuántos documentos de cada lote pasan la prueba con lector de pantalla?

El protocolo pide al menos un documento de cada tipo (texto, tabla, imágenes, formulario, escaneado, dos columnas) en cada idioma del lote.

### ¿Ya se hizo la prueba con lector de pantalla en los archivos de la demo?

Todavía no. La prueba manual con NVDA figura como pendiente en el repositorio; los resultados de la demo vienen de veraPDF y del diagnóstico propio.

### ¿Por qué convertir los formularios PDF en formularios web HTML?

Un formulario PDF es difícil de llenar con tecnología de apoyo. La versión HTML da a cada campo su etiqueta, su tipo y autocompletado, algo que manejan mucho mejor quienes usan lector de pantalla o teclado.

### ¿Los formularios web de la demo envían mis datos a algún sitio?

No. Los formularios de la demo no envían nada: el botón no envía y la página bloquea el envío de formularios. Aun así, no escribas datos personales reales.

### ¿Los formularios PDF corregidos se pueden imprimir y llenar a mano?

Sí. El PDF accesible muestra cada campo como una casilla con su etiqueta para imprimir, y la versión para llenar en línea es el formulario HTML.

### ¿Cómo pido la muestra gratis de 3 documentos?

Envía 3 PDF por correo a jeremy@jeiperdservices.com o reserva una llamada de 15 minutos desde la página. La muestra es gratis.

### ¿Por qué el precio del lote va de US$300 a US$900?

Las tablas, los formularios y los escaneados llevan más trabajo que el texto simple, así que un lote de 20 documentos cortos sube dentro del rango cuantos más tiene.

### ¿Cómo se cobra un documento de más de 3 páginas?

Los archivos largos se cotizan por página, fuera del precio del lote de 20 documentos.

### ¿Cuándo se paga un lote de corrección?

La plantilla de subcontrato fija el pago contra entrega, con la tarifa por página o por paquete que figure en la orden de trabajo.

### ¿Cuánto tarda en entregarse un lote?

Los plazos se fijan en cada orden de trabajo, no hay un plazo único. Pregúntalo al enviar el lote para que la fecha quede por escrito.

### ¿Vas a contactar directamente a nuestro cliente final, la ciudad o el condado?

No. El trabajo es en marca blanca y el subcontratista no contacta al cliente final salvo que el contratista principal lo pida.

### ¿Vas a usar los documentos de nuestros clientes como muestras de portafolio?

No. Los documentos del cliente se usan solo para el trabajo, no se publican ni se usan como muestra, no se comparten y se borran a los 30 días de la entrega, o antes si se pide.

### ¿Qué pasa si nuestros PDF contienen datos personales de residentes?

Los documentos con datos personales se marcan y se tratan con acceso mínimo, bajo el NDA de la plantilla de subcontrato.

### ¿Corriges PDF en español además de en inglés?

Sí. La demo tiene diez documentos en inglés y diez en español, y el OCR, la detección de idioma y el texto alternativo funcionan en ambos.

### ¿Qué tipos de documentos municipales cubre la demo?

Actas de sesión, avisos públicos, cartas a residentes, un folleto de parque, formularios de permiso y de queja ADA, un resumen de presupuesto, tarifas, un calendario de recogida y una guía del votante, en inglés y español.

### ¿Cuáles fueron los defectos más comunes en los PDF de la demo?

Sin etiquetas, sin idioma, títulos de Microsoft Word, fuentes sin incrustar, sin encabezados y sin declaración PDF/UA; algunos además tenían imágenes sin texto alternativo, tablas sin encabezados, campos sin nombre o escaneados solo de imagen.

### ¿Se usaron documentos reales de algún gobierno en esta demo?

No. Los 20 PDF y el Condado de Ozama (demo) son inventados y se generan en el repositorio; no se usó ningún archivo de un gobierno real.

### ¿Quién revisó los documentos de la demo?

En la demo la revisión la hizo Claude por instrucción de Jeremy, mirando la imagen de cada página, y el registro de cada documento lo dice. Con clientes, una persona revisa y aprueba cada documento.

### ¿Cuánta estructura recupera la máquina antes de la revisión humana?

Alrededor del 89 % de títulos, elementos de lista, celdas y campos en la demo, con los documentos de texto al 100 %. Los escaneados tenían párrafos unidos, y la revisión lo llevó al 100 %.

### ¿Cuánto tarda el procesamiento automático por página?

En la demo, el tiempo de máquina fue de 10,1 segundos por página. El tiempo de revisión humana va aparte.

### ¿Puedo descargar los PDF de antes y después de la demo?

Sí. La tabla de la página enlaza el archivo de antes y el de después de cada uno de los 20 documentos, además de la versión web de los cuatro formularios.

### ¿El código de la corrección es de código abierto?

Sí. El código está en GitHub con licencia MIT, y las fuentes Atkinson Hyperlegible y Fraunces tienen licencia SIL Open Font License.

### ¿Desde dónde trabajas y en qué zona horaria?

Jeremy López trabaja desde República Dominicana, en UTC-4. El contacto es por correo en jeremy@jeiperdservices.com o por WhatsApp.
