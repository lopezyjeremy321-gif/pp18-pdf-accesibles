#set document(title: "Aviso público: reparación de tubería de agua", author: "Condado de Ozama (demo)")
#set text(lang: "es", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Condado de Ozama (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Aviso público: reparación de tubería de agua"

#"El Departamento de Obras Públicas reparará la tubería principal de la calle Duarte entre las avenidas 4 y 7 el 20 de abril de 2027."

#"El servicio de agua se cortará de 9 a. m. a 3 p. m. Habrá agua embotellada en la estación de bomberos de la avenida 5."

#"Para preguntas, llame a la línea de Obras Públicas en horario de oficina."
