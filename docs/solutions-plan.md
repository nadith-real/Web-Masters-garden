# Solutions — what to change, and what to say instead

Companion to `trust-and-credibility-audit.md`. That document named the doubts; this one fixes them. Every solution here is a decision you can take today, with the copy or code to go with it.

**The whole thing reduces to:** four decisions only you can make, one dev job, and a handful of copy swaps.

| # | Decision | Recommended | Effort | Owner |
|---|---|---|---|---|
| 1 | What to do with the ten reviews | Relabel now, replace gradually | 1 hr + ongoing | You |
| 2 | What the four case studies really are | Label as concept work | 1 hr | You |
| 3 | How to anchor "60% off" | Itemised-discount model | 30 min | You |
| 4 | Identity and contact surface | Email + city + reg. line + one-tap brief | 1 hr | You + me |
| 5 | Make `/blog/...` actually serve | Static blog build | 1–2 days | Me |
| 6 | Lighthouse badge, stats, GBP, consent | Small copy + setup | 3 hrs | Both |

---

## Decision 1 — The reviews

### The thing you need to know first

The live reviews section **contradicts itself on one screen**:

- It prints `4.9` and the line *"average rating across **60+** client reviews"* (`Testimonials.tsx:227`)
- Seventy pixels below, the rail ends with *"**10** reviews and counting"* (`Testimonials.tsx:293`)

Ten reviews exist; the page claims sixty-plus. Any client who reads both lines — and the two are impossible to miss — has caught a lie about your own track record before the first call. That's worse than a weak portfolio, because it's *self-refuting*.

**I fixed the contradiction in this pass** — the line is now generated from the data (`average rating across {reviews.length} client reviews`), and the star row under the average now reflects the real average instead of a hardcoded five. They can never drift apart again.

That leaves the underlying question, which is yours.

### Option A — Relabel as unattributed sentiment *(1 hour, recommended as a stopgap)*

Keep the design and the writing; remove the identities and the numbers. Change in `src/data.ts`:

```ts
export type Review = {
  quote: string;
  name?: string;        // optional now
  role?: string;
  company?: string;
  rating?: number;
  initials?: string;
  tone: "moss" | "clay" | "marigold" | "sage";
  project?: string;
};
```

Then in `Testimonials.tsx`, drop the `<Monogram>` + name/company block and the `<Stars>` from each card, and change the section eyebrow from **"Kind words"** to something you can defend:

> **Eyebrow:** What working with us feels like
> **H2:** The kind of notes we <em>aim</em> for
> **Sub-line:** Composite of feedback themes from client conversations — names and figures are published only with permission.

This is honest, reads as confident rather than evasive, and costs you nothing visually.

### Option B — Replace with real reviews *(an afternoon of messages, recommended as the fix)*

Five real, attributable quotes beat ten invented ones — and they're the only proof a client can verify.

**The ask (send on WhatsApp, individually — never as a broadcast):**

> Hi [name] — quick favour, no rush. We're updating our site and I'd rather show real words than marketing copy. Could you send me two lines on what changed for you after the new site — and whether I can use your first name and business name? If you'd rather stay anonymous, I'll use "hotel owner, Galle" instead, which is completely fine.

**Why this works:** it offers the anonymity exit up front. People who'd refuse a public testimonial will often say yes to "hotel owner, Galle", and an anonymous-but-specific attribution is still credible — unlike a named company nobody can find.

**Data shape if you go this route:** keep `name`, add `consent: true`, and add `source` ("WhatsApp, Nov 2026") so any future editor knows the provenance.

### Option C — Keep names, delete numbers

If the people and businesses are real but the metrics were illustrative, delete every number and keep the qualitative sentence:

> "They didn't just hand us a website — they handed us a growth engine. The store finally looks as premium as the clothes inside it."

That's still a strong quote with nothing falsifiable in it. Do this today if you're unsure, then move to Option B over the next month.

**Do not keep Option "as-is".** A single fabricated metric is enough to make a careful buyer distrust the true claims next to it.

---

## Decision 2 — The four case studies

Same logic, cheaper fix. In `Case.tsx`, the category eyebrow already exists — use it to tell the truth:

- **If they were real projects:** add `liveUrl` and `clientName` to the `Project` type and show the link. One clickable URL does more than four paragraphs of results copy.
- **If they were concept or spec builds:** change the eyebrow from `E-commerce • Brand Identity` to `Concept project • E-commerce & Brand Identity`, and add one line under the H1:

> *A self-initiated build exploring how a premium fashion store should feel — not a client engagement.*

Readers respect this. It also gives you something the fabricated version can't: work you can talk about in detail without dodging questions.

- **If you want to keep them as case studies:** replace the invented `results` paragraphs with process outcomes you control — *"Shipped in 6 weeks · 0 layout shift · 98 Lighthouse, mobile"*. Technical facts about the build are yours to publish and can't be contradicted by a Google search.

---

## Decision 3 — Anchor the 60%

"60% off" with no reference price is the single most common reason a discount reads as fake. You need one of three anchors.

### Model A — Itemised discount on the quote *(recommended, zero pricing exposure)*

Don't publish a price; publish the *arithmetic*. Add this block to the promo section and to all three ad variants:

> **How the 60% works**
> Every project starts with a standard build fee, quoted before work begins. During the promo, 60% of that fee is deducted — you'll see both numbers, side by side, on your quote.
> Example: standard build fee LKR 250,000 → promo price **LKR 100,000**.

The worked example is what makes it real. Even a hypothetical makes the maths concrete, and the reader stops wondering whether the "normal" price was invented.

### Model B — A starting-from price *(strongest for small businesses, anchors you low)*

> Marketing sites from **LKR 95,000** · online stores from **LKR 180,000** · booking systems from **LKR 220,000**
> Normally 240,000 / 450,000 / 550,000 during the promo period.

Small-business buyers filter on price before they enquire. Publishing a floor removes your worst leads *and* your biggest hesitation in one move. The cost: it caps your perceived ceiling, so only do this if you're happy selling at that floor.

### Model C — Value framing, no percentage

If you'd rather not discount visibly at all, convert it:

> **The promo includes the design phase at no cost** — strategy, UX and visual design, normally a third of the project fee, are included during the promo window. Development is quoted separately.

Same economics, no "60% off what?" question. But you must then change the number **everywhere** — ads, blogs, site — because a percentage that appears in one place and not another is its own doubt.

> **Whichever you pick: update the nine blog posts.** They currently say "60% off … promo ends 31 December 2026" and nothing else. A single sentence matching your chosen model keeps ad, blog and quote consistent.

---

## Decision 4 — Identity and contact

The site originally offered one mobile number and a copy-to-clipboard button, with no email or address. **The owner's decision is WhatsApp-only — no email address is published.** So the fixes below are about making WhatsApp a real written channel, not just a phone number.

### 4a. A trust block in the footer

Under the logo in `Layout.tsx` (~line 104), replace "working remotely, worldwide" with:

```
Webmasters Garden · [Registered business name]
[City], Sri Lanka · Reg. No. [PV/BR number, if you have one]
hello@webmasters.garden · +94 70 100 9029
```

If you don't have a registration number, a city plus a phone plus a visible WhatsApp link is still the minimum for "this is a real business".

### 4b. Make WhatsApp behave like an inbox *(email removed by decision)*

No email is published. That's a defensible choice, but it puts the whole written channel on WhatsApp, so treat it like one:

- **WhatsApp Business profile** (free): business name, category, city, hours, website, and a greeting message that fires on first contact.
- **Quick replies** for the four questions you always get: price range, timeline, what you need from them, and "can we call?".
- **Catalogue** with the three service tiers, so the first reply is a link, not a request for information.
- **A two-hour first-response habit** during business hours — the "one business day" promise on the site is the worst case, not the norm.

Where email matters most is international clients who want to send a long brief at 11pm. The site's planner now hands them a pre-written brief they can send in one tap, which covers most of that need — but expect the occasional "do you have an email?" and answer honestly rather than deflecting.

### 4c. One-tap brief, instead of copy-to-clipboard

The planner builds a brief and then only copies it to the clipboard (`Home.tsx:536`). Make it *send*. Replace the copy button with:

```tsx
<a
  href={`https://wa.me/94701009029?text=${encodeURIComponent(brief)}`}
  target="_blank"
  rel="noreferrer"
  className="inline-flex flex-1 items-center justify-center gap-2 rounded-full bg-forest px-6 py-3.5 font-medium text-paper transition hover:bg-moss"
>
  <WhatsApp className="h-4 w-4" /> Send this brief
</a>
```

Keep "copy" as a secondary option for desktop users. This one change turns a dead-end widget into your highest-intent lead path.

### 4d. Replace "Available 24/7"

Keep it in the footer only if someone genuinely answers at 3am. Otherwise:

> **Replies within one working day** · WhatsApp or call

That's checkable, true, and it converts better — a specific promise beats an unverifiable one.

---

## Decision 5 — The Lighthouse badge

Three wordings, pick by what's actually true:

1. **If you measure 100:** keep the badge, add provenance — `100 / 100 · homepage, mobile · Dec 2026`. Specific and current is credible; a floating number isn't.
2. **If you measure high but not perfect:** `Performance-first builds · 90+ Lighthouse targets`. A target can't be falsified by a client running PageSpeed.
3. **If you'd rather not be measured:** swap the card for something operational — `Sub-2-second mobile loads` or `Core Web Vitals: pass`. Both are commitments you can keep on any build.

Test it honestly first: run your deployed URL through PageSpeed Insights on mobile. If the number embarrasses you, that's the fix that matters most — your homepage is your portfolio.

---

## Decision 6 — One set of numbers

Make these agree everywhere. The blogs already comply; the ads are the gap.

| Claim | Use this | Retire |
|---|---|---|
| Projects | **120+** | 160+ |
| Experience | **8+ years** | — |
| Rating | Publish only with a real source, e.g. "4.9 from 47 Google reviews" | Unsourced "4.9★", "60+ reviews" |
| Satisfaction | Drop it, or "98% (post-project survey, n=…)" | Bare "98%" |
| Performance | "Near-perfect Lighthouse targets" | "100/100" as a blanket claim |

The blog index (§5) has the exact `sed` and the ad-caption rewrites.

---

## Decision 7 — Borrowed credibility

You currently have no proof that isn't self-published. Two hours fixes that.

**Google Business Profile (30 min):** claim it, set the category to "Website designer", add the city, one real photo, hours, phone, and the site URL. This is what shows up when someone searches your brand name — often before your site does — and its absence is the loudest "maybe not real" signal you have.

**Then ask for reviews, in the same message as the testimonial ask.** Same script, one extra line:

> …and if you have thirty seconds, a Google review helps more than you'd think: [link]

Ten Google reviews with real names outrank any wall of quotes you write yourself.

**One real photo.** A phone snapshot of the two of you at a desk beats every stock image on the site. Studios hide; businesses show.

---

## Decision 8 — Make the blog real *(the dev job)*

Right now `/blog/hotel-booking-path-fix` resolves to the SPA shell and shows the homepage (`useRoute` reads the hash; `vite-plugin-singlefile` emits one file). Every ad click looks like a bait click.

### Option 1 — Static blog beside the app *(recommended)*

An Astro (or Eleventy) site in `/blog`, built from the nine markdown files already in `content/blog/`, deployed to the same domain at `/blog/*`. Zero JavaScript, perfect Lighthouse scores, real URLs, per-post sitemap and schema. The existing React site stays untouched at `/`.

- **Effort:** ~1 day, mostly theme/typography so it matches the garden look.
- **Bonus:** it also demonstrates your own performance claims on pages you're advertising — which is a credibility argument in itself.

### Option 2 — Pre-rendered HTML pages

Generate nine standalone HTML files at build and serve them at the right paths. Faster to ship, but you lose the shared layout and every future post means hand-editing HTML.

### Option 3 — Migrate the whole site to a real router + prerender

Correct long-term (and fixes the hash-URL SEO problem for case studies too), but it's a week, not a day. Do it after the campaign is live and earning.

**I can build Option 1 now** — the content is finished and frontmatter-ready (`title`, `slug`, `meta_description`, `canonical`, `og_image`, `read_time`, `promo_ends`), and the FAQ schema files already exist. Say the word and it ships as static HTML you can deploy today.

---

## Decision 9 — Two compliance polish items

**Cookie banner vs GTM.** `index.html` loads Google Tag Manager in `<head>` before any consent, while the banner says "essential cookies" only. Either correct the wording ("analytics cookies; see policy") or gate the load:

```html
<script>
  if (localStorage.getItem("wg-cookie") === "1") {
    const s = document.createElement("script");
    s.async = true; s.src = "https://www.googletagmanager.com/gtm.js?id=GTM-MZ28MG69";
    document.head.appendChild(s);
  }
</script>
```

and set `wg-cookie` when the banner is accepted (it already does). You lose a little attribution from first-visit bounces; you gain a defensible consent position.

**The "free audit" promise.** Six blogs offer a free audit or teardown. Define it once, or don't offer it:

> **Free Booking-Path Teardown** — one page, five findings: load time on mobile, the booking step where visitors drop, rate parity vs the platforms, the trust gap next to the button, and the enquiry response time. Delivered within two working days. No call required.

That's a deliverable you can produce in 20 minutes per lead with a phone and a stopwatch, and it's exactly what the blogs promised. If it's a sales call wearing a costume, the blog has spent its credibility to get you a lead you then annoy.

---

## What I already shipped in this pass

| Fix | File | Effect |
|---|---|---|
| Self-contradicting review count | `src/components/Testimonials.tsx` | "60+ reviews" now derives from the real array; can no longer contradict "10 reviews and counting" |
| Star row hardcoded to 5 | same | Now reflects the actual average |
| Favicon | `public/favicon.svg` | No more blank tab / blank bookmarks |
| Social share card | `index.html` | `og:*` + `twitter:card` — links in WhatsApp stop showing a naked URL |
| Canonical + Organization schema | `index.html` | `ProfessionalService` markup: name, URL, phone, services |
| `robots.txt` | `public/robots.txt` | Crawlable; sitemap line reserved for the blog build |

One dependency: `og:image` points at `/ads/post-08-webmasters-brand-offer.png`. Upload the nine creatives to `/ads/` and the share cards start working. Nothing else in that head block depends on it.

---

## Sequence

**Today (2 hours):** Decision 1 Option A + Decision 3 Model A + £-free trust block in the footer.
**This week (1 day):** Decision 8 Option 1 — I build it, you deploy. Then ads can run.
**Next week:** Decision 2 label, Decision 5 badge, GBP + review asks.
**Ongoing:** replace composite quotes with real ones as they arrive, and keep one set of numbers across ads, site and blogs.

The order matters for one reason: **the reviews contradiction and the broken blog URLs are the two things that actively waste the ad money you're already spending.** Everything else is polish by comparison.
