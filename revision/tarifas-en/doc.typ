#set document(title: "Permit Fee Schedule 2027", author: "Ozama County (demo)")
#set text(lang: "en", font: "Atkinson Hyperlegible", size: 11.5pt, fill: rgb("#16202b"))
#set page(paper: "us-letter", margin: (x: 2.2cm, y: 2.4cm), numbering: "1 / 1", header: align(right, text(size: 8.5pt, fill: rgb("#4a5662"), "Ozama County (demo)")))
#set par(leading: 0.72em, spacing: 1.05em, justify: false)
#show heading: set text(font: "Fraunces", weight: "bold", fill: rgb("#123a63"))
#show heading.where(level: 1): set text(size: 21pt)
#show heading.where(level: 2): set text(size: 14.5pt)
#show heading: set block(above: 1.3em, below: 0.7em)
#set table(stroke: (x, y) => (bottom: 0.6pt + rgb("#9aa7b4")), inset: 7pt, fill: (x, y) => if y == 0 { rgb("#e3ebf4") })
#show table.cell.where(y: 0): set text(weight: "bold")

= #"Permit Fee Schedule 2027"

#"Fees apply from January 1, 2027. Payment by card adds a 2.5% processing fee."

#figure(table(columns: 4, align: left, table.header([#"Permit type"], [#"Base fee"], [#"Per inspection"], [#"Processing time"]), [#"Fence"], [#"$45"], [#"$20"], [#"5 days"], [#"Deck or porch"], [#"$120"], [#"$35"], [#"10 days"], [#"Roof replacement"], [#"$150"], [#"$40"], [#"7 days"], [#"New home"], [#"$1,200"], [#"$60"], [#"30 days"], [#"Solar panels"], [#"$90"], [#"$35"], [#"7 days"]), caption: [#"Building permit fees"])

#"Questions: Permits Office, weekdays 8 a.m. to 4 p.m."
