# Working on noxio-content

This repository produces Noxio's Reels. Read README.md for the layout. Rules for any session that adds content:

## Only advertise what works today

Noxio (noxio.pl) turns comments under Facebook live streams, videos and sale posts into an order list. Safe to show:
- orders are recognized from comments **after** the stream ends (processing is not real-time);
- AI understands orders written in natural language, without product codes, with typos, emoji and in different
  languages (codes are optional, they improve accuracy) — show it on real-looking comments, don't just claim it;
- two ways in: paste a link to the video, without logging in through Facebook (slower), **or** connect the Facebook
  business page once and pick videos from a list (faster); works with finished lives, regular videos and sale posts;
- before a scan the seller can set expected codes, colours and sizes and ignore comments from the seller and admins;
- orders grouped by buyer, search and manual edits, a check of unclear orders, several lives **and posts** merged into one
  list (Maxim, 2026-11-27: posts and lives can be merged together);
- warehouse (Maxim, 2026-11-27): stock and availability; a buyer's order by comment under a live or a post deducts the
  item from stock; out of stock or an unknown code → the order goes to the reserve; a bot replies under the comment —
  "order accepted" when in stock, or a warning that the item is in the reserve;
- one-click Excel (XLSX) export;
- order confirmation to buyers in Messenger when the page is connected (Facebook allows one reply per comment within 7 days);
- interface in English, Polish, Latvian and Russian;
- trial: 14 days free, up to 3 streams, no card. Plans (confirmed on noxio.pl 2026-10-15): week 89,99 zł / 7 days,
  month 219,99 zł, year 1999,99 zł (166,67 zł/month, save 24%); fixed price, no percentage of sales.

Never present these as available (except the warehouse bot replies above, Maxim 2026-11-27): real-time scanning, Instagram or TikTok
integration, payments, courier labels, invoices, a buyer app, CRM integrations (the warehouse works since 2026-11-27).
If a roadmap item must be mentioned, label it clearly as planned ("тестируем / wkrótce / скоро").
Never use invented numbers (only real results with the seller's permission), competitor names, logos or screenshots
(say "other systems" / "systems that take a percentage"), fake customers or testimonials. Buyer names on screen are
test data. Brand: emerald #11B981, teal #0098B7, Inter, plenty of white; don't borrow other brands' palettes.

## Content concepts (use these angles)

- **K1 "Send us a link — get your orders"** (main): the seller sends a link to their last live in Messenger, Noxio replies
  with the order list in Excel, free. Maxim answers these messages himself, so this offer is allowed. Scene `sendlink`,
  CTA "write to us in Messenger"; caption says how to send the link.
- **K2 "Wall of codes vs live comments"**: a sales post full of "kod 612 biały 75E…" lines and rules like "1 kolor =
  1 komentarz" → real-looking comments with typos and emoji → a clean order table. Scenes `codes` → `solution` → `ai`.
- **K3 "Fixed price, no percentage"**: "Ile oddajesz z każdej sprzedaży?" — example 20 000 zł × 3% = 600 zł vs Noxio
  219,99 zł/month, plus the weekly plan 89,99 zł; mark it as an example calculation. Scene `price`. PL/RU only.
- **K4 "Buyers write in different languages"** (LV, RU): mixed LV/RU/PL comments with typos and emoji → one order list.
- **K5 "The live is over, the work begins"**, **K6 "Buyers get the confirmation in Messenger"** (page connected).
- Feature angles with their own scenes: `setup` (expected codes / colours / sizes before the scan, the seller's own comments
  skipped), `group` (one buyer's comments → one order), `review` (an unclear comment flagged for a check and fixed by hand),
  `merge` (several lives and posts → one list), `excel` (one-click XLSX export).
Show "without codes" on comments instead of just claiming it. Every ad ends with the logo and the offer
"14 days free, up to 3 streams, no card" (warm-ups end with the follow card instead). Everything readable must stay inside y 330–1440 of the 1920 frame:
Facebook and Instagram show Reels in the feed cropped to 4:5 (y 285–1635) and the Reels player covers the bottom
quarter with the caption. The template scales every scene into that band (`SAFE` in template.js) and
`render.mjs preview` flags anything outside it — never move text closer to the edges.

## Every video is one of a kind (Maxim's rule)

Each Reel must be unrepeatable — across all languages, not just within one. Before rendering anything new:
- give it its own `angle` (the idea, e.g. `excel-export`, `grouped-by-buyer`; see `plan.json` and the episode files for
  the ones taken) — the same angle may come back only 14+ days later, and then with everything else different;
- its own product set in `data` (`feed`, `table`, `ai`, `chat`, and `group`/`review`/`merge`/`setup` when used): never the
  language defaults or a shared `niche` that another live episode already shows — those are translations of each other;
- its own cover photo or clip (never a photo, photo series or clip another episode used — check `assets/photos/CREDITS.md`
  and `assets/clips.md`),
  cover headline, scene order, heads for every scene and `cta` tag; never translate another episode's text;
- run `node scripts/check_unique.mjs` — it must report 0 errors. Fix its warnings for scheduled episodes too (same music
  variant → pin `"music": {"bpm", "transpose", "prog", "hats16"}`; spares that clash get changed before they are used).

## Warm-up series (Reels tab only)

Besides the ads above, two short warm-up Reels go out every day to keep the account visible and win followers
(Maxim's decision, 2026-10-16). They are not ads: useful or funny content for people who sell on lives, ending with a
follow card instead of the offer.
- Files `episodes/wNN.json` with `"series": "warmup"`; scenes `wtitle` → one of `wtips` (tips, or `"style": "x"` for
  mistakes), `wquiz` (question with A–D answers for the comments), `wpov` (POV joke over a comment feed), `wmyth`
  (myth or truth) → `follow`. Rotate the five formats per language and alternate light/dark.
- Slots (Europe/Warsaw): 08:00 and 19:30 every day — Mon LV/PL, Tue RU/PL, Wed RU/EN, Thu LV/RU, Fri PL/RU,
  Sat LV/EN, Sun RU/PL.
- Every warm-up has its own topic (`angle` starting with `warm-`), title emoji (never reused), headline and lines;
  general advice only — no invented numbers, nothing from the never-list; Noxio itself is named only on the follow card.
  Pick emoji that exist in the Noto sprite (`scripts/emoji.py` fails otherwise) and from the U+1Fxxx range.
- `check_unique.mjs` compares them too (texts and emoji instead of scene order).
- Plan entries carry `"series": "warmup", "reelsOnly": true, "coverMs": 2600`. In Metricool: Instagram REEL with
  `showReelOnFeed: false` (Reels tab only, not the profile grid), Facebook REEL, `videoCoverMilliseconds: 2600`,
  `autoPublish: true`.

## Import series (second product)

Noxio also sells **Import produktów PrestaShop**, a separate tool with its own subscription, for adding products to a
PrestaShop shop quickly (noxio.pl → Narzędzia). Price (confirmed on noxio.pl by Maxim, 2026-10-16): **149,99 zł/month**,
14-day free trial, no card. Don't mix it with the live-orders plans or the "up to 3 streams" offer.
- Safe to show: AI writes the product card from a photo (name, description, category matching, colour, sizes,
  composition), variants (combinations of colours and sizes), publishing to the shop, batch import of many photos,
  label scanning (code, price, composition read from a tag), duplicate detection before publishing, sync with a
  supplier's file (prices and stock by SKU), quantity discounts, SEO fields, import history, catalogue export.
  Steps: connect the shop → add photos → AI fills the card → publish.
- **Not live yet — never show or mention** (Maxim, 2026-10-16): "Zdjęcie studyjne AI", "Zdjęcie na modelu AI",
  "Przeniesienie na górę kategorii" — not in videos, captions or covers, not even as "coming soon". No multi-language
  claims (cards in several shop languages) either until Maxim confirms them.
- PrestaShop is named in text only: never its logo, admin screens or colours. The template draws our own cards.
- Files `episodes/pNN.json` with `"series": "import"`, 10–15 s: `cover` (a Mixkit clip) → one scene of `icard` (photo →
  card → publish), `isync` (supplier file → updated prices/stock), `idupe` (duplicate found → update instead of a copy),
  `iscan` (label → fields), `ivariants` (colours from the photo × sizes → combinations), `iform` + `ibatch` (a long form →
  a queue of cards) → `offer` (14 days, pills with the price and "no card") → `cta` (tag naming the tool). Each episode
  brings its own products, ids and texts in the scene (strings in `l10n.js` under `imp`); new features get new scenes.
- Slots: Tuesday and Saturday 12:00 (Europe/Warsaw), languages in turn PL, RU, EN, PL, LV, RU. Feed **and** Reels:
  Instagram REEL with `showReelOnFeed: true` + Facebook REEL, `autoPublish: true`, the cover still as the thumbnail.
  Captions say the price, the trial and where to find it. Same uniqueness rules as the ads (`check_unique.mjs`).

## Clips, animations, icons, text effects

All of these are free for business use without credits on screen; never show a source, author or watermark.
- **Video covers (Mixkit)** — new ads should open with a moving cover: `{"type": "cover", "video": "mixkit:<id>", "head", "sub",
  "layout"}` instead of `photo` (optional `clipStart` in s, `rate` 0.5–1 for slow motion, `cropX` 0–1). Find vertical clips at
  `https://mixkit.co/free-stock-video/discover/<word>/?orientation=vertical`, then `scripts/fetch_clip.sh eNN <item page URL>`:
  it accepts only the "Stock Video Free License" (the "Restricted" one forbids business use) and writes
  `build/mixkit/<id>_sheet.jpg` — check it for signs, brands, phone or laptop logos, currencies. Clips are never committed
  (Mixkit's terms forbid handing out the files); `assets/clips.md` keeps id → page and `render.mjs` downloads them again.
  Each clip is used once; `check_unique.mjs` also rejects clips whose ids are within 20 (one shoot = a series).
- **Lottie animations** (`assets/lottie/`, Lottie Simple License — keep `LICENSE.md` and `SOURCES.md` with the files):
  `scripts/fetch_lottie.py <name> <https://lottiefiles.com/free-animation/... URL> [--tint emerald|teal|brand]`, then look at
  `build/lottie/<name>_sheet.png` (no words, logos, social-network UI such as like counters, currencies). A Lottie can replace
  a warm-up's title emoji (`"lottie": "../assets/lottie/x.json"` in `wtitle`; never reused, like emoji) or sit in any scene as
  an accent: `"lottie": {"src", "x", "y", "w", "h", "at", "speed", "loop", "behind"}` (frame pixels). Accents repeated within
  7 days are warned about.
- **Phosphor icons** (MIT, npm `@phosphor-icons/core`): `:ph-name:` or `:ph-name.fill:` in any text; a `wtips` item takes an
  icon name as its third field. phosphoricons.com is not reachable from here — list names in
  `node_modules/@phosphor-icons/core/assets/bold/`.
- **Text effects** in the spirit of React Bits: `"fx": "blur" | "split" | "scramble"` on the episode or one scene (animates the
  heads). Vary them between episodes.
- **Music (Mixkit)** — every episode gets a real track: `"music": {"track": "mixkit:<id>"}` (optional `"start"` in s pins the
  cut; `scripts/music.py` prints the one it chose). Pick from the genre or mood list pages
  (`https://mixkit.co/free-stock-music/<genre>/`, `.../mood/<mood>/`), then `scripts/fetch_music.py <id> <list page URL>`: it
  accepts only the "Stock Music Free License" and prints tempo, loud sections and a voice check (`scripts/vocal_check.py`).
  Instrumental tracks only (the check must say "instrumental"), nothing whose title names a brand, an artist or a game.
  Style (Maxim, 2026-10-16): house, EDM, electropop, synthpop, electronica — modern and upbeat; **no funk**. Ads get the
  house/EDM tracks with a clear drop. For a batch: fetch candidates with `scripts/fetch_music.py <id> <page> --try` (a few
  at a time — Mixkit answers 429 to many requests in a row), then `scripts/assign_music.py <ids>` gives every episode its own
  track and cut (skips tracks used within 14 days) and writes `music` into the episodes. The mp3 is never committed; `assets/music.md`
  keeps id → list page and `music.py` downloads it again. The cut puts the drop on a loud downbeat and muffles the track before
  it; our effects play quietly on top. A track may come back only 14+ days later and with another part of it
  (`check_unique.mjs`). Without `track` the old synthesized bed is used.

## Making a batch

1. Continue the schedule in `episodes/plan.json` (Europe/Warsaw, check the UTC offset for DST):
   Mondays and Thursdays — RU at 10:00 **and** PL at 14:00; Wednesdays — LV at 10:00; Fridays — EN at 10:00.
   Continue the warm-ups (two a day) and the import series (Tuesdays and Saturdays 12:00) in the same batch.
2. Every language gets its own episode (see "Every video is one of a kind"). The RU and PL episodes of the same day
   must differ in products and theme. Retired copies stay in `plan.json` with `status: retired`. Spares must pass
   `check_unique.mjs` and be re-rendered before use (their videos predate the feed-safe layout).
   Aim for 15–20 s (scene `dur` can stretch a scene).
   Keep heads to the line counts the template expects (pain ≤ 3, solution ≤ 4, ai ≤ 3, connect ≤ 4, messenger ≤ 3,
   group/excel/merge/review/setup ≤ 3). Table: buyer names ≤ 8 letters, items ≤ 16, variants ≤ 6.
3. `node scripts/check_unique.mjs`, then `scripts/preview_all.sh` each new episode and look at the contact sheets before rendering.
4. `scripts/make_episode.sh` each episode, then check duration with ffprobe and look at a few frames.
5. Add the episodes to `plan.json` (caption in the episode's language, date, offset, url, `status: planned`, plus
   `cover`/`thumbnail`/`aiGenerated` when the episode has a cover, otherwise `coverMs: 3000`), commit and push.
6. Schedule each as an Instagram REEL + Facebook REEL with `autoPublish: true` (Maxim's decision, 2026-10-15),
   then set `status: scheduled` — but only within the Metricool limit (next section); the rest becomes `manual`.

## Metricool limit and manual posting (Maxim, 2026-10-29)

Metricool stays on the free plan, which publishes only **20 posts per calendar month**; anything over that fails with
"You have reached your Metricool account limit" (this happened from 22.10.2026). Maxim posts the rest by hand.
- Per calendar month create at most 20 posts in Metricool, counting the posts already there for that month (drafts
  don't count). Priority: ads (eNN) and the import series, then Kaja, then warm-ups — each group in date order.
- Everything else is rendered, committed and listed in plan.json as usual but with `"status": "manual"` and is not
  created in Metricool (a post already there gets `draft: true`). Then run `scripts/manual_list.py` and commit
  `episodes/manual.md` — Maxim's list with the time, where to post, video, cover and caption of every manual post.
- Statuses in plan.json: `planned`, `scheduled` (in Metricool), `manual` (by hand), `published`, `missed` (Metricool
  failed; listed at the end of manual.md), `paused`, `spare`, `retired`.

**Publishing is paused (Maxim, 2026-11-02):** every pending post in Metricool was set to `draft: true`, the future
episodes are `paused` in plan.json and the monthly task is switched off. Schedule nothing until Maxim says to resume.

## Kaja — the face of Noxio (HeyGen avatar)

Kaja is Noxio's virtual presenter: an AI photo avatar in HeyGen (avatar group "Kaja", 14 looks, 8 of them vertical;
HeyGen connector, Creator plan, 600 premium credits a month). Maxim, 2026-10-29: she is a blogger who keeps followers up
to date on Noxio — what's new, what we're working on, how things work. She is **not** an ad presenter: never make avatar
videos in the ad format of the other series (hook → feature → offer).
- Plan until 28.11.2026 (Maxim, 2026-11-07): 28 videos, 14 PL + 14 RU, in 3-day blocks (PL / RU / PL+RU), PL at 18:00
  and RU at 20:00 (Europe/Warsaw), all the month's HeyGen credits; calendar in the Docs artifact «Ролики с Каей: план до
  28 ноября». Each topic has its own script (never a translation); the same topic in the other language comes 14+ days
  later in another format. Scripts go to Maxim in batches of 2–3, two or three days ahead. Maxim posts by hand.
- Voices: PL `015482a78b9a46ebae74bd0beb17765b` (Bold Kasia - Excited); RU `655364e79506483a8f768ba50199cbb4`
  (Polina - Bright & Articulate, chosen by Maxim 2026-11-08).
- Rubrics: new in Noxio; what we're working on (every such topic approved by Maxim first and clearly marked as not
  available yet); how it works; your questions (real questions only); a tip.
- Facts come from Maxim's weekly notes and the safe lists above. She never poses as a seller or a customer and gives
  no testimonials. **Never say or write that she is virtual, an avatar or AI** — not in her script, on-screen cards and
  captions, or post texts (Maxim, 2026-11-06: he marks it himself when publishing).
- Scripts are approved by Maxim before generating (each video spends HeyGen credits), so Kaja episodes are made in a
  session with him, not by the monthly task. Plan entries carry `"series": "kaja"`.

### Stories with Kaja (`episodes/sNN.json`, pilot s01 — 2026-11-06)
Topic plan: the Docs artifact «Сторис Noxio: от новичка до профи» (24 topics, PL/RU, beginner → pro).
- Pipeline: script → `create_speech_without_player` (word timestamps → `build/story/sNN/words.json`, on-screen spellings
  such as `live'ach` for the phonetic `lajwach`) → `create_video_from_avatar` with that `audioUrl`, 9:16, 1080p, Avatar IV,
  `expressiveness: "medium"` + a `motionPrompt` (Avatar V rejects a motion prompt: the group has no digital twin)
  → `build/story/sNN/kaja.mp4` → `python3 scripts/story_audio.py episodes/sNN.json` → `node scripts/story_render.mjs
  preview|full episodes/sNN.json` (template `template/story.*`) → mux with the loudness-normalised mix (−14 LUFS).
- **No text over Kaja's head or face, ever** (Maxim, 2026-11-06). `kaja.head` is her head box (hair + margin) in the
  HeyGen frame; `story_render.mjs` moves it with every framing and prints `COVERS KAJA'S HEAD` — it must print nothing.
  Notification cards sit in the lower third (below the chin in every framing), word captions under them; headroom above
  her head is too small for text. Stories safe zone for text: y 250–1580.
- A phrase can be removed from a finished Kaja video by cutting it (`kaja.cut`, cut on a framing change) instead of
  generating it again. A ~30 s video costs ~20 credits (Creator plan: 600/month).
- Look `7ac044c8603c4a2b8976659a88c2d41b` (matcha latte, blazer) has a generator's sparkle mark in the corner: never use it.
- Layout 2 (`"layout": "story2"`, template `template/story2.*`, first used by s02): result-first hook with a stamp,
  split screen with numbered steps, phrase captions with the spoken word lit, terms chips, teaser card; cut for Reels
  (text in y 330–1440, clear of the right-hand buttons). `python3 scripts/story_prep.py episodes/sNN.json` first: it cuts
  long pauses (jump cuts), speeds the take up (`edit.tempo`) and writes `kaja_edit.mp4`, `words.json`, `cuts.json` (put
  framing changes on the join times). Sound effects come from the episode's own `sfx` cue list. Every episode must
  differ from the previous ones in hook, layout, captions, look, ending and music — never the same video with new text.
- Save credits: tighten the voice BEFORE generating — `python3 scripts/story_tts.py episodes/sNN.json` (block `tts`) cuts
  long pauses and speeds the TTS take up into `voice.mp3` + `words.json`; HeyGen bills by length (s03: 37 s → 31 s). The
  sandbox cannot reach HeyGen's S3 upload, so the file goes to the orphan branch `media` of the public repo
  (`voice/sNN.mp3`) and its raw.githubusercontent.com URL is the `audioUrl`. Then no story_prep.py is needed.
- Layout 3 (`"layout": "story3"`, first used by s03): Kaja keyed off a plain studio wall (`kaja.key`, `python3
  scripts/story_key.py episodes/sNN.json` → RGBA webp frames; works for the lime/green-wall looks) on our own mint scene;
  `poses` move her (mid / side / center / close); in `side` she stands right and a left column holds a live-comment feed,
  a by-hand list or the Noxio card; result card under her chin; white teaser card; big kinetic 1–2-word captions in the
  bottom band (y 1296–1420).
- The RU voice returns no word timestamps: `python3 scripts/story_align.py <tts audio> "<script>" build/story/sNN/words_raw.json`
  aligns the script to the audio with a local sherpa-onnx Russian model (pip `sherpa-onnx`; model
  `sherpa-onnx-small-zipformer-ru-2024-09-18` from the k2-fsa/sherpa-onnx GitHub release `asr-models`, unpacked to
  /home/claude/models or `RU_ASR`). Write "Ноксио" in the TTS text and "Noxio" in the script passed to the aligner.
- Layout 4 (`"layout": "story4"`, first used by s04): full-frame Kaja (podcast look), comment cards with language chips and
  a stamp, name tag, a before/after card with a wipe handle (comments → order list), interface-language switch, follow card
  with the next topic, classic two-line subtitles on a dark bar (`subs` = phrase start indices).
- From 2026-11-12 the PL voice returns no word timestamps either: `story_align.py ... words_raw.json pl` (any language
  other than `ru` uses the multilingual `sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8` from the same GitHub release).
- Layouts from 5 on share `template/story_base.{css,js}` (fonts, Kaja layer with `ui.frames` {s, x, y} and `ui.top`,
  comment card, subtitle styles `marker` and `paper`, helpers) and keep their scenes in `data`. Layout 5 (s05): the
  seller's own comments, a question that turns into the answer, a settings card whose switch is flipped under a zoom ring,
  the comment list with "skipped" / "order" tags, teaser; marker subtitles. Layout 6 (s06): a claim card "МИФ?" that stays,
  three test comments that get order results, note chips, a verdict stamp, teaser; paper subtitles; look
  `78db2c61…` is framed at s ≥ 1.42, x −40 so the neon sign is out of frame.
- **Covers are title cards, not video frames** (Maxim, 2026-11-12): `node scripts/story_cover.mjs episodes/sNN.json` →
  `build/story/sNN/sNN_cover.jpg` from the episode's `cover` block — a clean smiling still of Kaja (`t`, `frame`), logo +
  kicker chip, a hooking headline of 2–3 lines under her chin (`*emerald*`, `_white_`, `~amber~` boxes), a sub line. The
  headline is a question or a claim about the episode, never its plain topic. The script fails if the text leaves
  y 330–1440 / x 64–1016 or touches her head.
- **The cover is also the first frame of the video** (Maxim, 2026-11-12): finish every episode with
  `scripts/story_finish.sh sNN` (loudness, the title card on the first 0.27 s of the picture, mux) instead of muxing by hand.
- **No looks where Kaja holds or touches an object** (Maxim, 2026-11-12): in s05 the matcha cup hung in the air while she
  talked, and the video was generated again. The matcha looks (`7f4bfb59…`, `7ac044c8…`) are out; usable vertical looks:
  beige sweater / office `3654e4a5…`, orange tee `6f41200e…`, white hoodie `8cde279f…`, podcast microphone on a stand
  `9a7ba7fc…` and `78db2c61…`. Say "empty hands, touches no objects" in the motion prompt.
- Layouts 7–9 (2026-11-14, all on `story_base`; icons come from the episode's `icons` list; a keyed Kaja gets `<div id="bg">`
  with `ui.scene` colours, and `shots` entries `[t, frame, duration]` move her smoothly). Layout 7 (s07): one board under
  her chin — notebook page → big export button → order table, export click, file chip → two tiles → two "bez…" chips →
  teaser; `glow` subtitles; orange-tee look keyed with `hue [95,108,150,165]`. Layout 8 (s08): an unclear comment with
  question marks, "неясный" flag, "Проверить" tab, an editor card typed by hand and saved, the finished list; `chips`
  subtitles; white hoodie on a lavender scene. Layout 9 (s09): a claim strip (MIT? → NIE → stamp) above a changing panel
  (live comments that keep changing, live → end timeline with the scan button, two ways in, ready orders); `bar` subtitles.
  `story_cover.mjs` keys the still and uses the scene colours when the episode has `kaja.key`.
- Layout 10 (s10, RU, 2026-11-16): three live cards in a row (own list, the same buyer, one item each), ticked one by one,
  a "merge" button, one list with the buyer's items together and a "1 посылка" sticker, teaser; `line` subtitles; beige
  sweater look (frames s 1.25 / 1.35).
- **Avatar in motion:** Cinematic Avatar (`create_video_from_cinematic_avatar`) needs HeyGen Pro; on the Creator plan it
  returns 403 and charges nothing (2026-11-17). Motion is made in the template instead: the keyed Kaja slides in, shrinks
  into a circle and comes back.
- Layout 11 (s11, PL, one minute, 2026-11-17): studio intro with chips and a title card → Kaja shrinks into a circle in the
  lower left (`data.pip` from/to, `shots` "pip" frame) while a big step panel (KROK n/5 chip, progress bar, title, demo:
  link field, skip switch, comments → orders, unclear → fixed by hand, Excel export, Messenger message) fills the screen
  → back to the studio with a "save it" card. Chip subtitles sit right of the circle (`.sub.pip`, `ui.subChars`).
  The head check flags one subtitle during the shrink because it does not know the circle clip; the frame is fine.
- **Real motion on the Creator plan** (2026-11-17): `image_to_video` (HeyGen Video 1) animates a still of Kaja — she walks
  towards the camera, waves, turns and walks away — about 4 credits per 5 s at 1080p; it cannot lip-sync, so these clips
  carry no speech (hook card or offer card on top). `create_image` (nano-banana-2.1, edit of a look still) changes her outfit
  while keeping face and place (s12: beige sweater → blue shirt, Maxim asked for no sweater), and
  `create_video_from_image` with our `audioUrl` makes her talk from that still, so all clips match. The still and the voice
  go on the `media` branch (`img/`, `voice/`). Join intro + talk + outro with ffmpeg into `kaja.mp4`, shift the words by
  the intro length (`words_full.json`), see `kaja.motion` in s12.
- Layout 12 (s12, PL, Import produktów, 62.7 s): motion intro with a hook card → talking in the office with a "by hand"
  form → Kaja in a circle while a feature panel with a "n / 10" counter shows each capability (card from a photo,
  variants, batch, label scan, duplicates, supplier file, extras, publish) → back to full frame with the offer card →
  motion outro (wave, walk away). Marker subtitles; dark ones beside the circle.
- Layout 13 (s13, RU, Messenger confirmation, 37.3 s): Kaja talking from an edited still (emerald blouse, boutique
  background, `img/kaja_emerald.jpg`) — a waiting comment → order row → Messenger-style chat card with colour/size chips →
  send panel (all at once with a progress bar / one by one) → rule card "1 ответ · 7 дней" with dots → benefit chips →
  teaser; `ticket` subtitles. Pick cover stills with open eyes (check a crop of the face first).
- Layout 14 (s14, RU, setup before the scan, 41.2 s): edited still (white linen shirt, studio with an emerald wall,
  `img/kaja_white_studio.jpg`; frames s ≥ 1.26 so the softbox on the right stays out) — hook question card → settings
  sheet whose code/colour/size rows fill with chips → a comment that becomes an order with the matching chips lit →
  skip switch striking out the seller's comment → "codes optional" card → teaser; `lit` subtitles (words light up as spoken).
- Layout 15 (s15, PL, lives + videos + posts, 31.4 s): edited still (pastel-pink blouse, window showroom,
  `img/kaja_pink_showroom.jpg`) — "Tylko live?" chip + "Nie tylko!" stamp → three source tiles → the connected page's
  list with a cursor picking a post → the post's comments get "zamówienie" tags + "bez kodów" chip → orders by buyer →
  morning → evening strip → teaser; `halo` subtitles (teal glow, key words on teal pills).
- Layout 16 (s16, PL, search + manual edit, 27.7 s): edited still (cream blouse, warm home workspace with blank notes,
  `img/kaja_cream_workspace.jpg`) — buyer's change request bubble + "where?" chip → search bar typing the name, her orders
  → edit card (M struck, L typed, Zapisz, "Gotowe" stamp) → add/remove chips → xlsx tile marked updated → teaser;
  `tape` subtitles. No invented numbers on covers either ("10 sekund" was replaced).
- Layout 17 (s17, PL, "reaction" format, 32.9 s; first after Maxim's grid analysis 2026-11-25: hooks that quote a buyer
  or a seller's pain got 180–270 views, abstract feature hooks 18–39): the first frame is a wall of buyers' comments on a
  light scene, Kaja hidden (`shots` "hide" frame off-screen); the comments slide into a list, then Kaja opens in a rounded
  window at the top (`#kwrap` clip-path inset, `#kwin` border); quoted rows light up, order tags, one row "do sprawdzenia"
  approved by a click, "codes optional" card, a question to viewers with a comment field; `react` one-line subtitles at
  y 842 between window and list (keep phrases short). Edited still: grey-blue shirt, minimal white studio. Don't call test
  comments "prawdziwe/real".
- Layout 18 (s18, RU, how sellers work without a program, 41.7 s; Maxim's description 2026-11-27: during the live they
  watch the chat, set items aside on hangers with a paper tag "code + buyer's name", after the live sort it all, write to
  every buyer, then ship — speak to the seller as "ты", Kaja never poses as a seller): board with a chat column and
  hangers whose tags get code + name → "Ручная работа" chip, tags shuffle, a slow "Написать: Ане… Оле…" queue, parcel →
  Noxio list by buyer ("без кода ✓" on one row) → Messenger "Отправить всем" with bubbles → three benefit chips →
  "14 дней бесплатно" card with answer chips; `glass` subtitles. Edited still: olive shirt, stockroom with plain boxes.
  Never claim Noxio removes setting items aside during the live (no real-time processing).
- Batch 2026-11-27 (Maxim's real selling scenarios, spares for December): s19 RU Excel (layout 19: notebook flips into a
  table, export button, file → print/helper/own sheet, "1 клик vs вечер", `uline` subtitles); s20 RU sale posts (layout 20:
  post + comment avalanche, magnifier re-reading, hand-filled baskets → baskets by buyer, `bubble`); s21 RU day of posts
  and lives (layout 21: day strip, basket piece by piece, checklist + "Объединить" → one list with source chips, `frame`);
  s22 RU warehouse (layout 22: stock chip, counting in the head, warehouse card, −1 deduction, reserve, bot replies,
  `bullet`); s23 PL sale posts (layout 23: sticky notes dragged into buyer columns, `caps`); s24 PL hangers (layout 24:
  one paper tag, manual road with a walking dot, list + Messenger notifications, `ribbon`). PL ones publish from 7.12/11.12.
- **Blender 3D inserts** (Maxim liked the s20 pilot, 2026-12-01): `pip install --break-system-packages bpy` (Cycles on CPU;
  EEVEE is too slow here). A scene script `scripts/b3d_sNN.py` (`from b3d_lib import *`, builds objects, `pose(t)`, `run(pose)`)
  renders 940×450 RGBA PNGs for the region x 60–1000, y 850–1300 (below the chin, above the subtitles); textures with our
  cards and Cyrillic text come from `node scripts/b3d_textures.mjs spec.json texdir` (Blender's font has no Cyrillic). The
  template hides the HTML cards it replaces when `data.hide3d` is set; render the variant `sNNb` (copy of the episode with
  `id: sNNb`, `hide3d: true`), overlay the PNG sequence with ffmpeg at 60:850, then `story_finish.sh sNNb`. Exits shrink in
  place (`shrink_all`), never fly out of the region (its edge cuts them). ~2–4 s per frame. Done: s20b, s22b, s24b.
- **Voice subtitles: centred and below the graphics** (Maxim, 2026-12-01). `.sub` sits at left 540 (frame centre) with
  `xPercent -50`, max-width 800; never offset it sideways. Every card in `#ui` ends at least 10 px above the subtitle
  (`story_render.mjs preview` prints `SUBTITLE NOT CENTRED` / `SUBTITLE NOT BELOW GRAPHICS` — must print nothing). A Blender
  insert keeps its objects above y 1280 so they never reach the subtitles at `subTop` ≥ 1300.
- **Pronunciation** (2026-11-21): the TTS call takes `pronunciationDictionary` from `assets/pronunciation.json` (the
  episode's language), so scripts may write "Noxio" instead of "Ноксио". Videos made straight from a script get
  `brandGlossaryId: "ac0669fd98184eff8a42718205296550"` (glossary "Noxio", PL respellings for all languages + RU ones).
- **Kaja's looks** (2026-11-21): new outfits/places are made as real looks in the "Kaja" group
  (`0352157f1b9c4fb3a28830702970897a`) through the `create_avatar_looks` card, which Maxim starts himself; then a video
  is one call with the look id. List them with `list_avatar_looks` before picking.
- After a container reset: `npm ci`, `pip install sherpa-onnx numpy pillow`, the two ASR models into /home/claude/models,
  music through `fetch_music.ensure(id, page_for(id))`; Kaja takes are downloaded again with `get_video` (`kaja.heygen`).
- Teasers never name a weekday ("в следующем выпуске / w następnym odcinku"): the posting days shift.
- Old music may come back after 14+ days with another part (s05: 661 from 80 s, s06: 468 from 58 s).
- **Views on 2026-11-12:** Kaja with on-screen graphics 313 (s03), 213 (s02), 195 (s01), 177 (s04 overnight); a Kaja
  video without graphics 27; template Reels 6–8. Open every episode with a question and comments in the first frame.
- **Result (2026-11-07):** s01, posted by Maxim as a Reel, had 177 views against 4–26 for the template Reels (stock
  photo + headline) on the same profile grid. The Kaja talking-head format is the one that hooks: give it priority.

## Publishing kit after every finished video (Maxim, 2026-11-06)

Whenever a video is ready, send Maxim everything he needs to post it by hand, without being asked: the caption in the
episode's language ready to paste (no claims that Kaja is virtual), **5 hashtags at most** (Instagram's cap since
December 2025; Facebook gets the same), the cover still as a file, and the settings for the Instagram composer
(poll or prompt if useful, location, share to Facebook on, built-in auto captions off when ours are burned in; the AI
label is his to set).

**YouTube too (Maxim, 2026-11-21):** every finished Kaja video also goes to the Noxio YouTube channel as a Short, so the kit
gets a separate YouTube block: title ≤ 70 characters in the episode's language (question or claim, no "AI"), description
(hook, what the video shows, noxio.pl, trial line, 3 hashtags at the end — the first three show above the title), tags
for the tags field, and the settings (Short, first frame = our cover, playlist by language PL/RU, not made for kids,
category Science & Technology, comments on; the altered/synthetic content switch is Maxim's, like the AI label).

**Captions are at most 500 characters including the hashtags** (Maxim, 2026-11-16: the same text is posted to Threads,
which caps a post at 500). Count with `len()` before sending; drop the teaser line first, keep the hook, the feature and
the trial line.

## Covers

**No marks of other companies anywhere in the visuals** — no tool badges (moda.app or any other), no stock-site credits,
no watermarks, no other brands' logos (Maxim's rule). Do not use Moda exports for covers or frames: the free plan adds a badge.

Every episode except `codes` openers starts with a `cover` scene built by the template (a Mixkit clip instead of the photo
is preferred for new ads, see above):
`{"type": "cover", "photo": "../assets/photos/eNN.jpg", "head": [...], "sub": "..."}` — a stock photo with our logo,
headline and sub on top (light episodes: headline at the top over a light gradient; dark: at the bottom over a dark one;
`layout` and `focus` can override — when a face is in the upper half of the photo use `"layout": "dark"` so the text
does not cover it). Find photos with Moda's `file_search` (`source: "stock"`) or on Unsplash, check a
preview first (no foreign signs, brands or currencies), then `scripts/fetch_photo.sh eNN <images.unsplash.com URL> "<author>"`
— it saves the photo and notes the author in `assets/photos/CREDITS.md` (record only, never on screen).
`scripts/make_episode.sh` also writes `assets/covers/eNN.jpg`, a still of the cover (photo or clip), used as `videoThumbnailUrl`.
Episodes that open with `codes` have no cover; use `coverMs: 2700` (`videoCoverMilliseconds`) for the thumbnail.
Stock photos → `instagramData.isAiGenerated: false`.
