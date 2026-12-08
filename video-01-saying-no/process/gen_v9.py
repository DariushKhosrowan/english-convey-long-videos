#!/usr/bin/env python3
"""Build videos/english-convey-video1/video.yaml (viral-v1) from script-v9.md. Narration is read from the script, never typed here."""
import re, sys, yaml, copy
OUT = sys.argv[1]
SCRIPT = sys.argv[2] if len(sys.argv) > 2 else "/workspace/work/podcast/script-v9.md"  # ecl: ../script-final.md
OLD = yaml.safe_load(open(OUT))
body = open(SCRIPT).read().split("\n---")[0]
SAY = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r"^(\d+)\. (.+)$", body, re.M)}
assert len(SAY) == 83, len(SAY)

CH = [
    ("THE PAUSE", "The pause", "ill-cafe-freeze.jpg"),
    ("FORCE 1 · FEAR IN YOUR HEAD", "Fear in your head", "ill-ava-im-good.jpg"),
    ("FORCE 2 · SILENT JUDGMENT", "Silent judgment", "ill-eyes-on-menu.jpg"),
    ("FORCE 3 · THE POWER OF THREE", "The power of three", "ill-asch-room.jpg"),
    ("THREE FAST MOVES", "Three fast moves", "ill-cafe-phone-raised.jpg"),
    ("FIVE SECONDS", "Five seconds", "ill-cafe-laugh.jpg"),
]
START = {1: 1, 12: 2, 30: 3, 53: 4, 71: 5, 77: 6}   # beat -> chapter (53 = "The third force…" opens chapter 4 on screen)
FL = "Flynn & Lake (2008), JPSP 95(1), 128–143 · Study 2"
GK = "Givi & Kirk (2024), JPSP 126(6), 1103–1115"
AS = "Asch (1955), Scientific American 193(5), 31–35"
MO = "Monin, Sawyer & Marquez (2008), JPSP 95(1), 76–93"
GO = "Goffman (1959), The Presentation of Self in Everyday Life"
ILL = "Illustration (AI-generated, recurring café characters)"
BARS = [{"label": "1 wrong voice", "value": 3.6, "opponents": 1, "word": "3.6"},
        {"label": "2 wrong voices", "value": 13.6, "opponents": 2, "word": "13.6"},
        {"label": "3 wrong voices", "value": 31.8, "opponents": 3, "word": "31.8", "highlight": True}]
def vp(photo, text, **k):
    d = {"template": "viral_podcast", "photo": photo, "motion": k.pop("motion", "zoom-in"), "visual_look": k.pop("look", "warm-essay"),
         "font_style": k.pop("font", "viral-sans"), "text_position": k.pop("pos", "lower"), "text": text}
    d.update(k); return d
def bars(**k):
    d = {"template": "asch_lines", "mode": "bars", "eyebrow": "ASCH (1955) · THE GROUP GROWS", "title": "Errors by size of the wrong *majority*",
         "bars": copy.deepcopy(BARS), "source": AS}
    d.update(k); return d
def chat_crew(**k):
    d = {"template": "group_chat", "title": "Café crew ☕", "members": "Leo, Priya, Sam, you", "tag": "ILLUSTRATION"}
    d.update(k); return d

B = {
 # ---------------- Chapter 1 · the approved hook (0–45 s)
 1: vp("ill-cafe-phone-raised.jpg", "Three friends. *One phone.*", motion="static", pos="upper-side",
       shot={"from": {"x": 16, "y": 30, "z": 2.2}, "to": {"x": 50, "y": 50, "z": 1.0}}, retention="hook-consequence",
       sfx=[{"type": "ambience-cafe", "t": 0, "label": "café murmur bed under the hook"}, {"type": "phone-tap", "word": "phone"}], source=ILL),
 2: {"template": "montage", "panels": [{"photo": "ill-ava-im-good.jpg", "kicker": "One person looks up", "text": "\"I'm good, *thanks*.\"", "at": "good"}],
     "cine_transition": "whip", "sfx": [{"type": "low-tone", "word": "good", "label": "low tonal shift under the refusal"}], "source": ILL},
 3: vp("ill-cafe-freeze.jpg", "Watch the *room*.", motion="static", look="noir-doc", pos="upper-side", cine_transition="cut",
       shot={"from": {"x": 50, "y": 48, "z": 1.0}, "to": {"x": 50, "y": 46, "z": 1.12}},
       cine_freeze={"word": "room", "text": "THE FREEZE", "hold": 1.4}, retention="silence",
       sfx=[{"type": "near-silence", "word": "room", "label": "café bed drops out"}], source=ILL),
 4: vp("ill-cafe-freeze.jpg", "No argument. *No anger.*", motion="static", look="noir-doc", continues=True,
       shot={"from": {"x": 30, "y": 40, "z": 1.7}, "to": {"x": 52, "y": 42, "z": 1.7}},
       cine_slam=[{"word": "argues", "text": "Nobody argues.", "size": 150, "color": "white", "hold": 0.55},
                  {"word": "angry", "text": "Nobody gets angry.", "size": 150, "hold": 0.7}], source=ILL),
 5: {"template": "zoom_to_detail", "image": "ill-cafe-freeze.jpg", "focus": {"x": 58, "y": 60}, "zoom": 1.9, "radius": 170,
     "eyebrow": "Freeze-frame", "label": "Eyes on the *menu*", "label_side": "left", "at": "suddenly",
     "caption": "Nobody knows what to *do*", "caption_at": "knows", "source": ILL},
 6: vp("ill-unwanted-yes.jpg", "A *yes* you didn't want", motion="push-drift", look="pure-cinema", retention="you-moment",
       cine_slam=[{"word": "awkward", "text": "five awkward seconds", "size": 130, "hold": 0.8}],
       sfx=[{"type": "ambience-return", "t": 0.3, "label": "street hum"}], source=ILL),
 7: {"template": "montage", "panels": [{"photo": "ill-ava-im-good.jpg", "kind": "echo", "kicker": "What the person saying no imagines",
       "text": "We *overestimate* how upset they'll feel", "echoes": ["\"wow, ok then\"", "\"so rude\"", "\"she hates us\"", "\"never inviting her again\""],
       "reply": "\"No worries — next time!\"", "collapse_at": "feel"}], "retention": "re-hook", "cine_transition": "zoom", "source": GK},
 8: vp("ill-eyes-on-menu.jpg", "Went along → liked the refuser *less*", motion="pan-left", look="noir-doc", source=MO),
 9: {"template": "chapter_map", "mode": "overview", "eyebrow": "The roadmap", "caption": "Three forces behind the *silence*", "caption_at": "silence",
     "reveal_words": ["three", "psychological", "forces", "help", "explain", "silence"]},
 10: {"template": "big_number", "eyebrow": "ASCH · ONE TRUTHFUL PARTNER", "prefix": "1/", "number": "4", "from": 4, "color": "accent",
      "preset": "halo-pulse", "caption": "wrong answers — about a *quarter* as often", "image": "ill-asch-ally.jpg", "retention": "payoff-promise",
      "cine_tease": "here's the strangest clue", "cine_tease_pos": "top-right-low", "source": AS + " · illustration"},
 11: bars(plateau_label="After three: barely more", cine_tease="Why?", cine_tease_pos="bottom-right", retention="open-loop"),
 # ---------------- Chapter 2 · fear in your head
 12: {"template": "chapter_map", "mode": "enter", "current": 2, "prefix": "FORCE", "number": "1", "title": "Fear *Inside* Your Own Head",
      "subtitle": "It hits before anyone else reacts.", "image": "ill-ava-im-good.jpg", "retention": "payoff-promise"},
 13: {"template": "montage", "panels": [{"photo": "wm-columbia-low-library.jpg", "kicker": "Columbia · Flynn & Lake (2008)", "text": "Flip the scene: *you* ask", "at": "flip"},
       {"photo": "wm-gym-entrance.jpg", "kicker": "The favor", "text": "\"Walk me to the *gym*?\"", "at": "walk"}], "source": FL},
 14: {"template": "number_morph", "phase": "guess", "from_value": "7.2", "to_value": "2.3", "from_label": "THEIR GUESS", "to_label": "REALITY",
      "caption": "people they expected to ask for *one* yes", "to_caption": "people they actually needed, on average", "source": FL},
 15: {"template": "number_morph", "phase": "reality", "from_value": "7.2", "to_value": "2.3", "from_label": "THEIR GUESS", "to_label": "REALITY",
      "caption": "people they expected to ask for *one* yes", "to_caption": "people they actually needed, on average", "continues": True,
      "retention": "stat-payoff", "source": FL},
 16: {"template": "number_morph", "phase": "compare", "from_value": "7.2", "to_value": "2.3", "from_label": "THEIR GUESS", "to_label": "REALITY",
      "caption": "people they expected to ask for *one* yes", "to_caption": "people they actually needed, on average", "ratio": "≈3×",
      "ratio_label": "roughly *three times* as many asks as needed", "compare_word": "three", "continues": True, "source": FL},
 17: {"template": "kinetic_text", "eyebrow": "WHAT ASKERS MISS", "text": "How uncomfortable it feels to *refuse* face to face",
      "bg_image": "wm-two-hands-coffee.jpg", "align": "start", "cine_slam": [{"word": "refuse", "text": "refuse", "hold": 0.8}], "source": FL},
 18: vp("gym-campus-stranger.jpg", "Saying no face to face is *hard*", motion="pan-right", source=FL),
 19: vp("couple-dinner-invitation.jpg", "Now take the *other chair*", motion="zoom-out", cine_transition="whip", source=GK),
 20: {"template": "evidence_doc", "paper_label": "Journal of Personality and Social Psychology · 2024", "paper_title": "Saying no",
      "paper_authors": "Givi & Kirk (2024) · pilot survey", "sentence": "Accepted an invitation they *didn't want*", "eyebrow": "PILOT SURVEY",
      "stat": "77%", "stat_word": "77", "label": "had accepted an unwanted invitation", "caveat_value": "51", "caveat_word": "51",
      "caveat": "people in a small *pilot* — not \"77% of everyone\"", "source": GK + " (pilot)"},
 21: vp("ill-unwanted-yes.jpg", "They *feared* what no would cause", motion="zoom-in", look="noir-doc", retention="callback", source=GK),
 22: {"template": "big_number", "eyebrow": "2024 · FIVE STUDIES", "number": "2000", "suffix": "+", "color": "accent",
      "caption": "participants across *five* studies", "image": "library-research-archive.jpg", "source": GK},
 23: {"template": "montage", "panels": [{"photo": "couple-dinner-invitation.jpg", "text": "One partner wrote a *real* invitation", "at": "partner", "kicker": "Real couples"},
       {"photo": "couple-dinner.jpg", "text": "The other was told to *decline* it", "at": "other", "kicker": "Real couples"},
       {"photo": "journal-writing-desk.jpg", "text": "Both reported how they *felt*", "at": "both", "kicker": "Real couples"}], "source": GK},
 24: {"template": "group_chat", "title": "Priya", "members": "online", "tag": "ILLUSTRATION", "side": "left",
      "messages": ["Priya: Dinner at ours Friday? 🍝", {"from": "me", "text": "Ah, I can't this time — thank you though!", "at": "saying"},
                   {"from": "Priya", "text": "No worries at all! Next time 😊", "at": "inviter", "react": "❤️"}],
      "caption": "We *overestimate* how upset they'll be", "caption_at": "overestimated", "source": GK},
 25: {"template": "kinetic_text", "eyebrow": "THE SECOND FEAR", "text": "…and the invitations *stop*", "bg_image": "wm-hand-phone-blank.jpg",
      "align": "start", "cine_slam": [{"word": "stop", "text": "stop", "hold": 0.7}], "source": GK},
 26: {"template": "montage", "panels": [{"photo": "phone-group-chat.jpg", "kind": "echo", "kicker": "What the decliner imagines",
       "text": "You fixate on the bare *\"no\"*", "echoes": ["\"wow, ok then\"", "\"they don't like us\"", "\"never inviting again\"", "\"so rude\""],
       "reply": "\"No worries — next time!\"", "collapse_at": "thoughts"}], "cine_transition": "zoom", "source": GK},
 27: {"template": "montage", "panels": [{"photo": "wm-book-stack.jpg", "text": "Everyday, *low-stakes* invitations", "at": "everyday", "kicker": "Keep the scope in mind"},
       {"photo": "wm-notebook-writing.jpg", "text": "Mostly *imagined* scenarios", "at": "imagined", "kicker": "Keep the scope in mind"},
       {"photo": "world-map-dark.jpg", "text": "Big moments or other *cultures* may differ", "at": "big", "kicker": "Keep the scope in mind"}],
      "cine_transition": "whip", "source": GK},
 28: vp("ill-cafe-phone-raised.jpg", "Often *milder* than we predict", motion="static", retention="callback",
        shot={"from": {"x": 50, "y": 50, "z": 1.0}, "to": {"x": 80, "y": 42, "z": 1.8}}, source=ILL),
 29: {"template": "zoom_to_detail", "image": "ill-eyes-on-menu.jpg", "focus": {"x": 48, "y": 36}, "zoom": 1.7, "radius": 150,
      "eyebrow": "Back at the café", "label": "This discomfort looks *real*", "label_side": "left", "at": "menu",
      "caption": "Where does that come *from*?", "caption_at": "where", "retention": "open-loop", "source": ILL},
 # ---------------- Chapter 3 · silent judgment
 30: {"template": "chapter_map", "mode": "enter", "current": 3, "prefix": "FORCE", "number": "2", "title": "The Silent *Judgment*",
      "subtitle": "A limit — or a mirror?", "image": "ill-eyes-on-menu.jpg"},
 31: {"template": "montage", "panels": [{"photo": "chocolate-vanilla.jpg", "text": "A *limit* says what you want", "at": "limit", "kicker": "Vanilla vs chocolate"},
       {"photo": "wm-teacup.jpg", "text": "No *mirror* held up to anyone", "at": "mirror", "kicker": "Nobody feels judged"}]},
 32: chat_crew(messages=["Leo: did you see Dan's slides today 😂", "Sam: 💀💀 the font", {"from": "me", "text": "I'm going to sit this one out.", "at": "join"}],
               caption="A *mirror* is different", caption_at="mirror"),
 33: chat_crew(prior=3, continues=True, messages=["Leo: did you see Dan's slides today 😂", "Sam: 💀💀 the font",
               {"from": "me", "text": "I'm going to sit this one out.", "at": "join"},
               {"from": "Leo", "text": "Come on, it's just a joke. 🙄", "at": "come", "typing": 0.6}],
               caption="\"It's *just a joke*.\"", caption_at="joke", retention="silence"),
 34: chat_crew(prior=4, continues=True, messages=["Leo: did you see Dan's slides today 😂", "Sam: 💀💀 the font",
               {"from": "me", "text": "I'm going to sit this one out.", "at": "join"}, "Leo: Come on, it's just a joke. 🙄",
               {"from": "Priya", "text": "…yeah ok. let's drop it", "at": "laughter", "typing": 1.2}],
               silence="· · ·   NO ONE TYPES   · · ·", silence_at=0.4, caption="Everyone can hear their own *laughter*", caption_at="suddenly"),
 35: {"template": "zoom_to_detail", "image": "wm-opera-auditorium.jpg", "focus": {"x": 50, "y": 42}, "zoom": 1.8, "radius": 170,
      "eyebrow": "A lens · 1959", "label": "Erving *Goffman*", "at": "Goffman", "caption": "Everyday life as a kind of *theater*",
      "caption_at": "theater", "source": GO},
 36: vp("conference-glass-table.jpg", "Front stage: we *manage* how we come across", motion="pan-right", look="noir-doc", source=GO,
        cine_subscribe={"word": "front", "text": "SUBSCRIBE"}),
 37: {"template": "quote_highlight", "eyebrow": "Goffman's term", "quote": "“The definition of the *situation*”", "speaker": "Erving Goffman (1959)",
      "role": "the shared sense of what's going on here", "image": "family-dinner-pause.jpg", "source": GO},
 38: {"template": "kinetic_text", "eyebrow": "OUR INTERPRETATION · NOT A LAB FINDING", "text": "One calm no steps *off the script*",
      "bg_image": "ill-cafe-freeze.jpg", "align": "start", "source": GO},
 39: {"template": "lower_third", "tag": "STUDY · 2008", "name": "Benoît Monin & colleagues", "role": "\"The rejection of moral rebels\" · JPSP",
      "background": {"image": "moral-rebel-speech.jpg", "dim": 0.3}, "cine_tease": "They're disliked.", "cine_tease_pos": "top-right-low", "source": MO},
 40: {"template": "evidence_doc", "paper_label": "Journal of Personality and Social Psychology · 2008", "paper_title": "The rejection of moral rebels",
      "paper_authors": "Monin, Sawyer & Marquez · 4 studies", "sentence": "People who refuse *on principle*", "eyebrow": "STUDY · 2008",
      "stat": "4", "label": "studies — they called them *“moral rebels”*", "source": MO},
 41: vp("wm-studio-microphones.jpg", "Record a speech *against* your own view", motion="zoom-in", look="noir-doc", source=MO + " · Study 1"),
 42: vp("solo-voice-crowd.jpg", "Another student simply *refused*", motion="drift-up", look="pure-cinema",
        cine_slam=[{"word": "refused", "text": "refused", "hold": 0.8}], source=MO + " · Study 1"),
 43: {"template": "montage", "panels": [{"photo": "moral-rebel-speech.jpg", "text": "Outside observers: *preferred* the rebel", "at": "outside", "kicker": "Study 1"},
       {"photo": "university-lecture-seats.jpg", "text": "Went along: liked them *less*", "at": "gone", "kicker": "Study 1"}], "source": MO},
 44: {"template": "zoom_to_detail", "image": "suspect-lineup-dossier.jpg", "focus": {"x": 55, "y": 50}, "zoom": 1.7, "eyebrow": "Study 2 · darker",
      "label": "*Rigged* information", "at": "rigged", "caption": "Pointed at the only Black suspect", "caption_at": "Black", "source": MO},
 45: {"template": "montage", "panels": [{"photo": "suspect-lineup-dossier.jpg", "text": "The rebel called the task *biased*", "at": "biased", "kicker": "Study 2"},
       {"photo": "psychology-lab.jpg", "text": "Went along: liked them less — a *smaller* gap", "at": "went", "kicker": "Study 2"}], "source": MO},
 46: {"template": "kinetic_text", "eyebrow": "OBSERVERS · STUDY 2", "text": "*More moral* — but not significantly preferred", "bg_image": "archive-newspaper.jpg",
      "align": "start", "source": MO},
 47: {"template": "hook_title", "kicker": "THE QUESTION", "title": "Why resent someone", "accent_line": "for doing the right thing?",
      "background": {"image": "solo-voice-crowd.jpg", "dim": 0.62}, "retention": "re-hook"},
 48: {"template": "evidence_doc", "paper_label": "Journal of Personality and Social Psychology · 2008", "paper_title": "The rejection of moral rebels",
      "paper_authors": "Monin, Sawyer & Marquez · Study 3", "sentence": "Went along → expected the rebel to *look down on them*",
      "eyebrow": "STUDY 3 · THE REASON", "stat": "3", "stat_word": "third", "label": "the third study: they expected the rebel's *judgment*", "source": MO},
 49: vp("ill-eyes-on-menu.jpg", "The judgment they *expected*", motion="zoom-in", look="noir-doc", retention="callback", source=ILL),
 50: {"template": "evidence_split", "phase": "verdict", "title": "Did the value-writing result *replicate*?", "left_kicker": "ORIGINAL · 2008",
      "left_headline": "Study 4 · lab experiment", "left_authors": "Monin, Sawyer & Marquez", "left_finding": "Writing about a personal value *removed the gap*",
      "left_stamp": "EFFECT FOUND", "left_stamp_word": "removed", "right_kicker": "REPLICATION · ONLINE", "right_headline": "Online replication",
      "right_authors": "Holubar (2015)", "right_finding": "Did *not* repeat the result", "right_stamp": "NOT REPEATED", "right_word": "later",
      "right_stamp_word": "repeat", "caution": "…and the original author *disputed* that replication", "caution_word": "disputed",
      "source": "Holubar (2015) OSF a4fmg · Monin (2015) OSF 3s2zd"},
 51: {"template": "montage", "panels": [{"photo": "suspect-lineup-dossier.jpg", "text": "Morally charged tasks — *not* dinner plans", "at": "morally", "kicker": "Keep the scope in mind"},
       {"photo": "ill-ava-im-good.jpg", "text": "A camera refusal isn't a *moral stand*", "at": "camera", "kicker": "Back at the café"}]},
 52: vp("ill-cafe-freeze.jpg", "A *verdict* — or a limit?", motion="zoom-in", look="noir-doc", cine_tease="a simple no can suddenly feel personal",
        cine_tease_pos="top-right-low", retention="open-loop", source=ILL),
 # ---------------- Chapter 4 · the power of three
 53: {"template": "chapter_map", "mode": "enter", "current": 4, "prefix": "FORCE", "number": "3", "title": "The Power of *Three*",
      "subtitle": "No judgment needed. Just numbers.", "image": "ill-asch-room.jpg"},
 54: {"template": "asch_lines", "mode": "baseline", "eyebrow": "EARLY 1950s · ALONE", "value": 1, "prefix": "<", "suffix": "%", "value_word": "1",
      "label": "wrong when judging alone — the task was *obvious*", "source": AS},
 55: vp("ill-asch-room.jpg", "Everyone before you is *in on it*", motion="static", look="noir-doc",
        shot={"from": {"x": 50, "y": 50, "z": 1.0}, "to": {"x": 72, "y": 62, "z": 1.5}}, source="Illustration · " + AS),
 56: {"template": "asch_lines", "mode": "group", "eyebrow": "THE SETUP", "title": "Everyone gives the *same wrong* answer", "people": 7,
      "real_index": 5, "answer": "A", "answers_word": "one", "step": 0.28, "caption": "Gold = the one real participant · the rest work for Asch",
      "retention": "silence", "source": AS},
 57: vp("ill-asch-room.jpg", "Your *turn*.", motion="static", look="noir-doc", pos="upper-side", continues=True,
        shot={"from": {"x": 80, "y": 60, "z": 1.9}, "to": {"x": 88, "y": 62, "z": 2.3}},
        cine_slam=[{"word": "turn", "text": "your turn", "size": 190, "hold": 0.8}], sfx=[{"type": "countdown-beep", "word": "turn"}], source="Illustration"),
 58: {"template": "asch_lines", "mode": "answers", "eyebrow": "UNDER PRESSURE", "value": 36.8, "value_word": "36.8",
      "label": "of the *answers* were wrong", "not_label": "not 36.8% of people", "not_word": "people", "retention": "stat-payoff", "source": AS},
 59: {"template": "asch_lines", "mode": "people", "eyebrow": "ASCH (1955) · PEOPLE", "title": "How many people *ever* went along?", "figures": 8,
      "groups": [{"share": 0.25, "value": "≈ 1/4", "label": "never went along", "color": "accent", "word": "quarter"},
                 {"share": 0.75, "value": "≈ 3/4", "label": "went along at least once", "color": "danger", "word": "three"}], "source": AS},
 60: vp("wm-street-crowd.jpg", "Change one thing: the *crowd*", motion="pan-left", look="pure-cinema",
        cine_tease="Fewer know the separate trials", cine_tease_pos="top-right-low", retention="re-hook", source=AS),
 61: bars(limit=1),
 62: bars(show=1, limit=2, continues=True),
 63: bars(show=2, limit=3, continues=True, retention="silence"),
 64: bars(show=3, continues=True, plateau_label="After three: very little more", plateau_at="bigger", cine_freeze={"word": "after", "text": "WAIT.", "hold": 1.4}),
 65: {"template": "big_number", "eyebrow": "AN ANALOGY, NOT PROOF", "number": "3", "color": "accent", "caption": "about where the pressure *stopped climbing*",
      "detail": "Lines on a card aren't friends at a café", "image": "ill-cafe-phone-raised.jpg", "cine_transition": "match", "source": AS},
 66: vp("ill-asch-ally.jpg", "One *truthful* partner", motion="static", look="pure-cinema",
        shot={"from": {"x": 50, "y": 55, "z": 1.0}, "to": {"x": 30, "y": 52, "z": 1.6}}, retention="payoff", source="Illustration · " + AS),
 67: {"template": "big_number", "eyebrow": "WITH ONE TRUTHFUL PARTNER", "prefix": "1/", "number": "4", "from": 4, "color": "accent", "preset": "slam-count",
      "caption": "wrong answers — about a *quarter* as often", "image": "ill-asch-ally.jpg", "retention": "stat-payoff", "source": AS},
 68: {"template": "kinetic_text", "eyebrow": "THE MAJORITY WAS STILL THERE", "text": "It just wasn't *unanimous* anymore.", "bg_image": "ill-asch-room.jpg",
      "align": "start", "source": AS},
 69: {"template": "bad_vs_good", "eyebrow": "Our takeaway", "bad": "Win the room", "good": "Show that disagreeing is *possible*",
      "bad_label": "You don't have to", "good_label": "You just have to", "bad_at": "win", "good_at": "show", "image": "ill-asch-ally.jpg"},
 70: {"template": "zoom_to_detail", "image": "ill-eyes-on-menu.jpg", "focus": {"x": 48, "y": 36}, "zoom": 1.8, "radius": 150,
      "eyebrow": "Back at the café", "label": "Judging you — or *relieved*?", "label_side": "left", "at": "menu",
      "caption": "Maybe you showed them no was *allowed*", "caption_at": "maybe", "cine_tease": "Maybe you just showed them no was allowed.",
      "cine_tease_pos": "top-right-low", "retention": "callback", "source": ILL},
 # ---------------- Chapter 5 · three fast moves
 71: {"template": "chapter_map", "mode": "enter", "current": 5, "prefix": "CHAPTER", "number": "5", "title": "Three *Fast* Moves",
      "subtitle": "Not every silence is strength.", "image": "ill-cafe-phone-raised.jpg"},
 72: {"template": "checklist_reveal", "eyebrow": "Inspired by the research — not tested in it", "title": "One move per *force*",
      "items": [{"text": "Fear → keep it *short and warm*", "at": "fast", "tone": "todo"},
                {"text": "Mirror → your *limit*, not their flaw", "at": "inspired", "tone": "todo"},
                {"text": "Group → let the *silence* sit", "at": "tested", "tone": "todo"}], "image": "wm-tea-pot-table.jpg"},
 73: chat_crew(tag="MOVE 1 · THE FEAR", messages=["Leo: everyone get in the video! 📱", {"from": "me", "text": "I'm good, thanks, you all go ahead.", "at": "good"},
               {"from": "Priya", "text": "ok! save you a pastry 🥐", "at": "milder", "react": "❤️"}], caption="Short. *Warm.* Done.", caption_at="short"),
 74: {"template": "group_chat", "title": "Sam", "members": "online", "tag": "MOVE 2 · THE MIRROR", "side": "left",
      "messages": ["Sam: come on, get in the video 👀", {"from": "me", "text": "I'm staying off camera today.", "at": "staying", "verdict": "✓ YOUR LIMIT"},
                   {"from": "me", "text": "You're all addicted to posting.", "at": "addicted", "strike": True, "verdict": "✗ THEIR FLAW"}],
      "caption": "Your *limit* — not their flaw", "caption_at": "state"},
 75: vp("ill-cafe-freeze.jpg", "Let the silence *sit*", motion="static", look="noir-doc", pos="upper-side",
        shot={"from": {"x": 50, "y": 50, "z": 1.15}, "to": {"x": 50, "y": 50, "z": 1.0}},
        cine_slam=[{"word": "sit", "text": "let it sit", "size": 170, "hold": 0.9}], sfx=[{"type": "near-silence", "word": "silence"}], source=ILL),
 76: {"template": "montage", "panels": [{"photo": "coworker-office-pause.jpg", "text": "A *boss* isn't your friends", "at": "boss", "kicker": "Read your room"},
       {"photo": "world-map-dark.jpg", "text": "Directness varies across *cultures*", "at": "directness", "kicker": "Read your room"}],
      "cine_tease": "read your room", "cine_tease_pos": "top-right-low", "retention": "open-loop"},
 # ---------------- Chapter 6 · five seconds
 77: {"template": "chapter_map", "mode": "enter", "current": 6, "prefix": "CHAPTER", "number": "6", "title": "Five *Seconds*",
      "subtitle": "Back at the café, one last time.", "image": "ill-ava-im-good.jpg", "retention": "callback"},
 78: {"template": "big_number", "eyebrow": "THE PAUSE", "number": "5", "color": "text", "preset": "minimal-count", "caption": "quiet *seconds*",
      "image": "ill-cafe-freeze.jpg", "retention": "silence", "sfx": [{"type": "near-silence", "t": 0}], "source": ILL},
 79: vp("ill-cafe-laugh.jpg", "Someone *laughs*.", motion="zoom-out", look="warm-essay", cine_transition="leak",
        sfx=[{"type": "laugh-soft", "word": "laughs"}, {"type": "ambience-return", "word": "conversation", "label": "café bed returns"}],
        retention="payoff", source=ILL),
 80: {"template": "kinetic_text", "eyebrow": "NOTHING DRAMATIC HAPPENED", "text": "And that's *the point*.", "bg_image": "ill-cafe-laugh.jpg", "align": "start"},
 81: {"template": "chapter_map", "mode": "complete", "next": "AI confidence", "caption": "Next time: when the confident voice is an *AI*",
      "caption_at": "next", "cine_transition": "dim", "retention": "next-episode-loop"},
 82: vp("ill-asch-ally.jpg", "That voice could be *yours*.", motion="zoom-in", look="pure-cinema",
        cine_slam=[{"word": "yours", "text": "yours", "size": 210, "hold": 0.9}], retention="callback", source=AS + " · illustration"),
 83: {"template": "end_screen", "eyebrow": "Comment below", "question": "When did you last say *\"yes\"* just to avoid five awkward seconds?",
      "videos": [{"title": "When the Confident Voice Is an *AI*", "image": "ai-glass-reflection.jpg", "label": "Next episode"}],
      "image": "ill-cafe-laugh.jpg", "retention": "comment-question", "sfx": [{"type": "ambience-cafe", "t": 0, "label": "low café bed under the CTA"}]},
}
assert sorted(B) == list(range(1, 84))
slides, ch = [], 1
for n in range(1, 84):
    ch = START.get(n, ch)
    s = dict(B[n]); s["say"] = SAY[n]; s["act"] = ch; s["chapter_title"] = CH[ch - 1][0]
    slides.append(s)
doc = {"title": "Why a Calm \"No\" Makes a Room Freeze", "style": "viral-v1", "theme": "english-convey", "presenter": "hidden",
       "chapters": [{"title": t, "short": sh, "image": im} for t, sh, im in CH]}
for k in ("podcast", "copy", "sources"):
    if k in OLD: doc[k] = OLD[k]
doc["slides"] = slides
hdr = ("# English Convey · Video #1 — SOURCE OF TRUTH (edit this file). Style kit: viral-v1 (frozen, khordegir-studio).\n"
       "# 83 beats · presenter hidden. Narration (`say`) = script v9 (../script-final.md); generated by process/gen_v9.py, never edit `say` here.\n"
       "# Recurring café cast (AI illustrations ill-*.jpg): Leo (teal denim, films), Priya (sage cardigan), Sam (coral hoodie, the menu), Ava (mustard sweater, says no).\n"
       "# Check: python3 -m khordegir lint .   Review: python3 -m khordegir stills .   Record: python3 -m khordegir live .\n")
open(OUT, "w").write(hdr + yaml.safe_dump(doc, allow_unicode=True, sort_keys=False, width=150))
print("wrote", OUT, len(slides), "beats")
