"""Render every listed template's example (EN theme) and example_fa (FA theme): mid frames + final, contact sheet, console errors, cam overlap, overflow check."""
import json, sys
sys.path.insert(0, "/workspace/work/ai-video-editor/khordegir-studio")
from khordegir.render import Renderer
from PIL import Image
T = "/workspace/work/ai-video-editor/khordegir-studio/khordegir/templates"
names = sys.argv[1].split(",")
out = sys.argv[2]
OVERFLOW_JS = """() => { const bad=[]; const st=document.getElementById('stage').getBoundingClientRect();
 document.querySelectorAll('#stage .content [class*="t-"]').forEach(e=>{ const r=e.getBoundingClientRect(); if(!r.width) return;
  if (r.left<st.left-1||r.right>st.right+1||r.top<st.top-1||r.bottom>st.bottom+1) bad.push('offstage:'+e.textContent.slice(0,25));
  if (e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='visible') bad.push('clip:'+e.textContent.slice(0,25)); });
 return bad; }"""
rows = []
for theme, key in (("english-convey", "example"), ("khordegir-dark", "example_fa")):
    with Renderer(theme=theme) as r:
        errs = []; r.page.on("console", lambda m: m.type == "error" and errs.append(m.text)); r.page.on("pageerror", lambda e: errs.append(str(e)))
        r.page.evaluate("Stage._camGuide=true")
        for n in names:
            sch = json.load(open(f"{T}/{n}/schema.json"))
            ex = dict(sch.get(key) or sch.get("example") or {}); ex["template"] = n
            for lay in ("SCAM", "SLIDE"):
                ex["layout"] = lay; errs.clear()
                info = r.load(ex); d = info["duration"]
                ims = []
                for t in (0.35, 0.9, d - 0.05):
                    r.shot(t, path="/tmp/_t.png"); ims.append(Image.open("/tmp/_t.png").convert("RGB").resize((480, 270)))
                ov = r.page.evaluate(OVERFLOW_JS); cam = r.cam_overlap()
                print(f"{theme:15s} {n:14s} {lay:5s} dur={d:.1f} cam={cam[:2]} ovf={ov[:3]} err={errs[:2]}")
                rows.append(ims)
            r.shot(d - 0.05, path=f"{out}-{n}-{theme}-final.png")
W, H = 480 * 3 + 16, 270
sheet = Image.new("RGB", (W, (H + 6) * len(rows)), (90, 90, 90))
for i, ims in enumerate(rows):
    for k, im in enumerate(ims): sheet.paste(im, (k * 488, i * (H + 6)))
sheet.save(out + "-sheet.jpg", quality=80)
