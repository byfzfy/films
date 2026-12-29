// Writes out/life-deliver/UPLOAD_INFO.txt from the final timeline, so length and chapter times are always right.
//   node scripts/life-upload-info.mjs
import fs from "node:fs";
import path from "node:path";

const ROOT = path.join(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Z]:)/, "$1")), "..");
const tl = JSON.parse(fs.readFileSync(path.join(ROOT, "src/films/life/timeline.json"), "utf8"));
const mmss = (fr) => `${Math.floor(fr / 30 / 60)}:${String(Math.floor((fr / 30) % 60)).padStart(2, "0")}`;
const title = (s) => s.toLowerCase().replace(/\b([a-z])/g, (m) => m.toUpperCase()).replace(/\bA\.m\./i, "A.M.");
const D = path.join(ROOT, "out", "life-deliver");
const chapters = ["0:00 Prologue", ...tl.chapters.map((c) => `${mmss(c.from)} Chapter ${c.num}: ${title(c.title)}`)].join("\n");
const txt = `LONG VIDEO — "Born With Infinite Discipline" (${mmss(tl.total)}, 1920x1080, 30 fps)

FILES
Video:      ${path.join(D, "FINAL_VIDEO.mp4")}
Thumbnail:  ${path.join(D, "THUMBNAIL.png")}  (1280x720)

UPLOAD SETTINGS
- Long video (not a Short). Made for kids: NO.
- Music: already inside the video (original score made in code). Do NOT add phonk or any other music.
- Suggested post time: a day with no Short at the same hour, 15:00–17:00 local.

TITLE
What If You Were Born With Infinite Discipline… But Your Twin Got All the Talent?

DESCRIPTION
You were born second. Born slow. Born with zero talent. Your twin brother Kai got all of it: fast legs, quick mind, perfect timing. But you got the other half: a switch inside you that never turns off. This is your whole life, from the first 412 falls to lane four of an Olympic final.

Which twin are you, talent or discipline? Tell me in the comments, and tell me what you should be born with next.

${chapters}

An original animated story. All characters, art and animation are original and drawn in code. Voices are made offline with Chatterbox (open-source text to speech, MIT licence). Music and sound effects are original, synthesised in code.

#whatif #discipline #animation

TAGS
what if you were born with infinite discipline, born with infinite discipline, infinite discipline, what if you were born with, talent vs discipline, discipline vs talent, whole life animation, your whole life, animated story, motivational animation, discipline motivation, twin brother story, what if story, life story animation, brickmind
`;
fs.mkdirSync(D, { recursive: true });
fs.writeFileSync(path.join(D, "UPLOAD_INFO.txt"), txt);
console.log(txt.split("\n").slice(0, 1).join("") + "\n" + chapters);
