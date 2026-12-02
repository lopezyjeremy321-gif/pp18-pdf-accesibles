#set document(title: "Tarifas de permisos 2027", author: "Condado de Ozama (demo)")
#set text(lang: "es", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Condado de Ozama (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Tarifas de permisos 2027"

#"Las tarifas rigen desde el 1 de enero de 2027. El pago con tarjeta suma un cargo del 2,5 %."

#figure(table(columns: 4, align: left, table.header([#"Tipo de permiso"], [#"Tarifa base"], [#"Por inspección"], [#"Plazo"]), [#"Verja"], [#"$45"], [#"$20"], [#"5 días"], [#"Terraza o porche"], [#"$120"], [#"$35"], [#"10 días"], [#"Cambio de techo"], [#"$150"], [#"$40"], [#"7 días"], [#"Vivienda nueva"], [#"$1.200"], [#"$60"], [#"30 días"], [#"Paneles solares"], [#"$90"], [#"$35"], [#"7 días"]), caption: [#"Tarifas de permisos de construcción"])

#"Preguntas: Oficina de Permisos, de lunes a viernes de 8 a. m. a 4 p. m."
