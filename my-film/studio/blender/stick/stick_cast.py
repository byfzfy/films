"""Who the stick people are: about twenty traits with an own colour, an own small mark and, more important, an own way to move. No Blender in here, so shots.py may import it.
  col = body, aura = colour of the glowing edge, mark / markc = what they wear, build = how thick, tempo = how fast they do things, life = how restless,
  idle = how they stand and wait, wins = when it goes well, fails = when it goes wrong, how = one line for the writer: what this trait DOES. A label never replaces it."""
def T(col, mark, markc, idle, wins, fails, tempo, life, how, build=1., aura=None): return dict(col=col, mark=mark, markc=markc, idle=idle, wins=wins, fails=fails, tempo=tempo, life=life, how=how, build=build, aura=aura or col)
TRAITS = dict(
    Discipline=T("#8fdcff", "headband", "#eef9ff", "ready", "nodquiet", "again", 1.0, .7, "looks first, does one small thing, does it again. Same beat on a good and on a bad day; falls, gets up, starts at one"),
    Motivation=T("#ffcf2e", ("wrists", "headband"), "#ff5a3c", "bounce", "cheerjump", "slump", 1.35, 1.6, "starts first and loudest, faster than needed, looks around for applause, is gone as soon as it is boring"),
    Talent=T("#b48cff", "headphones", "#2a2440", "lounge", "shrugwin", "stare", .85, .8, "does it once, perfectly, without looking, then lies down. Has never learned what to do when it fails"),
    Ego=T("#f4f1ea", "crown", "#ffcf3f", "chestout", "showoff", "blame", .95, 1.0, "looks at who is watching instead of at the task; picks the heavier thing, never asks, points at others when it breaks"),
    Obsession=T("#ff4a4a", "belt", "#3a0c10", "hunched", "nostop", "harder", 1.45, 1.3, "never stops, not even to sleep or to think; gets faster while the body gets worse", aura="#ff2a2a"),
    Laziness=T("#9fb48a", "hood", "#6c7d5a", "lean", "yawn", "sitdown", .6, .5, "looks for the shortest way and for a place to sit; pushes with one foot; the phone is always near", 1.12),
    Focus=T("#3ee6ff", "glasses", "#101820", "still", "nodquiet", "breathe", 1.0, .35, "moves nothing that is not needed; does not turn the head when something falls down beside it"),
    Distraction=T("#ff8ad0", ("cap",), "#7a4dff", "fidget", "phonewin", "lookaway", 1.2, 2.0, "head turns to every sound; begins three things, holds the wrong one in the hand", .95),
    Consistency=T("#6ee29a", "wrists", "#f2fff6", "ready", "nodquiet", "again", .92, .6, "small steps that all have the same length; is overtaken by everybody and is there at the end"),
    Patience=T("#7fd6c2", "scarf", "#e8fff8", "calm", "smilebow", "breathe", .72, .45, "waits until the swinging thing has shown its rhythm, then walks through without hurry"),
    Fear=T("#c9d4ea", ("hood",), "#7d8aa8", "shaky", "relief", "backoff", 1.25, 1.8, "one step forward, two back; sees the danger first, and that sometimes saves them", .9),
    Courage=T("#ff8a1f", "scarf", "#ffe0b8", "ready", "fistup", "again", 1.1, .9, "is afraid too: stops, breathes, goes anyway. Reaches a hand to whoever lies on the ground"),
    Confidence=T("#ffb35c", "tie", "#20304a", "hips", "fistup", "shrugit", 1.0, .8, "stands wide, takes room, tries at once and laughs when it goes wrong"),
    Intelligence=T("#5f9dff", "glasses", "#f6f2e6", "think", "nodquiet", "think", .85, .7, "walks around the thing first, finds the lever, needs a third of the strength"),
    HardWork=T("#e8a05a", ("belt", "wrists"), "#5a3a20", "sleeves", "wipebrow", "again", 1.12, .9, "carries two while others carry one, breathes heavily, never takes the short way even when it is right there", 1.1),
    Overthinking=T("#c4b2e6", "antenna", "#ffe14a", "pace", "doubt", "headhold", .8, 1.5, "plans the first step until the others are at the goal; walks in circles; draws it once more"),
    Instinct=T("#ffe27a", "belt", "#7a2a10", "crouched", "howl", "shakeoff", 1.5, 1.2, "acts before it looks: right in a blink or wrong in a blink"),
    Ambition=T("#ff6b8a", "backpack", "#3c2a56", "lookingup", "nextgoal", "again", 1.2, 1.0, "looks at the next step while standing on this one; takes too much along"),
    SelfControl=T("#a8e0ff", "belt", "#0e2a4a", "calm", "breathe", "breathe", .95, .4, "the hand goes out, stops, comes back. The fight happens in the arm, not in the face"),
    Persistence=T("#58c47a", "headband", "#fff2c8", "tiredstand", "sink", "crawlon", .9, .9, "slowest of all and the only one that does not count its falls; crawls when walking is over"),
    You=T("#f3f1ec", "scarf", "#ff7a3c", "ready", "fistup", "slump", 1., 1., "the viewer: an ordinary person who decides something"),
    Shadow=T("#4b3f86", ("hood",), "#352b63", "hunched", "stare", "stare", .9, .6, "the voice inside: copies, whispers, stands where the light ends", 1., "#8b5cff"),
    Crowd=T("#8d93a3", (), "#ffffff", "calm", "clap", "lookaway", 1., .8, "people around: grey, never as bright as the ones who matter"))
