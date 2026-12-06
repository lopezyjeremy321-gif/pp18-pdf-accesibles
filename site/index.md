---
title: "Accessible PDF remediation for agencies | Jeiperd"
description: "White-label PDF remediation for agencies serving US local governments: tagged PDF/UA-1 checked with veraPDF, in English and Spanish. Free 3-PDF sample."
url: "https://pp18-pdf-accesibles.vercel.app/"
lang: "en"
updated: "2026-12-06"
---

## Measured on 20 demo documents

Twenty PDFs from a fictional county (“Ozama County (demo)”), ten in English and ten in Spanish, built with the usual defects: no tags, “Microsoft Word” titles, tables drawn with lines, images without alt text, unnamed form fields, two columns and crooked scans. Every figure comes from verificacion/resultados.json.

**0 / 20**originals pass PDF/UA-1 (veraPDF)

**20 / 20**remediated files pass PDF/UA-1 (veraPDF)

**128 → 0**plain-language findings before → after

**89 %**headings, list items, table cells and fields recovered by the machine, before review

**1.3 %**worst OCR character error rate on the scans, before review

**6 / 6**images with reviewed alt text

The 20 documents: what was wrong and what veraPDF says now
| Document | Type | Problems found | veraPDF before | veraPDF after | Files |
| Board of Commissioners — Regular Meeting Minutes (EN) | Text | untagged, no language, “Microsoft Word…” title, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/acta-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/acta-en.pdf) |
| Junta de Comisionados — Acta de sesión ordinaria (ES) | Text | untagged, no language, “Microsoft Word…” title, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/acta-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/acta-es.pdf) |
| Public Notice: Water Main Repair (EN) | Scanned | untagged, no language, “Microsoft Word…” title, image only, no text, no PDF/UA claim | 5 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/aviso-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/aviso-en.pdf) |
| Aviso público: reparación de tubería de agua (ES) | Scanned | untagged, no language, “Microsoft Word…” title, image only, no text, no PDF/UA claim | 5 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/aviso-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/aviso-es.pdf) |
| Letter to Residents About Property Reassessment (EN) | Scanned | untagged, no language, “Microsoft Word…” title, image only, no text, no PDF/UA claim | 5 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/carta-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/carta-en.pdf) |
| Carta a los residentes sobre la reevaluación de propiedades (ES) | Scanned | untagged, no language, “Microsoft Word…” title, image only, no text, no PDF/UA claim | 5 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/carta-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/carta-es.pdf) |
| Ozama River Park Reopens (EN) | Images | untagged, no language, “Microsoft Word…” title, image without alt text, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/folleto-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/folleto-en.pdf) |
| Reabre el Parque del Río Ozama (ES) | Images | untagged, no language, “Microsoft Word…” title, image without alt text, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/folleto-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/folleto-es.pdf) |
| Fence Permit Application (EN) | Form | untagged, no language, “Microsoft Word…” title, unnamed field, fonts not embedded, no headings, no PDF/UA claim | 10 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/permiso-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/permiso-en.pdf) · [web form](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-en.html) |
| Solicitud de permiso de verja (ES) | Form | untagged, no language, “Microsoft Word…” title, unnamed field, fonts not embedded, no headings, no PDF/UA claim | 10 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/permiso-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/permiso-es.pdf) · [web form](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-es.html) |
| Budget Summary, Fiscal Year 2027 (EN) | Table | untagged, no language, “Microsoft Word…” title, image without alt text, table without headers, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/presupuesto-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/presupuesto-en.pdf) |
| Resumen del presupuesto, año fiscal 2027 (ES) | Table | untagged, no language, “Microsoft Word…” title, image without alt text, table without headers, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/presupuesto-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/presupuesto-es.pdf) |
| ADA Grievance Form (EN) | Form | untagged, no language, “Microsoft Word…” title, unnamed field, fonts not embedded, no headings, no PDF/UA claim | 10 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/queja-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/queja-en.pdf) · [web form](https://pp18-pdf-accesibles.vercel.app/formularios/queja-en.html) |
| Formulario de queja ADA (ES) | Form | untagged, no language, “Microsoft Word…” title, unnamed field, fonts not embedded, no headings, no PDF/UA claim | 10 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/queja-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/queja-es.pdf) · [web form](https://pp18-pdf-accesibles.vercel.app/formularios/queja-es.html) |
| Trash and Recycling Pickup Schedule (EN) | Two columns | untagged, no language, “Microsoft Word…” title, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/recoleccion-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/recoleccion-en.pdf) |
| Calendario de recogida de basura y reciclaje (ES) | Two columns | untagged, no language, “Microsoft Word…” title, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/recoleccion-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/recoleccion-es.pdf) |
| Permit Fee Schedule 2027 (EN) | Table | untagged, no language, “Microsoft Word…” title, table without headers, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/tarifas-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/tarifas-en.pdf) |
| Tarifas de permisos 2027 (ES) | Table | untagged, no language, “Microsoft Word…” title, table without headers, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/tarifas-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/tarifas-es.pdf) |
| Voter Guide: How to Vote in the County Election (EN) | Text | untagged, no language, “Microsoft Word…” title, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/votacion-en.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/votacion-en.pdf) |
| Guía del votante: cómo votar en la elección del condado (ES) | Text | untagged, no language, “Microsoft Word…” title, fonts not embedded, no headings, no PDF/UA claim | 7 rules failed | passes | [before](https://pp18-pdf-accesibles.vercel.app/media/antes/votacion-es.pdf) · [after](https://pp18-pdf-accesibles.vercel.app/media/despues/votacion-es.pdf) |

## What changes for a screen reader user

The scanned notice was a photo of a page. Now it is text with a heading, three paragraphs, a language and a real title; it still looks like the original.

Before: untagged, no language, “Microsoft Word…” title, image only, no text, no PDF/UA claim.

After: Document 1 · H1 1 · P 3. veraPDF: passes.

## Forms become web pages

A PDF form is hard to fill with assistive technology. Each form also ships as an HTML page with labels, field types and autocomplete. These demo forms send nothing.

- [Fence Permit Application](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-en.html) (EN)
- [Solicitud de permiso de verja](https://pp18-pdf-accesibles.vercel.app/formularios/permiso-es.html) (ES)
- [ADA Grievance Form](https://pp18-pdf-accesibles.vercel.app/formularios/queja-en.html) (EN)
- [Formulario de queja ADA](https://pp18-pdf-accesibles.vercel.app/formularios/queja-es.html) (ES)

## How I work

- You send the PDFs under NDA. Client files never go to git and are deleted 30 days after delivery.
- The pipeline diagnoses each file, extracts the structure, runs OCR on scans and drafts alt text for images.
- A person checks every document side by side with the original page and approves it. Nothing is generated until every document is approved.
- The system builds tagged PDF/UA-1 files and HTML forms, and veraPDF validates them.
- You get the files, the veraPDF report and a list of anything that needs a decision from the content owner.

## Price

Batches of 20 short documents (1–3 pages) from US$300 to US$900 depending on tables, forms and scans; longer files quoted per page. The 3-document sample is free.

[Book 15 minutes](https://cal.com/viralclip-studio/15min)

## What this is not

- Not a compliance certificate. veraPDF checks the machine-verifiable rules of PDF/UA-1; a screen-reader pass (NVDA) is still needed and the protocol is in the repo.
- The demo documents and county are invented. No real government's files were used.
- In this demo the review step was done by Claude on Jeremy's instruction, and each document's log says so. With clients, a person reviews and approves every document.

## What isn't solved yet

- Typst cannot create fillable PDF fields, so the accessible PDF shows labeled boxes for printing and the fillable version is the HTML form.
- Print-designed brochures are rebuilt with a clean layout; keeping the exact original design would need tagging the original in a PDF editor.
- On the scans, OCR merged paragraphs and mixed up punctuation (“resident;”); the review fixed it, which is why the review step exists.

Templates: [subcontract and NDA](https://github.com/lopezyjeremy321-gif/pp18-pdf-accesibles/blob/main/docs/PLANTILLA-SUBCONTRATO.md) · [screen-reader test protocol](https://github.com/lopezyjeremy321-gif/pp18-pdf-accesibles/blob/main/docs/PRUEBA-LECTOR-DE-PANTALLA.md) · [code on GitHub](https://github.com/lopezyjeremy321-gif/pp18-pdf-accesibles)

## Frequently asked questions

### How much does it cost to remediate a batch of municipal PDFs for ADA Title II?

Batches of 20 short documents (1 to 3 pages) cost US$300 to US$900 depending on tables, forms and scans; longer files are quoted per page. A 3-document sample is free.

### Can my web agency resell accessible PDF remediation under its own brand?

Yes. The work is white-label and under NDA, aimed at web agencies and accessibility vendors with ADA Title II work. Subcontract and NDA templates are in the repo.

### What exactly do I get back when I send a batch of PDFs?

Tagged PDF/UA-1 files, HTML versions of the forms, the veraPDF report and a list of anything that needs a decision from the content owner.

### Does passing veraPDF mean a PDF is fully accessible for screen reader users?

No. veraPDF checks the machine-verifiable rules of PDF/UA-1; a screen-reader pass with NVDA is still needed, and the test protocol is in the repo.

### What happens to our county's PDF files after the remediation is delivered?

Client files are sent under NDA, never go to git and are deleted 30 days after delivery.

### Will the remediated PDF forms still be fillable?

The fillable version is the HTML form, with labels, field types and autocomplete. The accessible PDF shows labeled boxes for printing, because Typst cannot create fillable PDF fields.

### What is PDF/UA-1 and how is it different from WCAG 2.1 AA?

PDF/UA-1 is the ISO standard for accessible PDF files: tags, reading order, language, alt text and table headers. WCAG 2.1 AA covers web content in general; a tagged PDF/UA-1 file is the usual way to meet those criteria inside a PDF.

### What is veraPDF and which version and profile do you validate with?

veraPDF is an open-source validator for PDF standards. The files are checked with veraPDF 1.30.4 using the PDF/UA-1 profile, both before and after remediation.

### What does it mean for a PDF to be tagged?

A tagged PDF carries a hidden structure that tells assistive technology what is a heading, paragraph, list, table or image, and in what order to read it. Without tags, a screen reader has to guess.

### Can you fix scanned PDFs that are just a photo of a page?

Yes. Scans go through OCR so they become real text with headings, paragraphs, a language and a title, and the result still looks like the original page.

### How accurate is the OCR on crooked or low-quality scans?

In the demo the worst character error rate was 1.3% before review, using local EasyOCR with page deskewing. OCR merged paragraphs and mixed up punctuation, and the human review fixed it.

### Are our documents uploaded to a cloud AI service during remediation?

OCR runs locally. Under the subcontract template, cloud AI is used only with the prime contractor's written permission and with providers that do not train on the data.

### Who writes the alt text for charts and photos in our PDFs?

AI drafts it from the image and the surrounding text, including the numbers in charts, and a person reviews and approves every description. In the demo, 6 of 6 images got reviewed alt text and one draft was corrected.

### Is every remediated document checked by a person before delivery?

Yes. A person checks each document side by side with the original page and approves it, and nothing is generated until every document in the batch is approved. Editing a document after approval cancels that approval.

### Will the remediated PDF look the same as our original?

Mostly yes: the scanned notice in the demo still looks like the original. The file is rebuilt with a clean layout rather than patched, so print-designed brochures do not keep their exact design.

### Can you keep the exact design of a print brochure while making it accessible?

Not with this pipeline yet. Keeping the exact original design would mean tagging the original file in a PDF editor, and that is listed as not solved.

### Why rebuild the PDF instead of patching the tags on the original file?

Rebuilding from the extracted structure produces a clean tagged file with headings, lists, table headers, alt text, language and title set correctly. It is done with Typst, and the trade-off is that complex print layouts are simplified.

### How do you handle fee tables and budget tables drawn with lines?

The table is detected from its ruled lines and header cells and rebuilt as a real table with column headers, so a screen reader announces the header as the user moves between cells.

### Do you fix reading order in two-column newsletters and schedules?

Yes. Two-column documents are tagged so a screen reader finishes the left column before the right one and skips the repeated page header.

### Why is a title like Microsoft Word - document.docx a problem in a PDF?

A screen reader announces the document title when the file opens, so a leftover Word file name tells the user nothing. Remediation sets a real, descriptive title.

### Why does a PDF need a language setting for screen readers?

The language tells the screen reader which voice and pronunciation to use. Without it, a Spanish notice may be read with English pronunciation; in the demo the language was detected for 20 of 20 files.

### Can a screen reader read an untagged PDF at all?

It can often read the raw text, but without headings, lists, table headers or a reliable order. An image-only scan has no text, so there is nothing to read until OCR is done.

### What is the Matterhorn Protocol and how is it used here?

The Matterhorn Protocol is a published list of failure conditions for checking PDF/UA. The quick in-house diagnosis is based on it and explains each problem in plain language before the official veraPDF check.

### Does an accessibility overlay on our county website fix the PDFs it links to?

No. An overlay script acts on the web page and does not add tags, reading order, language or alt text inside a PDF file; the file itself has to be remediated.

### Is Section 508 the same thing as ADA Title II for PDF accessibility?

No. Section 508 applies to federal agencies, while ADA Title II covers state and local governments. Both point to WCAG-based criteria; this is general information, not legal advice.

### Do you sign off that our PDFs comply with ADA or Section 508?

No. You get remediated files, a before and after report and the screen-reader test, but legal compliance stays with the prime contractor and the end client. This is not legal advice.

### How is the manual NVDA screen reader test done?

A person uses NVDA on Windows 11 with Adobe Acrobat Reader and checks 10 steps: title, headings, reading order, language, lists, tables, images, form fields and scans read as text.

### How many documents per batch get the screen reader test?

The protocol asks for at least one document of each type (text, table, images, form, scan, two columns) in each language of the batch.

### Has the screen reader pass been done on the demo files?

Not yet. The manual NVDA pass is listed as pending in the repo; the demo results come from veraPDF and the in-house diagnosis.

### Why turn PDF forms into HTML web forms?

A PDF form is hard to fill with assistive technology. The HTML version gives every field a label, a proper type and autocomplete, which screen reader and keyboard users handle much better.

### Do the demo web forms send my data anywhere?

No. The demo forms send nothing: the button does not submit and the page blocks form submission. Do not enter real personal information anyway.

### Can the remediated PDF forms still be printed and filled by hand?

Yes. The accessible PDF shows each field as a labeled box for printing, and the fillable online version is the HTML form.

### How do I get the free 3-document sample?

Send 3 PDFs by email to jeremy@jeiperdservices.com, or book a 15-minute call from the page. The sample is free.

### Why does the batch price range from US$300 to US$900?

Tables, forms and scans take more work than plain text, so a batch of 20 short documents lands higher in the range the more of them it has.

### How are documents longer than 3 pages priced?

Longer files are quoted per page instead of inside the 20-document batch price.

### When is payment due for a remediation batch?

The subcontract template sets payment on delivery, at the per-page or per-package rate written in the work order.

### How long does a batch take to deliver?

Deadlines are set in each work order rather than as a fixed turnaround. Ask when you send the batch so the date goes in writing.

### Will you contact our end client, the city or county, directly?

No. The work is white-label, and the subcontractor does not contact the end client unless the prime contractor asks.

### Will you use our clients' documents as portfolio samples?

No. Client documents are used only for the job, never published or used as samples, never shared, and deleted 30 days after delivery or earlier on request.

### What if our PDFs contain residents' personal data?

Documents with personal data are flagged and handled with minimum access, under the NDA in the subcontract template.

### Do you remediate PDFs in Spanish as well as English?

Yes. The demo has ten documents in English and ten in Spanish, and OCR, language detection and alt text work in both.

### Which types of municipal documents does the demo cover?

Meeting minutes, public notices, letters to residents, a park brochure, permit and ADA grievance forms, a budget summary, a fee schedule, a pickup calendar and a voter guide, in English and Spanish.

### What were the most common defects in the demo PDFs?

No tags, no language, Microsoft Word titles, fonts not embedded, no headings and no PDF/UA claim; some also had images without alt text, tables without headers, unnamed form fields or image-only scans.

### Were real government documents used in this demo?

No. The 20 PDFs and Ozama County (demo) are invented and generated in the repo, and no real government's files were used.

### Who reviewed the documents in the demo?

In the demo, Claude did the review on Jeremy's instruction, looking at each page image, and each document's log says so. With clients, a person reviews and approves every document.

### How much of the structure does the machine recover before human review?

About 89% of headings, list items, table cells and fields in the demo, with the text documents at 100%. The scans had merged paragraphs, which the review brought to 100%.

### How long does the machine processing take per page?

In the demo, machine time was 10.1 seconds per page. Human review time comes on top of that.

### Can I download the before and after PDFs from the demo?

Yes. The table on the page links the before and after file for each of the 20 documents, plus the web form versions of the four forms.

### Is the remediation code open source?

Yes. The code is on GitHub under the MIT license, and the Atkinson Hyperlegible and Fraunces fonts are under the SIL Open Font License.

### Where are you based and what time zone do you work in?

Jeremy López works from the Dominican Republic, in UTC-4. Contact is by email at jeremy@jeiperdservices.com or WhatsApp.
