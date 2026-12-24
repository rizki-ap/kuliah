const pptxgen = require("pptxgenjs");
const sharp = require("sharp");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const fa = require("react-icons/fa");
const path = require("path");
const SKILL = process.argv[2];
module.exports = function (O) {
const { applyTheme } = require(path.join(SKILL, "scripts/apply_theme.js"));

const THEME = {
  name: "Semikonduktor", headFontFace: "Cambria", bodyFontFace: "Calibri",
  colors: { dk1: "1B2A41", lt1: "FFFFFF", dk2: "324A5F", lt2: "EEF3F9",
    accent1: "1F6FB2", accent2: "D9480F", accent3: "F2C230", accent4: "3BB273",
    accent5: "C97B2A", accent6: "6B7B8C", hlink: "1F6FB2", folHlink: "6B7B8C" },
};
const HEX = THEME.colors;
const IMG = "img/";

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
pres.author = "Rizki Ardianto Priramadhi & M. Ramdhani";
pres.title = O.title;
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const C = pres.SchemeColor;
const W = 13.333, Hh = 7.5;
const FOOT = `Elektronika (ABK2FAB3) · Minggu ${O.week} · ${O.short}`;

pres.defineSlideMaster({
  title: "TITLE", background: { color: HEX.dk1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.7, y: 2.0, w: 6.6, h: 1.8, fontSize: 44, bold: true, color: C.background1, valign: "bottom", align: "left", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.7, y: 4.0, w: 6.6, h: 2.0, fontSize: 18, color: "CADCFC", valign: "top", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "SECTION", background: { color: HEX.dk2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.6, w: 8.0, h: 1.2, fontSize: 40, bold: true, color: C.background1, align: "left", valign: "bottom", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 3.9, w: 8.0, h: 1.4, fontSize: 18, color: "CADCFC", valign: "top", margin: 0 }, text: "" } },
  ],
  slideNumber: { x: 12.3, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: "CADCFC" },
});
pres.defineSlideMaster({
  title: "CONTENT", background: { color: HEX.lt1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.3, w: 12.1, h: 0.8, fontSize: 30, bold: true, color: C.text1, valign: "middle", margin: 0 }, text: "" } },
    { text: { text: FOOT, options: { x: 0.6, y: 7.0, w: 9, h: 0.3, fontSize: 10, color: HEX.accent6, margin: 0 } } },
  ],
  slideNumber: { x: 12.3, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: HEX.accent6 },
});

// ---------- helpers ----------
const sizes = {};
async function loadSizes(files) { for (const f of files) { const m = await sharp(IMG + f).metadata(); sizes[f] = [m.width, m.height]; } }
function img(slide, f, x, y, w, h, name) {
  const [iw, ih] = sizes[f]; const r = Math.min(w / iw, h / ih); const ww = iw * r, hh = ih * r;
  slide.addImage({ path: IMG + f, x: x + (w - ww) / 2, y: y + (h - hh) / 2, w: ww, h: hh, objectName: name || f, altText: name || f });
}
// rich text: **bold** segments, inside them ^{...} superscript and _{...} subscript
function subsup(str, base, runs) {
  const re = /(\^\{[^}]*\}|_\{[^}]*\})/g; let last = 0, m;
  while ((m = re.exec(str))) {
    if (m.index > last) runs.push({ text: str.slice(last, m.index), options: { ...base } });
    const t = m[0];
    runs.push({ text: t.slice(2, -1), options: { ...base, [t[0] === "^" ? "superscript" : "subscript"]: true } });
    last = m.index + t.length;
  }
  if (last < str.length) runs.push({ text: str.slice(last), options: { ...base } });
}
function rich(str, base = {}) {
  str = str.replace(/(\d) (?=(?:[kMmµpn]?(?:Ω|V|A|W|F|Hz|S)|mV|eV|nm)(?![A-Za-z]))/g, "$1\u00a0").replace(/ (?=[✓✗])/g, "\u00a0");
  const runs = []; const parts = str.split(/(\*\*[^*]+\*\*)/g);
  for (const p of parts) {
    if (!p) continue;
    if (p.startsWith("**")) subsup(p.slice(2, -2), { ...base, bold: true }, runs); else subsup(p, base, runs);
  }
  return runs;
}
function bullets(slide, items, x, y, w, h, opt = {}) {
  const runs = [];
  items.forEach((it, i) => {
    const r = rich(it, { fontSize: opt.fontSize || 17, color: C.text1 });
    r[0].options = { ...r[0].options, bullet: opt.numbered ? { type: "number" } : true, paraSpaceAfter: opt.space || 8 };
    r[r.length - 1].options = { ...r[r.length - 1].options, breakLine: i < items.length - 1 };
    runs.push(...r);
  });
  slide.addText(runs, { x, y, w, h, valign: "top", margin: 0.05, isTextBox: true, objectName: opt.name || "bullets" });
}
function para(slide, str, x, y, w, h, o = {}) {
  slide.addText(rich(str, { fontSize: o.fontSize || 17, color: o.color || C.text1, bold: o.bold, italic: o.italic }),
    { x, y, w, h, valign: o.valign || "top", align: o.align || "left", margin: o.margin ?? 0.05, isTextBox: true, objectName: o.name || "text" });
}
function card(slide, x, y, w, h, title, body, o = {}) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: o.fill || C.background2 }, line: { color: o.fill || C.background2 }, rectRadius: 0.08, objectName: (o.name || "card") + " bg" });
  if (title) slide.addText(rich(title, { fontSize: o.tsize || 17, bold: true, color: o.tcolor || C.accent1 }), { x: x + 0.2, y: y + 0.12, w: w - 0.4, h: 0.45, margin: 0, isTextBox: true, objectName: (o.name || "card") + " title" });
  if (body) {
    const lines = Array.isArray(body) ? body : [body];
    const runs = [];
    lines.forEach((l, i) => { const r = rich(l, { fontSize: o.bsize || 15, color: C.text1, paraSpaceAfter: 6 }); r[r.length - 1].options.breakLine = i < lines.length - 1; runs.push(...r); });
    slide.addText(runs, { x: x + 0.2, y: y + (title ? 0.6 : 0.15), w: w - 0.4, h: h - (title ? 0.7 : 0.3), valign: title ? "top" : "middle", margin: 0, isTextBox: true, objectName: (o.name || "card") + " body" });
  }
}
async function icon(Comp, color, file) {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + color, size: 256 }));
  await sharp(Buffer.from(svg)).png().toFile(IMG + file); return file;
}
function iconCircle(slide, f, x, y, d, fill) {
  slide.addShape(pres.shapes.OVAL, { x, y, w: d, h: d, fill: { color: fill }, line: { color: fill }, objectName: "icon circle" });
  slide.addImage({ path: IMG + f, x: x + d * 0.22, y: y + d * 0.22, w: d * 0.56, h: d * 0.56, objectName: "icon " + f, altText: f });
}
function content(title, sec) { const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: sec }); s.addText(title, { placeholder: "title" }); return s; }
function section(title, body, sec) {
  pres.addSection({ title: sec });
  const s = pres.addSlide({ masterName: "SECTION", sectionTitle: sec });
  s.addText(title, { placeholder: "title" }); if (body) s.addText(body, { placeholder: "body" }); return s;
}


function tfix(t) { return t.replace(/([A-Za-z])_([A-Za-z0-9]+)/g, "$1_{$2}"); }
function tbl(slide, rows, x, y, w, colW, o = {}) {
  const head = rows[0].map(t => ({ text: rich(tfix(t), { bold: true, color: "FFFFFF" }), options: { fill: { color: HEX.dk2 } } }));
  const body = rows.slice(1).map((r, i) => r.map(t => {
    const hl = o.hl && o.hl.includes(i);
    return { text: rich(tfix(t), hl ? { bold: true } : {}), options: hl ? { fill: { color: HEX.lt2 } } : {} };
  }));
  slide.addTable([head, ...body], { x, y, w, colW, fontSize: o.fontSize || 14, rowH: o.rowH || 0.38, color: HEX.dk1, valign: "middle",
    border: { type: "solid", pt: 0.75, color: "C9D6E3" }, objectName: o.name || "tabel" });
}
function code(slide, text, x, y, w, h, name, fs) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: "1B2A41" }, line: { color: "1B2A41" }, rectRadius: 0.06, objectName: (name || "kode") + " bg" });
  slide.addText(text, { x: x + 0.2, y: y + 0.12, w: w - 0.4, h: h - 0.24, fontFace: "Courier New", fontSize: fs || 13, color: "E8EEF5", valign: "top", margin: 0, isTextBox: true, objectName: name || "kode" });
}
function box(slide, x, y, w, h, text, fill, name, fs) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, fill: { color: fill }, line: { color: fill }, rectRadius: 0.08, objectName: name + " kotak" });
  slide.addText(rich(text, { fontSize: fs || 15, color: C.background1 }), { x, y, w, h, align: "center", valign: "middle", margin: 0.08, isTextBox: true, objectName: name });
}
function arrowLine(slide, x, y, w, h, color, name) {
  slide.addShape(pres.shapes.LINE, { x, y, w, h, line: { color: color || HEX.dk2, width: 2.25, endArrowType: "triangle" }, objectName: name || "panah" });
}


function row(slide, ic, x, y, w, title, body, col, o = {}) {  // icon + judul + isi
  iconCircle(slide, ic, x, y, o.d || 0.8, col);
  if (title) para(slide, "**" + title + "**", x + (o.d || 0.8) + 0.2, y - 0.05, w - 1.0, 0.42, { fontSize: o.tsize || 17 });
  para(slide, body, x + (o.d || 0.8) + 0.2, title ? y + 0.36 : y, w - 1.0, title ? (o.h || 0.9) : (o.h || 0.8), { fontSize: o.bsize || 15, color: C.text1, valign: title ? "top" : "middle" });
}
async function start(iconMap, titleText, imgAlt) {
  const fs = require("fs"); const icons = {};
  for (const [n, Comp] of Object.entries(iconMap)) icons[n] = await icon(Comp, "FFFFFF", `ic_${n}.png`);
  await loadSizes(fs.readdirSync("img").filter(f => /\.(png|jpg)$/.test(f) && !f.startsWith("ic_")));
  pres.addSection({ title: "Pembuka" });
  const s = pres.addSlide({ masterName: "TITLE", sectionTitle: "Pembuka" });
  s.addText(titleText, { placeholder: "title" });
  s.addText([{ text: `Elektronika (ABK2FAB3) · Minggu ${O.week}`, options: { breakLine: true } },
    { text: "Rizki Ardianto Priramadhi & M. Ramdhani", options: { breakLine: true } },
    { text: "Prodi S1 Teknik Elektro, Telkom University" }], { placeholder: "body" });
  s.addImage({ path: IMG + "f_title.png", x: 7.9, y: 0, w: 5.433, h: 7.5, objectName: "gambar judul", altText: imgAlt });
  return [icons, s];
}
function goals(icons, sub, items) {
  const s = content("Tujuan minggu ini", "Pembuka");
  para(s, sub, 0.6, 1.2, 12.1, 0.8, { fontSize: 16, italic: true, color: C.text2 });
  items.forEach(([k, t], i) => { const y = 2.2 + i * 1.15; iconCircle(s, icons[k], 0.8, y, 0.85, i % 2 ? HEX.accent2 : HEX.accent1); para(s, t, 1.95, y, 10.7, 0.85, { fontSize: 18, valign: "middle" }); });
  return s;
}
async function finish(file) { await pres.writeFile({ fileName: file }); await applyTheme(file, THEME); console.log("ok", file); }
return { pres, C, HEX, fa, img, rich, bullets, para, card, iconCircle, content, section, tbl, code, box, arrowLine, row, start, goals, finish };
};
