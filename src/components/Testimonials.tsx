import { useEffect, useState } from "react";
import { cn } from "../utils/cn";
import { clientNotes } from "../data";
import { Eyebrow, Leaf, Reveal, goHome } from "./ui";

const DURATION = 7000;

const toneChip: Record<string, string> = {
  moss: "bg-moss",
  clay: "bg-clay",
  marigold: "bg-marigold",
  sage: "bg-sage",
};

/* ---------- featured, auto-advancing ---------- */
function Featured() {
  const [i, setI] = useState(0);
  const [paused, setPaused] = useState(false);
  const [tick, setTick] = useState(0);
  const r = clientNotes[i];

  useEffect(() => {
    if (paused) return;
    const started = performance.now();
    let raf = 0;
    let last = -1;
    const loop = (t: number) => {
      const p = Math.min(1, (t - started) / DURATION);
      // throttle: only re-render when the bar visibly moves (~1%)
      const step = Math.round(p * 100);
      if (step !== last) {
        last = step;
        setTick(step / 100);
      }
      if (p >= 1) {
        setI((v) => (v + 1) % clientNotes.length);
        return;
      }
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    return () => cancelAnimationFrame(raf);
  }, [i, paused]);

  const go = (n: number) => {
    setI((n + clientNotes.length) % clientNotes.length);
    setTick(0);
  };

  return (
    <div
      className="relative overflow-hidden rounded-[2.5rem] bg-cream p-8 ring-1 ring-forest/10 sm:p-12"
      onMouseEnter={() => setPaused(true)}
      onMouseLeave={() => setPaused(false)}
    >
      <Leaf className="absolute -right-8 -top-10 h-52 rotate-[20deg] text-mint" />

      <div className="relative">
        <span className="font-display text-[7rem] leading-[0.5] text-clay/25">“</span>

        <blockquote key={i} className="animate-fade-up -mt-6 max-w-3xl">
          <p className="font-display text-2xl font-light leading-snug text-forest sm:text-[2.1rem] sm:leading-[1.25]">
            {r.quote}
          </p>
        </blockquote>

        <div key={`${i}-meta`} className="animate-fade-up mt-8 flex flex-wrap items-center gap-4">
          <span className={cn("h-2.5 w-2.5 shrink-0 rounded-full", toneChip[r.tone])} />
          <p className="text-sm text-ink/60">{r.role}</p>
          <span className="ml-auto rounded-full bg-paper px-3 py-1 text-[10px] uppercase tracking-[0.16em] text-ink/45 ring-1 ring-forest/10">
            Paraphrased, with permission
          </span>
        </div>

        {/* controls */}
        <div className="mt-9 flex items-center gap-4 border-t border-forest/10 pt-6">
          <button
            onClick={() => go(i - 1)}
            aria-label="Previous note"
            className="flex h-10 w-10 items-center justify-center rounded-full ring-1 ring-forest/20 transition hover:bg-forest hover:text-paper"
          >
            <svg viewBox="0 0 24 24" className="h-4 w-4" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round"><path d="M15 6l-6 6 6 6" /></svg>
          </button>
          <button
            onClick={() => go(i + 1)}
            aria-label="Next note"
            className="flex h-10 w-10 items-center justify-center rounded-full ring-1 ring-forest/20 transition hover:bg-forest hover:text-paper"
          >
            <svg viewBox="0 0 24 24" className="h-4 w-4" fill="none" stroke="currentColor" strokeWidth={1.8} strokeLinecap="round" strokeLinejoin="round"><path d="M9 6l6 6-6 6" /></svg>
          </button>

          <div className="flex flex-1 gap-1.5">
            {clientNotes.map((_, n) => (
              <button
                key={n}
                onClick={() => go(n)}
                aria-label={`Go to note ${n + 1}`}
                className="group relative h-6 flex-1"
              >
                <span className="absolute inset-x-0 top-1/2 h-1 -translate-y-1/2 overflow-hidden rounded-full bg-forest/10">
                  <span
                    className={cn("block h-full rounded-full bg-moss transition-all", n < i ? "w-full" : n === i ? "" : "w-0")}
                    style={n === i ? { width: `${tick * 100}%` } : undefined}
                  />
                </span>
              </button>
            ))}
          </div>

          <span className="hidden shrink-0 font-display text-sm text-ink/50 sm:block">
            {String(i + 1).padStart(2, "0")} / {String(clientNotes.length).padStart(2, "0")}
          </span>
        </div>
      </div>
    </div>
  );
}

/* ---------- scattered postcard wall ---------- */
const rotations = ["-2.4deg", "1.8deg", "-1.2deg", "2.6deg", "-2deg", "1.4deg"];

function Postcard({ r, i }: { r: (typeof clientNotes)[number]; i: number }) {
  const [hover, setHover] = useState(false);
  return (
    <figure
      onMouseEnter={() => setHover(true)}
      onMouseLeave={() => setHover(false)}
      className="h-full rounded-2xl border border-forest/10 bg-paper p-6 transition-[transform,box-shadow] duration-500 will-change-transform"
      style={{
        transform: hover ? "rotate(0deg) translateY(-10px) scale(1.02)" : `rotate(${rotations[i]})`,
        boxShadow: hover ? "0 24px 48px -18px rgba(18,39,29,.35)" : "0 2px 8px -4px rgba(18,39,29,.18)",
      }}
    >
      <div className="flex items-center justify-between">
        <span className={cn("h-2 w-2 rounded-full", toneChip[r.tone])} />
        <span className="font-display text-xs text-ink/35">0{i + 1}</span>
      </div>
      <blockquote className="mt-4 text-[15px] leading-relaxed text-ink/80">
        {r.quote.length > 165 ? `${r.quote.slice(0, 165).trimEnd()}…` : r.quote}
      </blockquote>
      <figcaption className="mt-5 border-t border-forest/10 pt-4">
        <p className="truncate text-xs text-ink/55">{r.role}</p>
      </figcaption>
    </figure>
  );
}

function Wall() {
  const list = clientNotes.slice(0, 6);
  return (
    <div className="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
      {list.map((r, i) => (
        <Reveal key={r.role} delay={(i % 3) * 110}>
          <Postcard r={r} i={i} />
        </Reveal>
      ))}
    </div>
  );
}

/* horizontal snap rail of the remaining notes */
function Rail() {
  const rest = clientNotes.slice(4);
  return (
    <div className="-mx-6 mt-8 flex snap-x snap-mandatory gap-5 overflow-x-auto px-6 pb-4 [scrollbar-width:thin]">
      {rest.map((r, i) => (
        <figure
          key={r.role}
          className="group w-[19rem] shrink-0 snap-start rounded-2xl bg-forest p-6 text-paper transition duration-500 hover:-translate-y-1.5 hover:bg-forest-2 sm:w-[22rem]"
        >
          <div className="flex items-center justify-between">
            <span className={cn("h-2 w-2 rounded-full", toneChip[r.tone])} />
            <span className="font-display text-xs text-paper/35">0{i + 5}</span>
          </div>
          <blockquote className="mt-4 font-display text-lg font-light leading-snug">{r.quote}</blockquote>
          <figcaption className="mt-6 border-t border-paper/15 pt-4 text-xs text-paper/55">{r.role}</figcaption>
        </figure>
      ))}
      <div className="flex w-[19rem] shrink-0 snap-start items-center justify-center rounded-2xl border border-dashed border-forest/25 p-6 text-center sm:w-[22rem]">
        <p className="text-sm text-ink/60">
          Want the real thing?
          <button
            onClick={() => goHome("contact")}
            className="mt-2 block font-display text-base text-forest underline decoration-marigold decoration-2 underline-offset-4"
          >
            Ask for two references →
          </button>
        </p>
      </div>
    </div>
  );
}

export default function Testimonials() {
  const [tab, setTab] = useState<"rail" | "wall">("rail");

  return (
    <section id="reviews" className="grain relative scroll-mt-20 overflow-hidden py-24 sm:py-32">
      <Leaf className="absolute -left-10 top-1/3 h-64 rotate-[-30deg] text-sage/40 animate-sway" />

      <div className="relative mx-auto max-w-6xl px-6">
        <Reveal className="mb-12 flex flex-wrap items-end justify-between gap-8">
          <div>
            <Eyebrow>Client notes</Eyebrow>
            <h2 className="max-w-xl font-display text-4xl font-medium leading-[1.03] text-forest sm:text-6xl">
              What clients <em className="font-light italic text-moss">tell us</em>
            </h2>
          </div>

          <p className="max-w-xs text-sm leading-snug text-ink/60">
            Paraphrased themes from client conversations. We publish a name, business or number only
            when that client has approved it — and we'll gladly introduce you to two of them before
            you commit.
          </p>
        </Reveal>

        <Reveal>
          <Featured />
        </Reveal>

        <div className="mt-14 flex items-center justify-between gap-4">
          <p className="font-display text-2xl text-forest">More notes from the garden</p>
          <div className="hidden rounded-full bg-cream p-1 ring-1 ring-forest/10 sm:flex">
            {([
              ["rail", "Rail"],
              ["wall", "Wall"],
            ] as const).map(([t, label]) => (
              <button
                key={t}
                onClick={() => setTab(t)}
                className={cn(
                  "rounded-full px-4 py-1.5 text-sm capitalize transition",
                  tab === t ? "bg-forest text-paper" : "text-forest/70 hover:text-forest"
                )}
              >
                {label}
              </button>
            ))}
          </div>
        </div>

        <div>{tab === "wall" ? <Wall /> : <Rail />}</div>
      </div>
    </section>
  );
}
