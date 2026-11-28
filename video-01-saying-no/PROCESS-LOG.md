# PROCESS LOG — Video #1 "Why Quietly Saying "No" Makes Everyone Uncomfortable"
Overnight run by Hark, Sat 2026-11-28 01:12 → ~04:30 Tehran (≈3 h 20 min). Owner asleep; nothing paid, no trials, no paid accounts.

## Timeline
| Time (Tehran) | Step |
|---|---|
| 01:15 | Searched for the old draft: `video1_full_slides.tex` found in AI Studio chat "Strategic YouTube Channel Partnership"; **`video1_script.tex` exists nowhere** (only references; the generating chat is gone). Research + old ChatGPT/DeepSeek critiques recovered from english-convey-playbook. |
| 01:25–01:40 | Fact gate set up first: read Monin 2008 full paper, Asch 1955 full text, PubMed abstracts (Givi & Kirk, Flynn & Lake, Henkel, Barasch, Gollwitzer) → `research/FACT-SHEET.md`. |
| 01:37 | AI Studio (Gemini 4 Hydrogen, Extra High) wrote **v0** from the old structure + verified facts. |
| 01:45–02:00 | **Round 1**: ChatGPT 7.7 · DeepSeek 6.8 · NotebookLM 8.3 · Grok skipped → AI Studio decision **v1** (self 8.9). |
| 02:05–02:25 | **Round 2**: ChatGPT 8.0 · DeepSeek 7.5 · NotebookLM 8.0 → **v2** (9.0). |
| 02:30–03:00 | **Round 3**: ChatGPT 7.8 (pasted inline) · DeepSeek 7.5 · NotebookLM 8.1 → **v3** (9.2). |
| 03:05–03:35 | **Round 4 (final)**: ChatGPT 8.7 · DeepSeek 7.8 · NotebookLM 8.8 → **v4 locked** (9.3) + 2 producer fact edits → `script-final.md`. |
| 02:40–04:00 | Khordegir Studio product work (bilingual engine, english-convey theme, 9 templates via AI Studio, fixes, tests, gallery) and push to ai-video-editor (35 web-upload commits, head f7bf681). |
| 03:45–04:00 | Video #1 slides: 23 slides rendered (MP4 + PNG + PDF + prompter), contact sheet checked. |

## What worked / failed, per tool
- **Google AI Studio (Gemini 4 Hydrogen, Thinking Extra High)** — the decision maker. Works only with *Grounding with Google Search ON*; with grounding OFF every free model returns "Permission denied" (footer: "to access without Search grounding use the API"). Even with grounding on, ~1 in 3 runs fail with "Permission denied" → dismiss + Rerun works. File attachments (.md) work and are the best way to pass long critiques. "Download code" on a code block gives byte-exact files. Long code answers hit the output limit (~48 KB): batch A of templates was cut inside the 5th template → ask for ≤5 templates per message.
- **ChatGPT (free, Think on)** — best fact-checker (web search, cites APA/PubMed). Free plan allows only ~2 file uploads per ~24 h; rounds 3–4 had to paste the script inline (works up to ~11 k chars).
- **DeepSeek (DeepThink, search off)** — sign-in via Google needed hCaptcha (solved). Useful structure notes, but repeated a wrong Asch figure ("5.5% / one-seventh") in rounds 3–4 and a wrong "essay not speech" claim.
- **NotebookLM** (now notebook.google.com) — new notebook per round, file source upload works. Strong on delivery/pacing; repeatedly hallucinated the Flynn & Lake design ("7.2 asks for 3 yeses") — rejected with the paper's own sentence.
- **Grok** — skipped every round: grok.com loads but chat and uploads are sign-in gated and there is no saved grok.com login (one attempt only, as instructed).
- **Fact gate (Hark, primary sources)** — essential: 4 rounds × 3 reviewers produced ~12 confident but wrong flags. Every flag was checked against the paper text before AI Studio saw it (rulings in `rounds/round*/factgate-r*.md`).
- **Khordegir Studio** — Playwright + ffmpeg render: ~43–83 s per 6-s slide (3 parallel jobs) on the sandbox; 23 slides in ~10 min. Sandbox has no GitHub credentials → pushes done through the GitHub web upload page, one commit per directory (folder upload with sub-paths is not possible in the browser).

## Lessons
1. Put the verified fact sheet into the very first writer prompt — v0 already avoided "Stanford study", "5%", "77% of people".
2. Ask reviewers for a confidence level + source per flag (added in round 4) — makes wrong flags easy to reject.
3. Reviewers converge at ~8–8.8/10; the remaining gap is mostly taste and over-caution, not facts. Stop at 4 rounds.
4. AI-generated template examples invent studies (e.g. a fake "Nature Human Behaviour 2023" excerpt) — all examples were replaced with verified content from this video.
5. Template engine bug found while testing: `A.fit()` shrank text in non-positioned boxes to the minimum — fixed in core (benefits every template).

## Needs the owner
- Read `script-final.md` aloud once; adjust any phrase that doesn't feel natural in your voice.
- Optional: save a grok.com login if you want Grok in future rooms.
- Recording: OBS with SCAM layout (camera bottom-left), slides from `slides/mp4/`, teleprompter `prompter.html`.
