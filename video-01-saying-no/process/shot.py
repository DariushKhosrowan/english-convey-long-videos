"""usage: python3 shot.py THEME out_prefix slides.json [times...]  -> PNG strip per slide (frames at times + final), prints camOverlap."""
import json, sys
sys.path.insert(0, "/workspace/work/ai-video-editor/khordegir-studio")
from khordegir.render import Renderer
from PIL import Image
theme, prefix, f = sys.argv[1], sys.argv[2], sys.argv[3]
times = [float(x) for x in sys.argv[4:]] or [0.4, 1.0]
slides = json.load(open(f))
with Renderer(theme=theme) as r:
    r.page.evaluate("Stage._camGuide=true")
    for i, s in enumerate(slides):
        info = r.load(s)
        ts = times + [info["duration"] - 0.05]
        ims = []
        for t in ts:
            r.shot(t, path="/tmp/_s.png"); ims.append(Image.open("/tmp/_s.png").convert("RGB").resize((640, 360)))
        strip = Image.new("RGB", (640 * len(ims) + 8 * (len(ims) - 1), 360), (60, 60, 60))
        for k, im in enumerate(ims): strip.paste(im, (k * 648, 0))
        name = f"{prefix}-{i:02d}-{s.get('template')}.png"; strip.save(name)
        full = f"{prefix}-{i:02d}-{s.get('template')}-final.png"; r.shot(info["duration"] - 0.05, path=full)
        print(name, "dur", round(info["duration"], 2), "cam:", r.cam_overlap()[:3])
