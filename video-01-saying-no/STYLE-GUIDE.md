# English Convey — Long-form Podcast Visual Style Guide

How Video #1 ("Why Quietly Saying 'No' Makes Everyone Uncomfortable") looks and sounds, and the rules every
later episode should follow. Inspired by the pacing of *The Diary of a CEO*, the map-and-archive texture of
*Johnny Harris*, and the explanatory graphics of *Vox* — we borrow the **principles** (rhythm, clarity, evidence on
screen), never their layouts, typefaces, logos, music, or footage.

## 1. Pacing
- **Hook in the first 5 s.** Slide 1 is a full-frame photo + a single kinetic line that states the tension. No logo
  sting, no "welcome back" before the hook.
- **A visual change every 6–10 s** (never longer than ~10 s on one static frame). One beat ≈ 1–3 script sentences.
  The v2 deck is 98 beats for ~10 min / 1,401 spoken words.
- Alternate rhythm: photo beat → graphic beat → photo beat. Avoid more than 3 consecutive beats of the same template.
- Chapter cards at each script Part (1–5) reset attention; a slim **chapter rail** (`chapter_bar: true`) shows
  where we are.

## 2. Visual vocabulary (studio templates)
| Device | Template(s) | Use for |
|---|---|---|
| Kinetic captions | `kinetic_text`, `hook_title`, `punch_in` | The one line the viewer must remember; word-by-word reveal, key word in gold |
| Pull-quotes | `pull_quote`, `quote_card` | Verbatim quotes from people or papers, always attributed |
| Stat count-ups | `big_number`, `percentage_ring`, `stat_bars`, `waffle_chart` | A single number, counted up from 0, with its source line |
| Study / citation cards | `study_card`, `fact_check`, `two_source_compare` | Author, year, journal, N, finding — plus the caveat (replication status) |
| Contrasts | `split_compare`, `mistake_vs_correct`, `three_cards` | "What people think vs what the data says", phrasing examples |
| B-roll | `viral_podcast`, `image_text` | Full-frame photo with slow **Ken Burns** drift, film grain + vignette |
| Lower-thirds | `lower_third` | Naming a researcher/study or the host's framing line |
| Chapters / outro | `chapter_card`, `podcast_question` | Part breaks; end on a question to drive comments |

## 3. Look
- **Palette (theme `english-convey`)**: background `#090D16` / `#121826`, cards `#131A29` (border `#26324A`),
  text `#F8FAFC` / body `#E2E8F0` / muted `#94A3B8`, **gold accent `#F5B700`** (one highlight per frame),
  danger `#EF4444` (myths, mistakes), good `#10B981` (corrections). Chart series: gold, `#38BDF8`, red, green, `#A78BFA`.
- **Type**: Vazirmatn (stage face, Latin + Persian glyphs) heavy weights for heroes/numbers; a serif
  (Liberation Serif / Georgia) for quotes; JetBrains Mono for data labels and citations. Big sizes: hero 78 px,
  numbers 190 px, body 32 px at 1080p.
- **Texture**: very subtle animated grain + vignette from the cinematic layer (§7), soft vignette and a background dim so text always reads. Editorial "vox" easing
  (fast out, long settle); no bouncy cartoon motion.
- **Photos**: real, documentary-feeling, 16:9, no text or watermarks inside the image. Licensed sources only —
  Wikimedia Commons (`wm-*`) and episode images; every file is listed in `slides/img/LICENSES.md`.

## 4. Fact rules
- Every number or study claim on screen must trace to `FACT-CHECK.md` / `research/FACT-SHEET.md`.
- Interpretations are labelled ("our interpretation", "in our view", "untested"). Replication problems are shown,
  not hidden (e.g. Monin 2008 replication notes).

## 5. Sound
- Cue sheet `slides/sound_cues.txt` (absolute reel time + beat-local time): see §7 for the cinematic-edit cues. Keep SFX under the voice (duck −12 dB or more); low bed music
  only between chapters.

## 6. Recording: presenter hidden
- `presenter: hidden` — **voice-only**. No camera box, PiP, split or webcam layer; every slide renders full-frame.
  The voice is still recorded in OBS while the host reads the teleprompter (`prompter.html`), stepping one beat
  per slide. Toggle with `--presenter visible|hidden` on `khordegir build` / `khordegir stills` or in the
  editor / OBS console.

## 7. Cinematic edit (v3, 2026-12-07) — "an edit, not a slideshow"
The deck is played as **one continuous animated edit** (`edit_style: cinematic`, engine `khordegir/stage/cine.js`).
The viewer must never see a slide boundary. Rules (from the creative-director critique, Reply 2):
- **No slide chrome.** No chapter rail, slide counter, card frames/borders/panels, flat navy pages. Photos sit
  feathered in the frame; beats without a photo get a blurred photo plate as a depth layer. Sparse layouts are
  re-composed to the optical centre (purposeful empty space, not unfinished space).
- **A camera on every beat**, with a personality per act: Act 1 warm handheld · Act 2 subjective (drift, slight
  dutch, depth) · Act 3 observational (locked-off tracks) · Act 4 symmetric group · Act 5 steady and confident.
  Multiplane parallax (background plate vs subject vs near bokeh), depth-of-field racks out as words land.
- **Text arrives word by word on the narration** (word time = its position in `say` at ~150 wpm); the gold
  emphasis word punches; title/hook/chapter key words kick the camera once. Gold only for the insight or the
  surprising number — not every adjective.
- **Transitions are motivated and varied** (never the same twice in a row): match cut / continuous camera
  inside one photo (`shot:` + `continues: true`), whip pan with motion blur, zoom-through, shape/mask reveal,
  light leak (≤ 1 in 6), film burn + letterbox title sequence on chapter changes, RGB glitch (≤ 1 in 14, data
  beats only), **hard cut after a (pause)**, shared-element carry (a word of the outgoing headline flies into
  the same word of the next), dim-to-black into the next-episode teaser. Choose per beat with
  `cine_transition:`; otherwise the engine chooses deterministically.
- **Continuous scenes**: beats 1–5 are one shot inside `cafe-friends.jpg` (table detail → pull back → the phone
  → track across the three → whip to the fourth friend → slow push on her face); 76–77 and 93–94 return to the
  same table (ending callback). 13–15 are one number animation (7.2 collapses into 2.3 → ≈3×); 40–42 one
  group-chat thread; 62–63 one evidence desk; 67–74 one Asch demonstration.
- **Never more than two identical compositions in a row** (`khordegir lint` warns; a beat that `continues` the
  previous shot is the same scene).
- **Data is demonstrated, not carded**: `number_morph`, `evidence_doc` (the caveat — e.g. *51 people, pilot* —
  pinned as large as the number and never animated away), `evidence_split` (original vs replication),
  `asch_lines` (try-it test, group answering one by one, answers-vs-people tiles, sequential bars),
  `group_chat` (real messaging UI, typing indicators, silence). Readability floor on 1080p: body ≥ 30 px,
  captions/sources ≥ 23 px.
- **Sound follows the cuts**: whoosh on whips, swish on masks, riser *into* chapter burns (starts ~1.4 s before
  the cut), low boom on chapter titles and key numbers, typing/pop on chat messages, countdown beeps on the
  Asch test. No whoosh on every cut — match cuts and continuous moves are felt, not heard. Full cue sheet on the
  reel clock: `slides/sound_cues.txt`.
- Preview the edit: `python3 -m khordegir reel $SLIDES --from 1 --to 11` (continuous MP4 + cue sheet). The live
  OBS stage applies the same transitions when stepping with PageDown (no dim/hard swap).
