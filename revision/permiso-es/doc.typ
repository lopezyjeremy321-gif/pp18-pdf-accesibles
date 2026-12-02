#set document(title: "Solicitud de permiso de verja", author: "Condado de Ozama (demo)")
#set text(lang: "es", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Condado de Ozama (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Solicitud de permiso de verja"

#"Complete todos los campos. Entréguela en la Oficina de Permisos con un croquis del terreno."

*#"Nombre completo del propietario"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Dirección de la propiedad"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Teléfono"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Correo electrónico"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Altura de la verja en pies"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Material de la verja"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

#box(width: 0.9em, height: 0.9em, stroke: 0.8pt + rgb("#33414f")) #"Confirmo que la verja está dentro de mi propiedad"

#"La firma y la fecha se toman en persona."

#text(size: 10pt, fill: rgb("#4a5662"), "Este formulario también está disponible en versión web accesible para llenarlo en línea.")
