# Khordegir Studio — brief for new templates (send back code)

Khordegir Studio renders 1920×1080 30 fps slide clips: an HTML stage + GSAP timelines that are SEEKED frame by frame by Playwright (never played by the clock), then ffmpeg. Each template is a drop-in folder `templates/<name>/` with `schema.json` + `template.js` (+ optional `template.css`). It must work for BOTH Persian RTL themes (khordegir-dark) and English LTR themes (english-convey, new). The host's camera sits bottom-left in layout "SCAM": box [24,740,584,1055] must stay EMPTY; use `A.area.left` (650 in SCAM) for anything that reaches the lower part of the screen, and `A.area.camTop` for content left of x=650.

## Hard rules (motion grammar)
- Entrances only: text, cards, bars, lines tween IN once (≤ ~1.2 s; counters 1.15 s) and then NEVER move again. Only images inside frames and background layers keep moving (handled by the engine).
- All tweens go on `Stage.tl` (entrances) at explicit times from `A.at(role, i)`; never use `gsap.to` on the global timeline, never setTimeout/requestAnimationFrame, never CSS animations/transitions (frames are seeked).
- Use `immediateRender: true` on `.from()`/`.fromTo()` so frame 0 is correct.
- Text must never overflow or be cut: wrap in a box and call `A.fit(box, 0.5)`; keep text inside 1920×1080 with margins (A.area).
- Colours only through theme roles: `A.color("accent"|"danger"|"good"|"muted"|"text"|"info")`, CSS vars `var(--c-accent)` etc. accent = key/positive, danger = negative only.
- Direction-agnostic: use `A.start` / `A.end` (CSS side names where reading starts/ends), `A.originStart` (transform-origin to grow from reading start), `A.sign` (×x-offset: +1 RTL / −1 LTR), `A.mx(x,w)` (mirror an RTL-designed x for LTR), `A.ltr` (bool), `textAlign: "start"`, flex `flex-start` (follows direction automatically). Never hard-code "right" as the start side.
- Digits/format: always use `A.count(el,{to,from,prefix,suffix,decimals,at,dur})` for counting numbers and `Stage.fmt(v, dec)` for static numbers (theme decides Persian vs latin digits).
- Markup inside any text field: `*accent*  ~danger~  _muted_  ==highlight==  __underline__`, `\n` = line break (handled by `A.text`).

## Build API `A` (given to build(s, A))
- geometry: `A.W, A.H, A.L` (theme layout: margin 80, top 64, bottom 64, radius, cam, scamLeft), `A.scam` (bool), `A.area {x,y,w,h,left,right,bottom,camTop}`.
- DOM: `A.el(tag, cls, parent, style)` (numbers → px), `A.box(parent,x,y,w,h,cls)` (absolute), `A.text(parent, str, role, cls, style)` roles/classes `t-number t-hero t-h1 t-body t-quote t-eyebrow t-caption t-value t-label t-axis`; `A.fit(box, minScale)`.
- motion: `A.enter(el, role, i, extra, over)` roles eyebrow|title|body|card|bubble|badge|image|note|number (theme timings + seeded variant); `over` may set {x,y,scale,at,dur,ease}; `A.at(role,i,extra)` → time; `A.count(el, {...})` count-up; `A.image(parent, src, x,y,w,h,{motion,fit,border,dim,radius})`; `A.draw(svgPathEl, at, dur)` stroke draw-in; `A.pop(el, at, i)`; `A.svg(parent,x,y,w,h,viewBox)`, `A.svgEl(svg, tag, attrs)`; `Stage.ease("power4"|"power3"|"back"|"expo")`.
- helpers: `Stage.T.header(A, s, {titleRole})` → {el,bottom} (eyebrow/title/subtitle block at top), `Stage.T.list(v)` (string lines → array), `Stage.T.data(v)` ([{label,value}]), `Stage.T.pairs(v)`, `Stage.T.tone(t)`.
- Stage-level extras the engine adds for every slide: `source` (credit bottom), `note`, `background`, `duration`, `layout` ("SLIDE" full width | "SCAM" camera box).
- CSS classes available: `.abs .col .card .card.acc-b .card.dng-b .badge.acc .badge.dng .rule .hl .ul .acc .dng .mut`. Theme var names: --c-bg --c-bg2 --c-text --c-body --c-muted --c-accent --c-danger --c-dangerText --c-good --c-card --c-cardBorder --c-grid --c-axis --radius.

## schema.json contract
{ "name": "snake_case", "label": "short English label", "label_fa": "Persian label", "description": "...", "category": "text|number|compare|data|people|structure|transition", "order": 100, "version": 1, "aliases": ["kebab-case", ...],
  "fields": [ {"key":"title","label":"Title","type":"text|textarea|number|select|image|list|table","required":true, "options":[["value","Label"]], "default": ...} ],
  "example": { ...English example values..., "layout":"SCAM" },
  "example_fa": { ...Persian example values..., "layout":"SCAM" } }

## Existing templates (don't duplicate): title_card, big_number, image_text, bar_chart, bullet_list, line_chart, compare, counter_grid, quote, section_break, image_full, three_cards, chat, timeline, chart, layers, cam.

## Example 1 — bullet_list/template.js
```js
Stage.template({
  name: "bullet_list",   // label, fields, example: see schema.json
  build(s, A) {
    const h = Stage.T.header(A, s, { titleRole: "h1" });
    const items = Stage.T.list(s.items);
    const cols = +(s.columns || 1), numbered = String(s.numbered) !== "false";
    const left = A.area.left, right = A.area.x;
    const top = h.bottom + 36, bottom = A.scam ? 110 : 100;
    const grid = A.el("div", "abs", A.root, { left, right, top, bottom, display: "grid", gap: "22px",
      gridTemplateColumns: `repeat(${cols}, 1fr)`, alignContent: "center" });
    items.forEach((it, i) => {
      const o = typeof it === "string" ? { text: it } : it;
      const tone = Stage.T.tone(o.tone);
      const card = A.el("div", "card" + (tone === "danger" ? " dng-b" : tone === "accent" ? " acc-b" : ""), grid,
        { position: "relative", display: "flex", alignItems: "center", gap: "26px", padding: cols > 1 ? "30px 34px" : "24px 34px", minHeight: cols > 1 ? "190px" : "auto" });
      if (numbered) A.text(card, String(o.n || i + 1), "value", "", { color: A.color(tone || "accent"), fontSize: "60px", minWidth: "56px", textAlign: "center" });
      const tc = A.el("div", "", card, { display: "flex", flexDirection: "column", gap: "4px" });
      if (o.kicker) A.text(tc, o.kicker, "eyebrow", "", { fontSize: "26px", color: A.color(tone || "accent") });
      A.text(tc, o.text, cols > 1 ? "h1" : "h1", "", { fontSize: (cols > 1 ? 44 : 46) + "px" });
      A.enter(card, "card", i);
    });
    A.fit(grid, 0.5);
  }
});
```
## Example 2 — big_number/template.js
```js
Stage.template({
  name: "big_number",   // label, fields, example: see schema.json
  build(s, A) {
    const L = A.L, hasImg = !!s.image;
    let colBox;
    if (hasImg) {
      if (A.scam) { A.image(A.root, s.image, 1300, 110, 540, 820, { motion: s.motion }); colBox = { left: A.area.left, right: A.W - 1300 + 60 }; }
      else { A.image(A.root, s.image, L.margin, 110, 760, 860, { motion: s.motion }); colBox = { left: L.margin + 760 + 80, right: L.margin }; }
    } else colBox = { left: A.area.left, right: L.margin };
    const centered = !hasImg;
    const col = A.el("div", "col", A.root, { left: colBox.left, right: colBox.right, top: A.area.y, bottom: A.scam ? 120 : 110,
      alignItems: centered ? "center" : "flex-start", textAlign: centered ? "center" : "start", gap: "6px" });
    if (s.eyebrow) A.enter(A.text(col, s.eyebrow, "eyebrow"), "eyebrow");
    const n = A.el("div", "t-number", col, { color: A.color(s.color || "accent"), fontSize: (s.size || (hasImg ? 190 : 230)) + "px" });
    A.count(n, { to: s.number, from: s.from, prefix: s.prefix, suffix: s.suffix, decimals: s.decimals });
    if (s.caption) A.enter(A.text(col, s.caption, "h1", "", { maxWidth: "1100px" }), "title", 0, 0.25);
    if (s.detail) A.enter(A.text(col, s.detail, "body", "", { color: A.th.colors.muted, maxWidth: "1000px" }), "body", 1, 0.25);
    A.fit(col, 0.55);
  }
});
```
## Example 2 — big_number/schema.json
```json
{
  "name": "big_number",
  "label": "عدد بزرگ",
  "description": "یک عدد خیلی بزرگ که از صفر می‌شمارد (مثل ۸۰٪) با یک جمله زیرش؛ اختیاری با عکس کنارش.",
  "aliases": [
    "big-number",
    "counter",
    "عدد"
  ],
  "category": "عدد",
  "fields": [
    {
      "key": "number",
      "label": "عدد",
      "type": "text",
      "required": true
    },
    {
      "key": "prefix",
      "label": "قبل از عدد (مثل + یا حدود)",
      "type": "text"
    },
    {
      "key": "suffix",
      "label": "بعد از عدد (مثل ٪ یا نفر)",
      "type": "text"
    },
    {
      "key": "from",
      "label": "شروع شمارش از",
      "type": "number",
      "default": 0
    },
    {
      "key": "color",
      "label": "رنگ عدد",
      "type": "select",
      "options": [
        [
          "accent",
          "زرد (مثبت/کلیدی)"
        ],
        [
          "danger",
          "قرمز (بد)"
        ],
        [
          "text",
          "سفید"
        ]
      ],
      "default": "accent"
    },
    {
      "key": "eyebrow",
      "label": "تیتر کوچک بالای عدد",
      "type": "text"
    },
    {
      "key": "caption",
      "label": "جمله‌ی زیر عدد",
      "type": "textarea"
    },
    {
      "key": "detail",
      "label": "توضیح کوچک",
      "type": "text"
    },
    {
      "key": "image",
      "label": "عکس کنار (اختیاری)",
      "type": "image"
    },
    {
      "key": "motion",
      "label": "حرکت عکس",
      "type": "select",
      "options": [
        [
          "breathe",
          "نفس‌کشیدن"
        ],
        [
          "zoom-out",
          "زوم به بیرون"
        ],
        [
          "pan-left",
          "حرکت به چپ"
        ],
        [
          "pan-right",
          "حرکت به راست"
        ],
        [
          "none",
          "ثابت"
        ]
      ],
      "default": "breathe"
    }
  ],
  "example": {
    "number": "80",
    "suffix": "٪",
    "color": "danger",
    "caption": "شرکت‌هایی که باج دادند، دوباره هدف حمله قرار گرفتند",
    "detail": "نظرسنجی از نزدیک به ۱٬۵۰۰ مدیر امنیت",
    "source": "Cybereason, 2022",
    "layout": "SCAM"
  },
  "order": 10,
  "version": 1
}```
## template-lib.js (helpers)
```js
/* Shared helpers for templates (loaded first). */
(function () {
  const S = window.Stage;
  S.T = {
    /* eyebrow + title + subtitle block anchored top-right. returns {el, bottom} */
    header(A, s, o = {}) {
      if (!s.title && !s.eyebrow && !s.kicker && !s.subtitle) return { bottom: A.area.y };
      const left = o.left ?? A.area.x, right = A.area.x;
      const h = A.el("div", "col", A.root, { right, left: left, top: A.area.y, gap: "8px", justifyContent: "flex-start", height: o.maxH || 260 });
      const ey = s.eyebrow || s.kicker;
      if (ey) A.enter(A.text(h, ey, "eyebrow"), "eyebrow");
      if (s.title) A.enter(A.text(h, s.title, o.titleRole || "h1"), "title");
      if (s.subtitle) A.enter(A.text(h, s.subtitle, "body", "", { color: S.theme.colors.muted }), "body");
      A.fit(h, 0.6);
      h.style.height = "auto";
      return { el: h, bottom: A.area.y + h.offsetHeight };
    },
    /* parse table-ish data: [{label,value}] | {label:value} | "a: 1, b: 2" */
    data(d) {
      if (!d) return [];
      if (typeof d === "string") return d.split(/[,،\n]/).map((x) => x.trim()).filter(Boolean).map((x) => {
        const m = x.match(/^(.*?)[\s:]+([-+]?[\d۰-۹.,٫٬]+)\s*$/); return m ? { label: m[1].trim(), value: m[2] } : { label: x, value: 0 };
      });
      if (!Array.isArray(d)) return Object.entries(d).map(([label, value]) => ({ label, value }));
      return d;
    },
    list(v) { if (!v) return []; if (typeof v === "string") return v.split("\n").map((x) => x.trim()).filter(Boolean); return v; },
    tone(t) { return { bad: "danger", red: "danger", danger: "danger", good: "accent", accent: "accent", yellow: "accent" }[t] || null; },
  };
})();
(function () {
  const S = window.Stage;
  /* "label=text, label=text" -> [[x,label]] */
  S.T.pairs = function (v) {
    if (!v) return [];
    if (Array.isArray(v)) return v.map((p) => Array.isArray(p) ? p : [p.x, p.label, p.color]);
    return String(v).split(/[,،\n]/).map((x) => x.trim()).filter(Boolean).map((x) => { const i = x.indexOf("="); return i < 0 ? [x, x] : [x.slice(0, i).trim(), x.slice(i + 1).trim()]; });
  };
  /* series text: "name: 1, 2, 3" per line  OR  list of {name, values|points, color, dashed} */
  S.T.series = function (v) {
    if (!v) return [];
    if (Array.isArray(v)) return v;
    const cols = ["accent", "danger", "muted", "#4FC3F7", "#81C784"];
    return String(v).split("\n").map((l) => l.trim()).filter(Boolean).map((l, i) => {
      const k = l.lastIndexOf(":"); const name = k > 0 ? l.slice(0, k).trim() : ""; const nums = (k > 0 ? l.slice(k + 1) : l).split(/[,،\s]+/).filter(Boolean);
      return { name, values: nums.map(S.toNum), color: cols[i % cols.length] };
    });
  };
  S.T.lineSpec = function (s) {
    const spec = { type: "line", series: S.T.series(s.series), suffix: s.suffix, smooth: s.smooth !== false, markers: !!s.markers, marks: s.marks, grid: s.grid };
    spec.x = Object.assign({}, s.x || {});
    if (s.x_labels) spec.x.ticks = S.T.pairs(s.x_labels).map((p) => [S.toNum(p[0]), p[1]]);
    if (s.x_title) spec.x.title = s.x_title;
    spec.y = Object.assign({}, s.y || {});
    if (s.ymax != null && s.ymax !== "") spec.y.max = S.toNum(s.ymax);
    if (s.ymin != null && s.ymin !== "") spec.y.min = S.toNum(s.ymin);
    if (s.y_labels) spec.y.ticks = S.T.pairs(s.y_labels).map((p) => [S.toNum(p[0]), p[1]]);
    if (s.suffix) spec.y.suffix = s.suffix;
    spec.vlines = Array.isArray(s.vlines) ? s.vlines : S.T.pairs(s.vlines).map((p, i) => ({ x: S.toNum(p[0]), label: p[1], color: i === 0 ? "accent" : "muted" }));
    spec.series.forEach((x) => { if (x.end_value == null) x.end_value = !!s.end_values; });
    return spec;
  };
})();
```
## The new LTR theme (english-convey.js)
```js
/* English Convey — LTR (English) theme.
   Brand: red eagle on near-black (assets/brand/logo.jpg in english-convey-playbook: bg ~#0B0B0D, red ~#ED1C24).
   dir:"ltr" switches the whole stage to left-to-right: latin digits ("1,234.5"), text starts on the left,
   "slide"/"mask" entrances come from the left. Fonts: Montserrat (headings/numbers) + Inter (body), SIL OFL 1.1.
   Colour roles: accent = brand red (key word / key number), danger = amber (warning / the "bad" side of a comparison),
   good = green, info = blue. Copy this file to make another LTR theme and add it to themes (index runs automatically). */
Stage.defineTheme({
  name: "english-convey",
  label: "English Convey — dark (LTR)",
  dir: "ltr",
  lang: "en",
  digits: "latin",
  font: {
    family: "Montserrat",
    body: "Inter",
    faces: [
      { family: "Montserrat", file: "Montserrat-400.woff2", weight: "100 500" },
      { family: "Montserrat", file: "Montserrat-600.woff2", weight: "600 700" },
      { family: "Montserrat", file: "Montserrat-800.woff2", weight: "800 850" },
      { family: "Montserrat", file: "Montserrat-900.woff2", weight: "860 1000" },
      { family: "Inter", file: "Inter-400.woff2", weight: "100 500" },
      { family: "Inter", file: "Inter-600.woff2", weight: "600 1000" }
    ]
  },
  colors: {
    bg: "#0B0E14", bg2: "#141923",
    text: "#FFFFFF", body: "#E6E9EF", muted: "#98A2B3",
    accent: "#F2333B",
    danger: "#F5A524",
    dangerText: "#FFB547", dangerBadge: "rgba(245,165,36,.16)", accentBadge: "rgba(242,51,59,.16)",
    good: "#34D399", info: "#60A5FA",
    card: "#141922", cardBorder: "#252C39", grid: "#222936", axis: "#5B6475",
    bubbleIn: "#1C2230", bubbleOut: "#3A1518", bubbleRed: "#33240E",
    glow: "#F2333B",
    series: ["#F2333B", "#FFFFFF", "#98A2B3", "#F5A524", "#60A5FA"]
  },
  type: {
    number:  { size: 190, weight: 900, lh: 1.0 },
    hero:    { size: 84,  weight: 900, lh: 1.08 },
    h1:      { size: 56,  weight: 800, lh: 1.15 },
    body:    { size: 36,  weight: 400, lh: 1.45 },
    quote:   { size: 50,  weight: 700, lh: 1.25 },
    eyebrow: { size: 26,  weight: 800, lh: 1.3 },
    caption: { size: 24,  weight: 400, lh: 1.4 },
    value:   { size: 64,  weight: 900, lh: 1.05 },
    label:   { size: 32,  weight: 700, lh: 1.25 },
    axis:    { size: 24,  weight: 400, lh: 1.2 }
  },
  ease: { power4: [0.16, 1, 0.3, 1], power3: [0.22, 1, 0.36, 1], back: "back.out(1.4)", expo: [0.19, 1, 0.22, 1] },
  motion: {
    eyebrow: { delay: 0.05, dur: 0.35, y: 12, ease: "power4" },
    title:   { delay: 0.12, dur: 0.55, y: 26, ease: "power4" },
    body:    { delay: 0.24, dur: 0.45, x: -20, stagger: 0.09, ease: "power4" },
    card:    { delay: 0.22, dur: 0.50, y: 30, scale: 0.97, stagger: 0.11, ease: "power4" },
    bubble:  { delay: 0.25, dur: 0.38, y: 14, scale: 0.9, stagger: 0.22, ease: "back" },
    badge:   { delay: 0.30, dur: 0.38, scale: 0.85, ease: "back" },
    image:   { delay: 0.05, dur: 0.60, scale: 0.985, ease: "power4" },
    number:  { delay: 0.20, dur: 1.15, scale: 0.92, ease: "power3" },
    note:    { delay: 0.60, dur: 0.45, y: 10, ease: "power4" },
    axes:    { delay: 0.00, dur: 0.30, ease: "power3" },
    bar:     { delay: 0.25, dur: 0.65, stagger: 0.08, ease: "power3" },
    line:    { delay: 0.30, dur: 1.20, stagger: 0.15, ease: "power3" },
    word:    { delay: 0.10, dur: 0.42, y: 34, stagger: 0.075, ease: "expo" }
  },
  kenburns: { period: 20, scale: 0.055, x: 14 },
  glow: { opacity: [0.05, 0.10], move: 24, period: 12, x: 0.14, y: 0.06, size: 1.25 },
  fx: {
    variants: ["rise", "slide", "mask", "blur", "scale"],
    motions: { "breathe": 3, "zoom-out": 2, "pan-left": 1, "pan-right": 1, "depth": 2 },
    grain: true, dust: "random", leak: "random", accent: "random"
  },
  clip: { fade: 0.3, hold: 2.5, min: 6 },
  layout: {
    margin: 80, top: 64, bottom: 64, radius: 18, badgeRadius: 8,
    cam: [24, 740, 584, 1055],
    scamLeft: 650
  }
});
```
