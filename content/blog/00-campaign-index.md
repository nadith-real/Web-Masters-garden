# Meta Ad → Blog Landing Pages (9 posts)

Nine storytelling blogs, one for each ad creative in the Meta campaign. Every post picks up exactly where its ad stopped, keeps the curiosity promise, and ends on a real next step (free quote / WhatsApp / phone) — with no invented clients, testimonials, or results.

**Status:** all placeholders resolved. One thing remains yours to confirm: the promo end date (see §5).

---

## 1. The map: ad → blog → keyword

| # | Ad creative | Ad hook / CTA | Blog file | Canonical slug | Primary keyword |
|---|---|---|---|---|---|
| 1 | `post-01-hotel-bookings.png` | "My rooms were empty. Now we're fully booked?!" / SEE WHAT CHANGED → | `01-hotel-bookings.md` | `/blog/hotel-booking-path-fix` | hotel booking website |
| 2 | `post-02-hotel-leak.png` | "Guests find us… so why does nobody book?" / READ THE FULL STORY → | `02-hotel-leak.md` | `/blog/booking-journey-leak` | hotel booking conversion |
| 3 | `post-03-restaurant-found.png` | "We were invisible online. Now people are finding us?" / SEE WHAT CHANGED → | `03-restaurant-found.md` | `/blog/restaurant-found-online` | restaurant SEO |
| 4 | `post-04-cafe-weekdays.png` | "Our tables used to sit empty every weekday…" / THE FULL STORY → | `04-cafe-weekdays.md` | `/blog/cafe-weekday-slump` | cafe marketing ideas |
| 5 | `post-05-pub-tuesdays.png` | "Tuesday nights used to be dead. Not anymore." / READ THE FULL STORY → | `05-pub-tuesdays.md` | `/blog/pub-dead-tuesdays` | pub events page |
| 6 | `post-06-pub-buzz.png` | "How did this pub get everyone talking again!?" / THE FULL STORY → | `06-pub-buzz.md` | `/blog/pub-get-people-talking` | pub social media marketing |
| 7 | `post-07-webmasters-news-offer.png` | "Small businesses are getting pro websites for 60% less" / CLAIM 60% OFF → | `07-webmasters-news-offer.md` | `/blog/pro-websites-60-percent-less` | affordable professional website |
| 8 | `post-08-webmasters-brand-offer.png` | "60% OFF · Web Development Services" / GET A FREE QUOTE → | `08-webmasters-brand-offer.md` | `/blog/brand-starts-as-a-seed` | premium web design |
| 9 | `post-09-webmasters-painpoint.png` | "Is your website scaring customers away?" / FIX IT NOW → | `09-webmasters-painpoint.md` | `/blog/website-scaring-customers` | website redesign |

**Pages are real, static documents.** `npm run build:blog` renders each post from this folder into
`public/blog/<slug>/index.html` (trailing-slash canonical, BlogPosting + FAQPage JSON-LD, per-post
OG image). Vite copies `public/` into `dist/`, so the URLs the ads point at resolve without a
client-side router. Do not hand-edit the generated HTML in `public/blog/` — edit the markdown here
and rebuild.

**Ad → URL mapping is now built into each file.** Every post's frontmatter carries `destination_url` and `canonical`, so the Meta ad's destination, the page's own `<link rel="canonical">`, and the schema all point at the same URL. Read the value straight from frontmatter when you set up each ad — no copy-paste archaeology.

Point each ad at **its own slug**, never the homepage. A visitor who clicked "See what changed" and lands on a generic homepage feels the story break, and bounces.

---

## 2. The narrative logic

Each ad opens a curiosity gap. Each blog pays it off **early** (first 150 words) and then earns the rest of the read with substance.

| Blog | The gap the ad opens | The payoff the blog delivers |
|---|---|---|
| 1 | "He won't say what it is." | It was the *booking path*, not the demand: availability up top, one-screen booking, a WhatsApp exit, a lighter page. |
| 2 | "Can you guess where the leak was?" | A leak-hunt method, then the actual location: the date picker losing state + a rate that jumped at checkout. |
| 3 | "The owner's keeping it to himself." | Findability, not fame: map listing, a real menu page, the review loop, a reservation path. |
| 4 | "One online change fixed the slump." | A permanent "today" page + pre-order + WhatsApp list — a distribution fix, not a discount. |
| 5 | "One switch on its events page." | Events became *listings*, not announcements: tonight line, named weekly night, dated calendar, structured data. |
| 6 | "How did it get everyone talking?" | Word of mouth as a five-part loop, with the website as the step that stops the story dying. |
| 7 | "Others are quietly building." | What "pro" concretely means, what the 60% covers, and the free quote path. |
| 8 | "Every brand starts as a seed." | The four seasons: Seed → Sprout → Bloom → Harvest, matching the studio's real process. |
| 9 | "Is your site scaring people?" | Seven fear triggers, an eight-second test, and the cost of doing nothing. |

---

## 3. SEO fields at a glance

| # | SEO title (≤60 chars) | Meta description (≤155 chars) |
|---|---|---|
| 1 | Empty Hotel Rooms? The Real Fix Is Your Booking Path | The ad promised one quiet change that turned empty rooms into full weekends. Here's what it was, plus a 25-minute audit. |
| 2 | Guests Find You, Then Leave: Hunting the Silent Booking Leak | Traffic without bookings is a whisper. A step-by-step hunt for the leak in your hotel booking journey — and where it hides. |
| 3 | Invisible Online, Full on Fridays: How a Restaurant Gets Found | You can't taste a restaurant you can't find. Where a family restaurant goes missing online, and the four fixes that work. |
| 4 | The Weekday Slump: How a Café Fills Monday to Thursday | Quiet weekdays aren't fate, they're a distribution problem. The one online change that fills Mon–Thu without discounting weekends. |
| 5 | Dead Tuesdays: The One Switch That Fixed a Pub's Quietest Night | Every venue has a night it dreads. The events-page switch that turned a dead Tuesday into the night staff talk about. |
| 6 | How a Pub Gets Everyone Talking Again (It's a System) | Buzz isn't luck. The five-part system behind a pub locals started talking about within a week — and the website that keeps it going. |
| 7 | Pro Websites for 60% Less: The Businesses Building Quietly | While others postpone, some businesses are quietly building — for 60% less. What a professional site does, and how the offer works. |
| 8 | Every Great Brand Starts as a Seed — 60% Off to Plant Yours | An idea is a seed, not a brand. The four seasons of growing a digital garden, and how to plant yours for 60% less. |
| 9 | Is Your Website Scaring Customers Away? A First-Impression Audit | Your site is the first impression whether you designed it or not. Seven things that scare customers off, and how to fix them. |

These condensed versions are what belongs in `<title>` and `<meta name="description">`. The H1 in each file is the on-page headline, deliberately longer and more human.

Every post's frontmatter also carries `author`, `published`, `updated`, `read_time`, `og_image`, `canonical`, and `promo_ends`.

---

## 4. Internal linking

Already wired inside the posts:

- Hospitality hub: `01 → 02 → 05 → 06` and `03 → 04 → 05`
- Offer/trust hub: `07 → 08 → 09`
- Bridges: `07 ⇄ 09`, and `09 → 02` (proof the studio understands the hospitality mechanics)

Add a "Related reading" block to the template pulling the two trailing links from each post, plus one contextual link from the homepage to `/blog/pro-websites-60-percent-less`.

---

## 5. Canonical claims — one set, everywhere

The conflict is resolved in favour of the figures your own site publishes (`src/data.ts`), because that is the only set with a source you control:

| Claim | Approved wording | Where it appears |
|---|---|---|
| Projects delivered | **120+ projects** | Blog 07 |
| Experience | **8+ years** | Blog 07 |
| Satisfaction | **98% client satisfaction** (described as "a rate we track") | Blog 07 |
| Discount | **60% off web development services**, limited time, promo ends **31 December 2026** | All nine posts + all three ad creatives |
| Quote | **Free project quote**, fixed price, no obligation | All nine posts |
| Phone | **+94 70 100 9029** | All nine posts (live `tel:` links) |
| WhatsApp | **wa.me/94701009029** | All nine posts (live links) |

**Retired:** "160+ projects", "4.9★", and standalone "100/100 Lighthouse" as a *claim*. Lighthouse now appears only as a build **target** ("we aim for near-perfect scores"), which is defensible on any project, rather than as a scoreboard you have to keep proving.

**On the date:** `promo_ends: "2026-12-31"` sits in all nine frontmatter blocks and is stated in plain text inside all nine posts. If 31 December 2026 isn't the real date, change it in one sweep:

```bash
cd content/blog
sed -i 's/31 December 2026/31 January 2027/g; s/2026-12-31/2027-01-31/g' 0*.md
```

When the promo genuinely ends, strip the offer language rather than leaving a dead discount live. The bottom-of-post offer notes already instruct whoever edits next to do exactly that.

---

## 6. Ad copy to align (Meta primary text)

Your ad captions still carry the old figures. Swap these lines so the ad and the landing page tell the same story — a mismatch here is the fastest way to lose trust on arrival.

**Creative A (`post-07`) — long primary text**

- *Before:* "Webmasters Garden crafts premium, high-performance websites (100/100 Lighthouse scores, 160+ projects delivered)…"
- *After:* "Webmasters Garden crafts premium, high-performance websites — **120+ projects delivered over 8+ years** — and for a limited time, web development services are **60% OFF**."

**Creative B (`post-08`) — no changes needed.** It carries no statistics. Keep it that way.

**Creative C (`post-09`) — long primary text**

- *Before:* "Webmasters Garden rebuilds websites into fast, premium, trust-building machines (the kind that score 100/100 on Lighthouse)."
- *After:* "Webmasters Garden rebuilds websites into fast, premium, trust-building machines (**the kind that load in under two seconds on a phone**)."

**Also:** add the real end date anywhere the ad says "limited time" — Meta reviewers treat an open-ended urgency claim as a compliance risk. Minimum: "**60% OFF — promo ends 31 December 2026.**"

If you do have verifiable reviews, publish them on-site and add "4.9★ from [N] reviews" back into both the ads and Blog 07. Until then, leave it out.

---

## 7. Before publishing

- [x] Promo end date stated in all nine posts and in frontmatter (`31 December 2026`)
- [x] One canonical stat set; placeholder text removed from Blog 07
- [x] `destination_url` + `canonical` per post, matching the ad map above
- [x] Working `tel:` and `wa.me` links on every CTA
- [x] Author, publish date, updated date, reading time in frontmatter
- [x] `og_image` per post pointing at its matching ad creative
- [x] FAQ schema generated as real JSON (see §8)
- [ ] **Confirm 31 December 2026 is the true end date** (§5)
- [ ] **Upload the nine ad creatives to `/ads/`** so each `og_image` resolves: `https://webmasters.garden/ads/post-0X-....png`
- [ ] **Update the two ad captions in §6** before the campaign resumes
- [ ] Add the RSS/sitemap entries for the nine new slugs
- [ ] Keep the story note at the end of each post — it is what lets you tell a compelling story without inventing a client

---

## 8. Structured data

Machine-readable FAQ schema lives in `content/blog/schema/`, one file per post, named after its slug:

```
schema/hotel-booking-path-fix.json
schema/booking-journey-leak.json
schema/restaurant-found-online.json
schema/cafe-weekday-slump.json
schema/pub-dead-tuesdays.json
schema/pub-get-people-talking.json
schema/pro-websites-60-percent-less.json
schema/brand-starts-as-a-seed.json
schema/website-scaring-customers.json
```

Each contains a complete `FAQPage` with every question and answer from the post's FAQ block (5–6 items). Inject it as a `<script type="application/ld+json">` in the page head. It is real, validated JSON — not a template — so a build step can inline it directly.

Pair each with a `BlogPosting` block:

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "Empty Rooms, Full Weekends: What That One Quiet Change Actually Was",
  "image": "https://webmasters.garden/ads/post-01-hotel-bookings.png",
  "datePublished": "2026-12-10",
  "dateModified": "2026-12-10",
  "author": { "@type": "Organization", "name": "Webmasters Garden" },
  "publisher": { "@type": "Organization", "name": "Webmasters Garden" },
  "mainEntityOfPage": "https://webmasters.garden/blog/hotel-booking-path-fix/"
}
```

---

## 9. CTA paths used (all nine posts)

- **WhatsApp:** `https://wa.me/94701009029` — the low-friction path for hospitality owners
- **Phone:** `tel:+94701009029` — matches the campaign follow-up number
- **Free project quote** — the promise each ad's CTA button makes
- **60% off, limited time** — stated with a concrete end date, never as a guaranteed outcome

Every post ends with permission-not-to-buy phrasing ("we'll tell you honestly whether the website is the bottleneck"), because the ads sell curiosity, and curiosity converts badly under pressure.
