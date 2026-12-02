#set document(title: "Letter to Residents About Property Reassessment", author: "Ozama County (demo)")
#set text(lang: "en", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Ozama County (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Letter to Residents About Property Reassessment"

#"Dear resident, the County will update property values in 2027. You will receive your new assessment by mail in June."

#"If you disagree with the value, you can file an appeal within 30 days. The appeal is free and can be filed online or in person."

#"Sincerely, Office of the Property Appraiser."
