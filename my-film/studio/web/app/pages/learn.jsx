// Learn: the lessons Claude reads before each step, its skills, and the channels and videos we study. Pages that another part of the studio brings (rivals, refs, ideas) are opened when they are there.
import { useEffect, useState } from "react";
import { BookOpenCheck, ChevronRight, Dumbbell, Hourglass, UsersRound } from "lucide-react";
import { useApp } from "../kit.jsx";
import { Empty, Icon, useSmall } from "../ui.jsx";
import { Academy } from "./academy.jsx";
import { SkillPage } from "./lessons.jsx";
import { Loading, Page } from "./parts.jsx";

export function Learn() {
  const { at, go } = useApp(), small = useSmall(), file = at.a[0] === "file";
  const [tab, id] = at.a, one = tab === "skills" ? id : tab && !["knowledge", "mastery", "models", "file"].includes(tab) ? tab : null; if (one) return <SkillPage key={one} id={one} />;
  if (file) return <Page t="Studio file" wide back={["Learn", () => go("learn")]}><Academy /></Page>;
  return <Page t="Learn" wide sub="What Claude reads before it writes, animates, edits and renders. These are notes and instructions, not training.">
    <div className="cr-more top"><button onClick={() => go("training")}><Icon i={Dumbbell} big /><span><b>AI Training</b><small>What the local agents practise and what they can show for it</small></span><Icon i={ChevronRight} /></button><button onClick={() => go("rivals")}><Icon i={UsersRound} big /><span><b>Channels we study</b><small>What works for others, with sources and dates</small></span><Icon i={ChevronRight} /></button><button onClick={() => go("refs")}><Icon i={BookOpenCheck} big /><span><b>Videos we learn from</b><small>What we take from them, never their stories or pictures</small></span><Icon i={ChevronRight} /></button></div>
    <Academy /></Page>;
}
/** a page from its own file. A missing file never breaks the website: it says that it is not there yet */
export const later = (file, name, title) => function Later({ a }) {
  const { go } = useApp(), [C, set] = useState(null); useEffect(() => { Promise.resolve().then(() => import(`./${file}.jsx`)).then((m) => set(() => m[name] || Object.values(m).find((x) => typeof x === "function") || false), () => set(false)); }, []);
  if (C) return <C a={a} />; return <Page t={title} back={["Learn", () => go("learn")]}>{C === null ? <Loading rows={2} /> : <Empty icon={Hourglass} title="Not here yet"><p>This page is still being built.</p></Empty>}</Page>;
};
