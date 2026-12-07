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
- **Texture**: film grain on (`film_grain: true`), soft vignette and a background dim so text always reads. Editorial "vox" easing
  (fast out, long settle); no bouncy cartoon motion.
- **Photos**: real, documentary-feeling, 16:9, no text or watermarks inside the image. Licensed sources only —
  Wikimedia Commons (`wm-*`) and episode images; every file is listed in `slides/img/LICENSES.md`.

## 4. Fact rules
- Every number or study claim on screen must trace to `FACT-CHECK.md` / `research/FACT-SHEET.md`.
- Interpretations are labelled ("our interpretation", "in our view", "untested"). Replication problems are shown,
  not hidden (e.g. Monin 2008 replication notes).

## 5. Sound
- Per-slide cues in `slides/sound_cues.txt`: `whoosh` / `whoosh-subtle` on transitions, `tick` on count-ups and
  list items, `pop` on badges, `ding` on key reveals. Keep SFX under the voice (duck −12 dB or more); low bed music
  only between chapters.

## 6. Recording: presenter hidden
- `presenter: hidden` — **voice-only**. No camera box, PiP, split or webcam layer; every slide renders full-frame.
  The voice is still recorded in OBS while the host reads the teleprompter (`prompter.html`), stepping one beat
  per slide. Toggle with `--presenter visible|hidden` on `khordegir build` / `khordegir stills` or in the
  editor / OBS console.
