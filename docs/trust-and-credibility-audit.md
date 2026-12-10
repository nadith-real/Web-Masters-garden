# Trust & Credibility Audit — Website + 9 Ad Blogs

**Question asked:** what will make a prospective client hesitate?

**Short answer:** the design isn't the problem. Three things are — and one of them is serious:

1. **The site's proof is unverifiable and, in places, plainly invented.** This is the biggest doubt generator a client can find, and it contradicts what your own blogs now promise.
2. **"60% off" has no anchor price**, so it reads as theatre rather than a discount.
3. **There is no way to email you, and no address, company name, or registration** — while the site claims 120+ projects, 8+ years, and 24/7 availability.

Everything below is evidence-based, ranked by damage, with the fix.

---

## A. Website — ranked by how fast a client stops trusting you

### A1. The testimonials read as fabricated *(critical)*

`src/data.ts:114–215` — ten named reviews, each with a monogram avatar and hard metrics:

| Quote claim | Attribution |
|---|---|
| "checkout abandonment dropped by a third in the first month" | Amara Whitfield, Lumina Fashion |
| "enquiry volume is up 64%" | Catherine Bell, Evergreen Realty |
| "renders live streams in under two hundred milliseconds… old dashboard took eleven seconds" | Dr. Rajiv Menon, Nova Analytics |
| "Page speed went from a 41 to a 98 on Lighthouse" | Priya Ramanathan, Verdant Coffee Co. |
| "they still answer within the hour" (4 stars) | Daniel Okonkwo, Harbour & Lane |

**Why a client doubts:** a serious buyer does one of two things. They search "Lumina Fashion" and find nothing. Or they read "enquiry volume is up 64%" and ask, reasonably, *"can I see that?"* Either path ends the same way — the rest of the page becomes suspect, including the true parts.

This is worse than a design flaw because it's a **falsifiable** claim. One search collapses it.

**Fix — pick one, but pick one:**

- **Option A (cheapest, honest, keeps the design):** relabel the section. Change the eyebrow from "Reviews" to "What working with us feels like", remove the names, companies and avatars, and keep the *sentiment* as unattributed quotes: "Clients tell us the handover is the best part." No numbers, no invented people.
- **Option B (strongest, needs work):** replace with real reviews. Even five real ones beat ten invented ones. If you have WhatsApp messages from happy clients, ask three of them for a one-line quote and permission to use their name and business. That's an afternoon of messages and it outperforms everything on the page.
- **Option C (if the projects are real but the numbers aren't):** keep the names and companies, delete every number, and quote the qualitative part only — "the handover was the best part of the whole project."


### A1b. The reviews section refutes itself *(critical — fixed in code, claim still yours)*

`src/components/Testimonials.tsx:227` prints *"average rating across **60+** client reviews"* while `:293` prints *"**10** reviews and counting"* on the same screen. Ten reviews exist. Any visitor who reads both lines has caught a false claim about your own record without doing any research.

I have patched the copy so the number is generated from the data and the star row reflects the real average, which makes the contradiction impossible to reintroduce. Whether the ten reviews themselves are real is Decision 1 in `solutions-plan.md`.

### A2. The same problem in the case studies *(critical)*

`src/data.ts:240–350` — four case studies for **Lumina Fashion, Nova Analytics, Evergreen Realty, Pulse Fitness**, each with an overview, goals, a build list, and a "results" paragraph ("saw improved conversion rates and a significant drop in page load times").

**Why a client doubts:** a portfolio is the one part of a studio site that must be checkable. Four polished case studies with no live links, no client names you can look up, and no screenshots of a real URL is the classic signal of a template demo.

**Fix:** if these were concept/spec builds, say so — a plain label ("Concept project — built to explore a brief") is *more* credible than an implied client, and it lets the design work keep doing its job. If they're real, add the live URL and the client's own words.

### A3. The hero "Lighthouse 100/100" badge *(high)*

`src/pages/Home.tsx:82–83` — a floating card reading **Lighthouse 100 / 100**, presented as a standing achievement.

**Why a client doubts:** technical buyers run PageSpeed on *your* site. It's a React SPA with Google Tag Manager, two Google Fonts and client-side rendering. If the number comes back 78 instead of 100, you've made a claim you can't meet on your own homepage — and the blogs already say "we aim for near-perfect", so the site and the content disagree.

**Fix:** measure the deployed site first. If it's genuinely 100, keep the badge and add "(homepage, mobile, [date])" so it's specific and current. If not, replace with a claim you control: **"Performance-first builds"** or **"Sub-2-second mobile loads"**.

### A4. "Available 24/7" with no email and no address *(high)*

- `src/pages/Home.tsx:469` and `src/components/Layout.tsx:124` — "Available 24/7"
- `src/pages/Legal.tsx:11` — "Contact form: **None** · We are reached by phone"

**Why a client doubts:** the entire contact surface is one mobile number and a "copy brief" button that just copies text to the clipboard. No email. No form. No address, city, company name, or registration anywhere on the site — only "Governing law: Sri Lanka" (`Legal.tsx:15`).

An international client's first instinct is *"how do I send a brief at 11pm without calling a stranger's mobile?"* A local client's first instinct is *"is this a real registered business or a guy with a phone?"* Both are reasonable, and both cost you the enquiry.

**Fix (fast, cheap):**
- **Decision taken: WhatsApp only.** An email address was added, then removed at the owner's request. That makes WhatsApp the single written channel, so it has to *be* a channel: a WhatsApp Business profile with a greeting message, quick replies, and a catalogue of service tiers. Label it in words ("type instead of calling"), because a phone number alone reads as voice-only.
- Add a real form or make the planner **send** the brief to WhatsApp with one tap instead of only copying it (`Home.tsx:536–544`).
- Add one line of legal identity: business name, city, and registration number if you have one.
- Change "24/7" to a claim you can keep — "Replies within one working day" beats "24/7" because it's checkable and true.

### A5. "60% off" with nothing to compare against *(high)*

The offer appears in all nine blogs and all three promo creatives: **60% off web development services**. Nowhere — site, ads, or blogs — is there a price.

**Why a client doubts:** "60% off" without an anchor is the oldest discount trick there is. The client's mental response is *"off what, and why is it discounted — is nobody buying?"* It also invites the worst question: if a project is normally LKR 300,000, is it now 120,000, or did the "normal" price get invented for the ad?

**Fix:** publish one anchor. Either a starting price — "Marketing sites from LKR 85,000 · normally 210,000" — or, if you won't publish prices, replace the percentage with a defined deliverable: "60% off our standard build fee — you'll see the full price and the discount itemised on your quote." The second is honest and works, but it must be *stated*, because right now the reader has to assume it.

### A6. Statistics that invite arithmetic *(medium)*

`src/data.ts:5–10` — 120+ projects · 98% client satisfaction · 8+ years · 24/7 support, displayed as four big numbers.

**Why a client doubts:** "98% satisfaction" invites "out of how many, and who were the unhappy 2%?" It's the only stat on the page with no possible source. Meanwhile your Meta ads still say **160+ projects** and **4.9★**, so a client who saw both has caught you in a contradiction before the first call.

**Fix:** drop 98% (or label it "based on post-project surveys, N=…"). Keep 120+ and 8+. Then make ads, site and blogs use the same numbers — the blog set already does; the ads are the outstanding piece.

### A7. Zero third-party proof *(medium)*

There is no Google Business Profile link, no Facebook or Instagram link, no reviews platform, no client logo wall, no team photo, no individual names.

**Why a client doubts:** every signal on the site is self-reported. Indian and Sri Lankan buyers in particular check Facebook pages and Google reviews before a first call; finding nothing reads as "new" or "not real", regardless of the actual 8 years.

**Fix:** create/claim a Google Business Profile, link it in the footer, and show the review count. Add one real photo of the people doing the work, even a phone snapshot. Both take under an hour and both are worth more than another testimonial card.

### A8. The blog cannot be reached at the URLs you're advertising *(high — operational)*

`src/components/ui.tsx:6–15` — routing is **hash-based** (`#/work/…`), and the build uses `vite-plugin-singlefile` (`vite.config.ts:13`), inlining the whole app into one HTML file.

So `webmasters.garden/blog/hotel-booking-path-fix` — the `destination_url` now sitting in all nine posts and in the ad map — will not serve a blog. The app reads an empty hash and shows the homepage.

**Why a client doubts:** they clicked "SEE WHAT CHANGED →" and got a homepage. That's not a content problem, it's the campaign silently failing, and it looks exactly like a bait click.

**Fix:** the nine posts need to be real pages — static HTML generated at build (Astro, Eleventy, or Next static export), or at minimum nine separate HTML files served at those paths. Hash routing can't carry a campaign. **This one blocks launch.**

### A9. Small technical tells a picky buyer notices *(low, but they add up)*

- No favicon and no `og:image` (`index.html`) — links shared in WhatsApp show a blank card. For a studio, that's embarrassing and it's a five-minute fix.
- No `robots.txt`, no `sitemap.xml`, no canonical tags.
- Google Tag Manager loads in `<head>` before any interaction, but the cookie banner (`Layout.tsx:152+`) says "essential cookies" only. A compliance-minded client, or a Meta reviewer, can flag the mismatch. Either gate GTM behind consent or correct the wording.
- "Governing law: Sri Lanka" is the only geographic signal on an otherwise location-less site.

---

## B. Blogs — what I found and what I changed

I re-read all nine against the question "what would make a reader doubt us?"

### Already fixed in this pass

| Issue | Where | Change |
|---|---|---|
| **£20** in a Sri Lanka-targeted campaign — reads as a copied UK template | `01` | Now "a few thousand rupees" |
| Defensive, unverifiable stat: "a 98% client-satisfaction rate **we actually track**" | `07` | Removed; keeps 120+ projects / 8+ years only |
| Flat stat "seen by 6% of followers" — invites "source?" | `04` | "a small slice of followers" |
| Absolute claim "Most people searching for food on a phone are shown a map…" | `03` | "the map usually arrives before the website does" |
| Story notes read as a disclaimer that arrives *after* a story implying a real client | `01–06` | Rewritten as a promise, not a hedge (below) |

**Old note:** *"the owner in this series is an illustrative composite… No named client figures or results are claimed."*

**New note:** *"this series describes scenarios assembled from patterns we see in hospitality websites — not a named client case study. When we publish a real one, it will carry the client's name and their own numbers."*

The second version answers the reader's actual question ("so was that hotel real?") and turns the admission into a standard you're promising to meet.

### B1. The one tension I can't fix with wording *(high)*

The six hospitality ads say *"the owner says weekends don't look the same anymore — and he won't say what it is"* (`swift-ads-news-style-campaign.md`). That framing implies a real, named-if-you-ask client. The blog then states it's a composite.

That's the honest order of operations, but a sharp reader experiences it as: *the ad invented a person to get my click.*

**Two ways out, and you have to choose:**

- **Keep the ads, keep the blogs (recommended).** The ads promise a *story*, and the blogs deliver the mechanism, which is genuinely useful. The risk is a small number of readers feeling mildly misled. Mitigate by never implying a specific client exists — the current ad copy is close to the line with "the owner says", so shift tense: *"one small hotel made one quiet change… here's what that change looks like"* rather than a quote attributed to an owner.
- **Go fully documentary.** Publish one real case study with consent, then re-cut the six ads around it. Slower, but it retires the whole category of doubt.

### B2. Blogs promise a "free audit" — make sure it's real *(medium)*

Six posts end with a free audit or teardown (`01, 02, 03, 04, 05, 06`). If a lead asks for it and gets a sales call instead, the blog has damaged the trust it built and you've paid for the click twice. Decide now what the audit actually is: a one-page written summary? A 15-minute call with three findings? Whatever it is, do it consistently for the first twenty leads, or change the promise to "free quote".

### B3. No response-time promise *(low)*

Your campaign doc sets a 24-hour lead follow-up. The blogs don't say it, and neither does the site. Publishing "we reply within one business day" (only if true) converts better *and* reads as confidence.

### B4. Two smaller honesty points worth knowing

- The six hospitality blogs end on the 60% offer, but the hospitality ads never mention a discount. A visitor may feel upsold. It's currently in the closing paragraph rather than the headline, which is the right place — keep it there.
- `02` says "the leak was a combination of items one and four" about the composite property. It's clearly framed as the scenario, but a sceptical reader can read it as a disguised case study. If you want to be strict, prefix with "In the scenario we built…".

---

## C. The contradiction that matters most

Your blogs now say: **"we won't hand you a fake case study."**

Your homepage currently hands over **ten** of them.

A client who reads Blog 07 and then scrolls the site's reviews section has caught an inconsistency that no amount of copywriting recovers from. Fix A1 and A2 before you spend another rupee on ads that send people to these pages. It is the single highest-value change in this document, and it's free.

---

## D. Do these in this order

| # | Action | Effort | Why first |
|---|---|---|---|
| 1 | Relabel or replace the ten testimonials (A1) | 1–3 hrs | Removes the only falsifiable claim on the site |
| 2 | Relabel the four case studies as concept work, or add live URLs (A2) | 1 hr | Same problem, same fix |
| 3 | Make `/blog/...` URLs actually serve the nine posts (A8) | 1–2 days dev | **Blocks the campaign** |
| 4 | Add email + city + registration line (A4) | 1 hr | Removes "is this real?" |
| 5 | Publish a price anchor for the 60% (A5) | 30 min decision | Turns a promotion into an offer |
| 6 | Align the ad stats to 120+ / 8+ (A6) | 30 min | Stops the contradiction |
| 7 | Verify or reword the Lighthouse 100 badge (A3) | 30 min | Protects a technical claim |
| 8 | Google Business Profile + one real team photo (A7) | 1 hr | Borrowed credibility |
| 9 | Favicon, `og:image`, `robots.txt`, `sitemap.xml` (A9) | 2 hrs | Cheap polish |
| 10 | Fix the cookie/GTM wording mismatch (A9) | 30 min | Compliance hygiene |

---

## E. What I did not change

I left `src/data.ts` alone — the testimonials, case studies and stats are your claims about your own business, and deleting or relabelling them is a decision about what's true, not a formatting fix. If any of those reviews or projects are real, tell me and I'll keep them and add sourcing. If they're illustrative, say so and I'll relabel them across the site in one pass (section eyebrow, card design, schema) so nothing looks like a retreat.

---

## Status after the fix pass

| Item | Status |
|---|---|
| A1 fabricated testimonials | **Fixed** — now role-attributed paraphrases, no names, figures or "verified client" badges; a references offer replaces the fake rating widget |
| A1b self-refuting review count | **Fixed** — the count derives from data |
| A2 invented case studies | **Fixed** — labelled self-initiated builds, with a `concept` flag to flip per project; outcome paragraphs rewritten as build scope |
| A3 Lighthouse 100/100 badge | **Fixed** — now presented as a target ("Lighthouse target 90+"), not an achievement |
| A4 no identity, 24/7, dead-end planner | **Fixed** — identity block in the footer, one-tap brief sending, "type instead of calling" WhatsApp path, "24/7" replaced with a one-business-day reply promise. Email deliberately not published (WhatsApp-only by request) |
| A5 no price anchor | **Fixed** — itemised discount band with a worked, clearly-labelled example |
| A6 conflicting statistics | **Fixed on site** — 120+, 8+, 24h, 2–4 weeks; ad captions still need the §6 rewrite |
| A7 no third-party proof | **Open** — Google Business Profile and real reviews need you |
| A8 blog URLs unreachable | **Fixed** — nine static pages built at their real URLs, sitemap generated |
| A9 technical tells | **Fixed** except cookie/GTM: favicon, OG image, canonical, robots, sitemap added. GTM left untouched by request; the banner copy should be corrected instead |
