"use strict";
const $ = (s, el = document) => el.querySelector(s);
const TYPES = { header: "Encabezado de página", h1: "Título (H1)", h2: "Subtítulo (H2)", p: "Párrafo", list: "Lista", table: "Tabla", figure: "Imagen", field: "Campo de formulario" };
const HALL = {
  sin_etiquetas: "Sin etiquetas", sin_idioma: "Sin idioma", titulo: "Título del documento", escaneado: "Escaneado (sin texto)",
  imagen_sin_alt: "Imágenes sin texto alternativo", campo_sin_nombre: "Campos sin nombre accesible", tabla_sin_encabezados: "Tabla sin encabezados",
  fuentes_no_incrustadas: "Fuentes no incrustadas", sin_titulos: "Sin títulos navegables", no_pdfua: "No declara PDF/UA",
};
let state = [];

function h(tag, attrs = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (k === "text") e.textContent = v; else if (k.startsWith("on")) e.addEventListener(k.slice(2), v); else if (v !== null && v !== undefined) e.setAttribute(k, v);
  }
  for (const k of kids) if (k) e.append(k);
  return e;
}

function summary() {
  const ok = state.filter((d) => d.aprobado).length;
  $("#estado").textContent = `${ok} de ${state.length} documentos aprobados`;
}

function editor(b, idx, slug) {
  const row = h("div", { class: "bloque" });
  const sel = h("select", { "aria-label": `Tipo del bloque ${idx + 1}` });
  for (const [k, v] of Object.entries(TYPES)) {
    if ((b.t === "figure") !== (k === "figure")) continue; // una imagen sigue siendo imagen
    const o = h("option", { value: k, text: v }); if (k === b.t) o.selected = true; sel.append(o);
  }
  const box = h("div");
  const paint = () => {
    box.textContent = "";
    const t = sel.value;
    if (t === "figure") {
      box.className = "fig";
      box.append(h("img", { src: `/img/${slug}/${b.src}`, alt: "" }));
      const ta = h("textarea", { class: "v-alt", "aria-label": `Texto alternativo de la imagen ${idx + 1}`, rows: 3 }); ta.value = b.alt || "";
      const cnt = h("p", { class: "hint" }); const upd = () => (cnt.textContent = `${ta.value.length} caracteres · propuesto por IA, revísalo`); ta.addEventListener("input", upd); upd();
      box.append(ta, cnt);
    } else if (t === "list") {
      const ta = h("textarea", { class: "v-items", "aria-label": `Elementos de la lista ${idx + 1}, uno por línea`, rows: Math.max(2, (b.items || []).length) });
      ta.value = (b.items || (b.text ? [b.text] : [])).join("\n"); box.append(ta, h("p", { class: "hint", text: "Un elemento por línea." }));
    } else if (t === "table") {
      const cap = h("input", { class: "v-cap", "aria-label": `Leyenda de la tabla ${idx + 1}`, placeholder: "Leyenda (opcional)" }); cap.value = b.caption || "";
      const ta = h("textarea", { class: "v-tab", "aria-label": `Celdas de la tabla ${idx + 1}`, rows: 1 + (b.rows || []).length });
      ta.value = [b.header || [], ...(b.rows || [])].map((r) => r.join(" | ")).join("\n");
      box.append(cap, ta, h("p", { class: "hint", text: "Primera línea = encabezados. Celdas separadas por “ | ”." }));
    } else if (t === "field") {
      const lab = h("input", { class: "v-label", "aria-label": `Etiqueta del campo ${idx + 1}` }); lab.value = b.label || b.text || "";
      const k = h("select", { class: "v-kind", "aria-label": `Tipo de campo ${idx + 1}` });
      for (const [v, txt] of [["text", "Texto"], ["check", "Casilla"]]) { const o = h("option", { value: v, text: txt }); if ((b.kind || "text") === v) o.selected = true; k.append(o); }
      box.append(lab, k);
    } else {
      const ta = h("textarea", { class: "v-text", "aria-label": `Texto del bloque ${idx + 1} (${TYPES[t]})`, rows: Math.min(8, Math.ceil(((b.text || "").length || 40) / 90)) });
      ta.value = b.text || (b.items || []).join(" ") || b.label || ""; box.append(ta);
      if (b.ocr_conf != null) box.append(h("p", { class: "conf", text: `Texto de OCR · confianza ${Math.round(b.ocr_conf * 100)} %: compáralo con la imagen` }));
      box.append(h("p", { class: "hint", text: "Déjalo vacío para eliminar el bloque." }));
    }
  };
  sel.addEventListener("change", paint);
  paint();
  row.append(sel, box);
  row.read = () => {
    const t = sel.value;
    if (t === "figure") return { t, src: b.src, alt: $(".v-alt", box).value };
    if (t === "list") return { t, items: $(".v-items", box).value.split("\n") };
    if (t === "table") {
      const lines = $(".v-tab", box).value.split("\n").filter((x) => x.trim()).map((x) => x.split("|").map((c) => c.trim()));
      return { t, caption: $(".v-cap", box).value, header: lines[0] || [], rows: lines.slice(1) };
    }
    if (t === "field") return { t, label: $(".v-label", box).value, kind: $(".v-kind", box).value };
    return { t, text: $(".v-text", box).value, ocr_conf: b.ocr_conf ?? null };
  };
  return row;
}

async function post(slug, body) {
  const r = await fetch(`/api/doc/${slug}`, { method: "POST", headers: { "Content-Type": "application/json", "X-Revision": "1" }, body: JSON.stringify(body) });
  const j = await r.json(); if (!r.ok) throw new Error(j.error || r.status); return j;
}

function card(d) {
  const det = h("details", { class: "doc" + (d.aprobado ? " ok" : ""), id: `doc-${d.slug}` });
  const sello = h("span", { class: "sello", text: d.aprobado ? "Aprobado" : "Pendiente" });
  det.append(h("summary", {}, h("span", { text: d.titulo }), h("span", { class: "tag", text: d.archivo }), h("span", { class: "tag", text: d.origen === "ocr" ? "escaneado · OCR" : "texto" }), h("span", { class: "tag", text: d.idioma.toUpperCase() }), sello));
  const body = h("div", { class: "cuerpo" });
  const orig = h("div", { class: "orig" }, h("p", { class: "hint", text: "Página original (antes)" }));
  for (let p = 1; p <= d.paginas; p++) orig.append(h("img", { src: `/img/${d.slug}/pagina-${p}.png`, alt: `Página ${p} del PDF original`, loading: "lazy" }));
  const ul = h("ul", { class: "hall" }); d.hallazgos.forEach((x) => ul.append(h("li", { text: HALL[x] || x })));
  orig.append(h("p", { class: "hint", text: "Hallazgos del diagnóstico:" }), ul);
  const ed = h("div");
  const lang = h("select", { "aria-label": "Idioma del documento" });
  for (const [v, t] of [["es", "Español"], ["en", "Inglés"]]) { const o = h("option", { value: v, text: `Idioma: ${t}` }); if (d.idioma === v) o.selected = true; lang.append(o); }
  ed.append(lang);
  const rows = d.bloques.map((b, i) => editor(b, i, d.slug)); rows.forEach((r) => ed.append(r));
  const err = h("p", { class: "err", role: "alert" });
  const bit = h("details", { class: "bit" }, h("summary", { text: "Bitácora" }));
  const paintLog = () => { bit.querySelectorAll("li").forEach((x) => x.remove()); const u = h("ul"); (d.log || []).forEach((e) => u.append(h("li", { text: `${e.at} · ${e.by} · ${[e.bloques_cambiados ? `${e.bloques_cambiados} bloque(s) cambiados` : "", e.aprobacion_anulada ? "aprobación anulada" : "", "aprobado" in e ? (e.aprobado ? "aprobado" : "desaprobado") : "", e.idioma ? `idioma ${e.idioma}` : ""].filter(Boolean).join("; ")}` }))); bit.append(u); };
  paintLog();
  const save = async (approve) => {
    err.textContent = "";
    try {
      let j = await post(d.slug, { bloques: rows.map((r) => r.read()), idioma: lang.value });
      if (approve !== undefined) j = await post(d.slug, { aprobado: approve });
      Object.assign(d, j); det.classList.toggle("ok", d.aprobado); sello.textContent = d.aprobado ? "Aprobado" : "Pendiente";
      $(".aprobar", det).textContent = d.aprobado ? "Quitar aprobación" : "Aprobar documento"; paintLog(); summary();
    } catch (e) { err.textContent = e.message; }
  };
  const acc = h("div", { class: "acc" },
    h("button", { type: "button", text: "Guardar cambios", onclick: () => save() }),
    h("button", { type: "button", class: "aprobar", text: d.aprobado ? "Quitar aprobación" : "Aprobar documento", onclick: () => save(!d.aprobado) }));
  ed.append(acc, err, bit);
  body.append(orig, ed);
  det.append(body);
  return det;
}

async function load() {
  const j = await (await fetch("/api/docs")).json();
  state = j.docs; summary();
  const box = $("#docs"); box.textContent = "";
  state.forEach((d) => box.append(card(d)));
}
$("#solo-pend").addEventListener("change", (e) => document.querySelectorAll("details.doc").forEach((x) => (x.hidden = e.target.checked && x.classList.contains("ok"))));
load();
