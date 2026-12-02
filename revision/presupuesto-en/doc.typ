#set document(title: "Budget Summary, Fiscal Year 2027", author: "Ozama County (demo)")
#set text(lang: "en", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Ozama County (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Budget Summary, Fiscal Year 2027"

#"Total general fund: $48.6 million, 3.1% more than the previous year."

#figure(table(columns: 4, align: left, table.header([#"Department"], [#"2026"], [#"2027"], [#"Change"]), [#"Public safety"], [#"$19.2M"], [#"$20.1M"], [#"+4.7%"], [#"Public works"], [#"$9.8M"], [#"$10.0M"], [#"+2.0%"], [#"Parks"], [#"$4.1M"], [#"$4.3M"], [#"+4.9%"], [#"Libraries"], [#"$3.0M"], [#"$3.0M"], [#"0.0%"], [#"Administration"], [#"$11.0M"], [#"$11.2M"], [#"+1.8%"]), caption: [#"General fund by department"])

#figure(image("presupuesto-en-p1-img1.png", width: 100%, alt: "Bar chart of general fund by department: Public safety $20.1M, Administration $11.2M, Public works $10.0M, Parks $4.3M, Libraries $3.0M."))
