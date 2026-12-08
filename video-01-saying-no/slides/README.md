# Video #1 deck — 98 beats, presenter hidden, style kit **viral-v1** (frozen, reproducible)

viral-v1 (2026-12-08): `video.yaml` is now the single source of truth and declares `style: viral-v1` — every
animation comes from the frozen kit in ai-video-editor (`khordegir-studio/khordegir/styles/viral-v1/`, see its
REPRODUCE.md); nothing in this deck is animated by hand. New in this pass (narration unchanged, `steps.json` says
identical): a **chapter roadmap board** (`chapter_map` — overview at beat 10, fly-in chapter openers at 11/33/64/83,
"all chapters done + next episode" at 95), a progress chip on every beat, `recap_stack` (32), `zoom_to_detail`
callouts (43 Goffman, 55 the rebel, 66 Asch cards), `quote_highlight` (48), the Monin paper as `evidence_doc` (51),
a "wait — disputed" freeze-frame (62, replaces the tease tag that hit the title), readable difference chips (63),
`bad_vs_good` (71), `checklist_reveal` (84), one subscribe chip (34) and an `end_screen` (98).
`golden/` = the reproducibility snapshot: `python3 -m khordegir golden $SLIDES --golden $SLIDES/golden` → REPRODUCED.
The v1–v4 generator is kept as `../process/make_yaml_v4.py` (legacy; do not run — it would overwrite the deck).

v4 (2026-12-08) adds the retention layer on top of v3: every card / split / bullet layout (beats 10, 19, 24, 28–30, 36,
46, 53, 57, 61, 81, 82, 84) is now a full-bleed `montage` cut on the narration word; 28–30 are one continuous
visual model (imagined reactions multiply, then collapse into the real reply); word slams (spoken words only) every
~20–40 s; the narration's own questions as YouTube-style tease tags (16, 27, 58, 62, 78); chapter cards carry a
chapter scrubber; Asch beat 67 is a live "pause & guess" (3-s countdown ring + comment prompt); takeaway lines are
left-aligned over photos. v4 lives in the `V4` table of `make_yaml.py`.

v3 (2026-12-07) plays the deck as one continuous animated edit (`edit_style: cinematic`): a camera on every beat,
real cross-transitions through the outgoing frame, words landing on the narration, no slide chrome. The narration
is unchanged (`make_yaml.py` alignment check still proves every word of `../script-final.md`). Rules: `../STYLE-GUIDE.md` §7.

Files
- `video.yaml` — the deck (source of truth; edit it directly, never the `say` lines).
- `golden/` — reproducibility snapshot (steps, edit list beats 1–12, cue sheet, 8 frame thumbnails).
- `img/` — photos used by the deck; licences in `img/LICENSES.md` (v3 adds three AI-generated illustrations, §3b).
- `contact-sheet.png`, `slides.pdf` — review stills of all 98 beats (settled frame after the last word lands).
- `steps.json` — OBS step list (one step per beat, with teleprompter text); `../prompter.html` — teleprompter.
- `sound_cues.txt` — every SFX cue on the reel clock (absolute seconds + beat-local time), one per motivated cut.
- `edit-list.json` — the transition and camera move chosen for every beat.
- `thumbnail.jpg` — YouTube thumbnail (one expressive face, visible social tension, 4 words).

Record (needs DariushKhosrowan/ai-video-editor; run from its `khordegir-studio/` folder, `SLIDES=` this folder)
1. Edit `video.yaml` (components and fields: `khordegir/styles/viral-v1/catalog.json`).
2. `python3 -m khordegir lint $SLIDES` — must show 0 errors.
3. `python3 -m khordegir stills $SLIDES` — check `contact-sheet.png` / `slides.pdf` and the QA report.
4. Preview the edit: `python3 -m khordegir reel $SLIDES --from 1 --to 11` (continuous MP4 + cue sheet).
   `--cues-only` writes just the cue sheet + edit list for all 98 beats.
5. `python3 -m khordegir build $SLIDES` — renders `slide-NN.mp4` (into out/; do not commit them) + `steps.json` +
   `prompter.html`. Each clip opens with the real transition out of the previous beat, so clips cut together seamlessly.
6. Record in the studio — no OBS (`khordegir live` → `/studio`, stage + teleprompter + recorder in one window):
   1. Start: `python3 -m khordegir live $SLIDES` and open **http://127.0.0.1:8765/studio** in Chrome or Edge.
      Main view = the stage + your prompter + **Record** and **Next**; everything else is in the menus
      (File · Create · Edit · Record · Export · View · Help) and Preferences (Ctrl+,).
   2. **Edit → Lint deck** (0 errors). **Record → Devices…**: microphone, optional webcam picture-in-picture,
      countdown, recording folder. **Record → Test microphone** — speak, the meter should reach the yellow.
   3. Press **R** → share **this tab** → 3-2-1 → recording the stage at 1920×1080 + your voice.
      **→ / Space / PageDown** (or a clicker) = next beat, **←** = back, **K** = pause, **B** = blank,
      **12 Enter** = beat 12, **F** = stage only (sharpest capture; read from your phone: View → Prompter on your phone).
   4. **R** stops. The take is saved while you record in `$SLIDES/recordings/take-YYYYMMDD-HHMMSS.webm` (do not commit it)
      with `….beats.json` (when each beat appeared).
   5. **Export → Finish last take → MP4**, or `python3 -m khordegir finish $SLIDES/recordings/take-….webm`;
      add `--rerender` to re-render the slides pixel-perfect on your beat timings under your recorded voice.
   OBS still works: the stage URL `http://127.0.0.1:8765/stage` is a 1920×1080 Browser Source and `/prompter` the teleprompter.
7. Edit: lay the clips (or the reel) on the voice track and add the cues from `sound_cues.txt`.
