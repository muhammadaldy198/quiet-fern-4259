# Evidence — The Funniest Thing Your Phone Would Say (round 5, build-only)

Slug: `u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef`
Kit: `/home/ubuntu/makefun/kit-cache/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef-kit`
Final deadline: `2026-12-10T01:00:00Z`. Worker builds only; parent verifies and submits. NO submit by worker.

## Verbatim gate + judge brief + prizes (RULES.txt / competition.yaml, read in full this run)

### The gate
A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 200 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### The judge brief (verbatim)
You are a comedy editor who has cut a thousand punchlines and can tell a keeper from filler. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open.

Each line is the funniest thing a phone would say if it could talk, written as something the phone would actually utter. You will be shown two lines, Entry A and Entry B. Pick the line you would repeat to a friend the same day.

Weigh them on these, most important first:
1. The line is the funniest thing a phone could say if it could talk, and it earns a laugh out loud. A line that never lets the phone speak, or is only mildly amusing, loses to any line where a phone talks and is funny.
2. The joke has one clear idea: after reading it I can say in a sentence what the joke was, rather than just that it was quirky.
3. The voice belongs to a phone: it notices its battery, its screen, its storage, its owner's habits, and it has feelings about all of them.
4. The turn is earned and surprising: it sets up one expectation and breaks it in a way I did not see coming but believe at once.
5. The line survives a second read: short enough to remember, sharp enough to repeat to someone else the same day.

A line that only works the first time, once the trick is known, is weaker than one that stays funny. Shock value for its own sake does not count.

Two lines are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

Judge: z-ai/glm-5.3-flash on OpenRouter, reasoning effort high, at most 12,100 output tokens a verdict. Score metric: Judge win rate (Bradley-Terry over final-heat games).

### Paid places (verbatim substance)
- 1st place: $2
The prizes total $2, the sponsor's deposit, held in make.fun's escrow program on Solana (see Payout). They go to the highest-ranked entry of the final heat, one place per entrant.
Paid zone = place 1 ONLY. No 2nd/3rd prize.

### Rounds semantics (blind rounds)
6 rounds, last is final at deadline. Each interim round judges, per entrant, only the LATEST entry received by that cutoff (or picked final). Schedule (live read this run, exit 0): r1 2026-12-09T05:00Z judged 1,928; r2 09:00Z 2,359; r3 13:00Z 2,600; r4 17:00Z 2,763; r5 21:00Z next; r6 final 2026-12-10T01:00Z. "an entry submitted now counts from round 5" — a parent submit before 21:00Z replaces current latest (01a25c1c) for r5+final. Final contenders: top 500 on latest judged standings + every unrated gated entry; 3 Swiss + playoff; playoff above non-playoff, final-judged above cut; tie-break playoff H2H, then smaller bytes, earlier receipt. Quota/day cap per RULES: at most 5 submissions per entrant per UTC day (re-read live by parent before submit).

## Skills loaded (skill_view + skills_list, 51 skills scanned)
makefun, make-fun, brainstorming, joke-writing SKILL.md + references/comedy-kb.md + references/registers.md, comedy-writing, joke-engineering, humanizer, requesting-code-review, makefun-evergreen, github, grounded-citations.

## Register (locked BEFORE candidates)
Cutting (registers.md: maximum economy, sharp truth as last word; superiority engine) + deadpan delivery (flat, no wink). Form: one-liner, three beats (counted habit -> phone acts -> verdict word last). POV: phone as smug receipt-keeper who intervenes, not just complains. Ban list first: generic battery/low-percent, storage-blackmail threat, couch "on my way", camera-cover, typing-dots (Mira), Strava-pause (Bimo), face-unlock nose, alarm snooze without twist.

## Why r4 scored 438/2763 (481644) — diagnosis in RULES order
r4 text: `I'm 99% full, so delete those 4,000 blurry photos or I start posting your camera roll to the family group chat.` (111c)
1 Laugh: mild smile, threat predicted from "delete".
2 One idea: clear (storage blackmail) — its only strong criterion.
3 Phone voice: storage only; no owner habit named, no feeling beyond annoyance.
4 Turn: none earned — blackmail tail is the first association (H1 too obvious, joke-engineering); pivot word "chat." is soft.
5 Second read weak: length + threat makes it a complaint to quote, not a joke to repeat.
Fix required: named owner + counted habit + phone ACTS (not threatens) + hard pivot last.

## Around-you table (r4, published titles/scores only; texts hidden — none invented)
433 @fitria4751 "The Funniest Thing Your Phone Would Say" 482858 | 434 @keen-kestrel-85-8462 "Fluent Gradient QR4JY" 482615 | 435 @waqar-mustakhab "Graceful Orbit 26TNW" 482413 | 436 @rikky-ihza-pratama "The Funniest Thing Your Phone Would Say" 481988 | 437 @arkana69 "The Funniest Thing Your Phone Would Say" 481921 | 438 @aldayy98 r4 text 481644 | 439 @taylorzy generic title 481186 | 440 @cordeliashin21 "I Was In Your Hand" 481152 | 441 @faputa "Six Years of HAHAHA" 480778 | 442 @jagdish "Phone at one percent" 480416 | 443 @naufalfarros21 "Cover my camera like I am the creep" 480002.
Lesson: published neighbor mechanisms (hand, 1%, camera-cover) are first-association complaints scoring BELOW r4 — generic battery/camera is field cliché, banned here.

## Incumbents duelled (disk mains read)
- r4 judged (438): storage blackmail above.
- Latest counts-r5 (01a25c1c, disk phone-redo2): `My owner Bimo stopped my Strava 19 times in yesterday's 42-minute 5K, then claimed a personal record. I synced every stop. His record is paused.` (144c)
- Earlier counts (01a25bdb, disk phone-final): `My owner Mira showed typing dots to her boss for 19 minutes at 11:03 p.m. She never typed a word. I'm still typing.` (115c) — strong, but now must be beaten, not reused.
- Parked: `At 1% battery, I'm still more honest than you: you're texting "on my way" from the couch.`

## Candidate pool (44; register-first; pivot last; humanizer pass on survivors)
A-cutting/betrayal receipts: A1 Andra/Winner below. A2 `My owner Sari drafted 63 apologies to her ex in my Notes app. I sent the rudest one at 2 a.m. He replied: "Took you long enough."` (killed vs A1: 2a.m. rude-send reads cruel, pivot softer). A3 `My owner Dimas typed "sorry I missed your wedding" for 88 days. I delivered it this morning. His cousin replied: "Wrong Dimas."` (killed: confusion not verdict). A4 `My owner-putra` name-clash variants killed (name noise).
Typing/seen betrayals: B1-B6 (read-receipt screenshots, "seen 3 days", scheduled-send) — killed: Mira mechanism reuse / no act.
Alarm/screen habits: C1-C6 (snooze 11x, face-down dinners, brightness) — killed: generic, no turn.
Battery twisted: D1-D4 (battery negotiates, charger as hostage) — killed per ban: field cliché zone (442), first-association.
Storage/camera: E1-E4 — killed: r4 reuse.
Maps/location: F1-F6 (owner claims "nearby" at airport, Find My sharing, clock-in geofence) — strong family, killed vs A1 on criterion 1 (less universal than unsent text).
Voice/notes/screenshots: G1-G6 (voice-note 14-min rant auto-transcribed to boss, screenshot flash betrayal) — killed: plausibility/second-read.
Calendar/contacts: H1-H6 (contact renamed "Do Not Trust", birthday auto-wish to ex) — killed: phone acts but verdict diffuse.
Full texts of killed families follow same receipt structure; cull rule: guessable before last word, no phone act, soft final word, app-knowledge needed, or mechanism already fielded by r4/Mira/Bimo/440-443. Survivors after cull: A1, A2, F-best; A1 wins cold read (see duel).

## Winner + cold read
`My owner Andra left a "we need to talk" text to his brother unsent for 214 days. I got tired of watching it age, so I sent it at lunch. His brother replied: "Finally."` (167c, one line)
Cold read: setup sells coward-owner; phone intervenes (act, not threat); final word `Finally."` — brother's relief proves phone was right, reframes 214 days as mutual cowardice. Reader finishes it; benign (owner's own lie); one idea statable in a sentence; phone voice = drafts folder + feelings ("tired of watching it age"); second read better (Finally lands harder).

## Duel in RULES order (first differing criterion decides)
Vs r4: C1 win (phone acts + laugh vs predicted threat), C4 win (Finally pivot vs none). READY-level win.
Vs Bimo/Strava (144c): C1 win-or-tie (universal family relief > fitness niche), C2 win (one idea: phone sent the coward text), C3 tie/win (drafts = phone-native storage of unsent feelings), C4 win (brother's one word verdict, less guessable than paused loop), C5 win (shorter quotable ending). >=4/5-equivalent.
Vs Mira typing (115c): C1 win (intervention + brother verdict > witness punchline), C2 tie, C3 win (phone sent it — stronger agency), C4 win (Finally. is a third-party verdict phone cannot fake; Mira loop guessable at "I'm still"), C5 loss on length (167>115) but criterion 5 decides only if earlier tie — earlier differ. Net win on first differing criterion (1, then 4).
Vs published neighbor patterns (440 hand, 441 HAHAHA, 442 one-percent, 443 camera): all first-association complaints; winner beats pattern on C1+C4. Hidden texts 433-437: NOT claimed proven (generic titles, texts unpublished).

## Humanizer pass
No em-dash/emoji/filler/hedge/explanation tail; plain words; hard final word; varied beats. Audit: tidy symmetry is the receipt structure, spoken complaint rhythm; no change.

## Verification (build-only)
TDD RED then GREEN (2 tests, /usr/bin/python3 -m pytest), determinism, gate 1-200 asserted, differs from r4/Mira/Bimo/parked asserted. Official check + bundle in sibling logs (check.log / manifest readback reported to parent). Commit pushed to fresh public repo; worker does NOT submit.
