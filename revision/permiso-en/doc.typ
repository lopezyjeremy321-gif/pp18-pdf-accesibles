#set document(title: "Fence Permit Application", author: "Ozama County (demo)")
#set text(lang: "en", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Ozama County (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Fence Permit Application"

#"Complete all fields. Submit to the Permits Office with a site sketch."

*#"Owner full name"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Property address"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Phone number"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Email"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Fence height in feet"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

*#"Fence material"* \
#box(width: 1fr, stroke: (bottom: 0.6pt + rgb("#5b6875")), height: 1.1em)

#box(width: 0.9em, height: 0.9em, stroke: 0.8pt + rgb("#33414f")) #"I confirm the fence is inside my property line"

#"Signature and date are collected in person."

#text(size: 10pt, fill: rgb("#4a5662"), "This form is also available as an accessible web version you can fill out online.")
