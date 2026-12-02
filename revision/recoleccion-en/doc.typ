#set document(title: "Trash and Recycling Pickup Schedule", author: "Ozama County (demo)")
#set text(lang: "en", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Ozama County (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Trash and Recycling Pickup Schedule"

== #"North zone"

#"Trash: Monday and Thursday."

#"Recycling: every other Wednesday."

#"Bulk items: first Saturday of the month."

== #"South zone"

#"Trash: Tuesday and Friday."

#"Recycling: every other Thursday."

#"Bulk items: third Saturday of the month."

#"Place bins at the curb by 6 a.m. Holidays move pickup one day later."
