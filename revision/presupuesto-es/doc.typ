#set document(title: "Resumen del presupuesto, año fiscal 2027", author: "Condado de Ozama (demo)")
#set text(lang: "es", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Condado de Ozama (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Resumen del presupuesto, año fiscal 2027"

#"Fondo general total: 48,6 millones de dólares, un 3,1 % más que el año anterior."

#figure(table(columns: 4, align: left, table.header([#"Departamento"], [#"2026"], [#"2027"], [#"Cambio"]), [#"Seguridad pública"], [#"$19,2M"], [#"$20,1M"], [#"+4,7 %"], [#"Obras públicas"], [#"$9,8M"], [#"$10,0M"], [#"+2,0 %"], [#"Parques"], [#"$4,1M"], [#"$4,3M"], [#"+4,9 %"], [#"Bibliotecas"], [#"$3,0M"], [#"$3,0M"], [#"0,0 %"], [#"Administración"], [#"$11,0M"], [#"$11,2M"], [#"+1,8 %"]), caption: [#"Fondo general por departamento"])

#figure(image("presupuesto-es-p1-img1.png", width: 100%, alt: "Gráfico de barras del fondo general por departamento: Seguridad pública $20,1M; Administración $11,2M; Obras públicas $10,0M; Parques $4,3M; Bibliotecas $3,0M."))
