# English Convey — long-form videos

Private production record for English Convey's long-form (real-voice, on-camera) videos: final scripts, every writers'-room round,
fact checks, slides built with Khordegir Studio (DariushKhosrowan/ai-video-editor → `khordegir-studio/`), teleprompter and process notes.

| # | Video | Status | Script | Fact check | Slides |
|---|---|---|---|---|---|
| 01 | Why Quietly Saying "No" Makes Everyone Uncomfortable | ✅ Script locked (4 rounds, AI Studio 9.3/10) · ✅ 23 slides rendered · ⏳ to record | [script-final.md](video-01-saying-no/script-final.md) | [FACT-CHECK.md](video-01-saying-no/FACT-CHECK.md) | [slides/](video-01-saying-no/slides/) · [PDF](video-01-saying-no/slides/slides.pdf) · [contact sheet](video-01-saying-no/slides/contact-sheet.png) |

## Folder layout (per video)
- `script-final.md` — recording script with part headers, `[SLIDE n]` cues, B-roll notes, Sources and Fact-check table.
- `FACT-CHECK.md` — claim / paper sentence / URL / status, and what the fact gate changed.
- `rounds/roundN/` — the script each round, every reviewer critique (ChatGPT, DeepSeek, NotebookLM; Grok skipped), the fact-gate rulings, and the AI Studio (Gemini) decision + changelog.
- `slides/` — `video.yaml` (Khordegir Studio project generated from the script's slide cues), `slides.pdf`, `contact-sheet.png`, `mp4/slide-NN.mp4` (1920×1080, 30 fps, 6 s each).
- `prompter.html` — teleprompter (one block per slide, `say:` text).
- `research/` — verified fact sheet, original Gemini research, earlier critiques.
- `process/` — test harness and the template brief sent to Gemini.
- `PROCESS-LOG.md` — what worked/failed with each AI and tool, time spent, lessons.

## Rebuild the slides
```
git clone DariushKhosrowan/ai-video-editor && cd ai-video-editor/khordegir-studio
pip install -r requirements.txt && python3 -m playwright install chromium
python3 -m khordegir build videos/english-convey-video1 --no-copy     # theme: english-convey (LTR)
```
