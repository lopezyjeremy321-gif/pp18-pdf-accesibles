#set document(title: "Junta de Comisionados — Acta de sesión ordinaria", author: "Condado de Ozama (demo)")
#set text(lang: "es", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Condado de Ozama (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Junta de Comisionados — Acta de sesión ordinaria"

#"Fecha: 12 de marzo de 2027. Lugar: Palacio del Condado, sala 2B. La presidenta Ana Ventura abrió la sesión a las 6:02 p. m."

== #"Miembros presentes"

- #"Ana Ventura, presidenta"
- #"Luis Ortega, vicepresidente"
- #"Marta Cruz"
- #"Daniel Peña"

== #"Aprobación del orden del día"

#"La comisionada Cruz propuso aprobar el orden del día. Lo secundó el comisionado Peña. Aprobado 4 a 0."

== #"Comentarios del público"

#"Dos residentes hablaron sobre la iluminación de las paradas de la ruta 9. La Junta pidió un informe para la sesión de abril."

== #"Cierre"

#"La sesión terminó a las 7:15 p. m. Acta preparada por la Secretaría del Condado."
