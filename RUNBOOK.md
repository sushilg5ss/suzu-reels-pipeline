# Suzu Travels — automated travel-news reels: runbook

This runbook is executed by scheduled tasks. Each run starts in a fresh cloud session with no memory of earlier
runs, so everything the run needs is in this repo. Follow it step by step. Publishing is fully automatic (the
owner approved this on 2026-12-11), so the quality gates below replace human review: never publish a reel that
fails a gate.

## Fixed facts (never change)

| Item | Value |
|---|---|
| Brand | Suzu Travels — Himachal-based DMC ("DMC of India", 7+ years) |
| Only phone number | +91 70874 88961 · website suzutravels.com |
| Instagram account | @suzutravels — `instagram_user_id` 17841452423207372 |
| Facebook Page | Suzu Travels — `page_id` 102371355018489 |
| Ad account | act_206984245998270 (INR, budgets in paise) |
| Always-on boost | campaign 52619801881795, **₹300/day in total** (owner, 1 Jan 2027, 21:20; it was ₹200), split equally so Facebook and Instagram both grow. The budget sits on two ad sets, ₹150/day each: **Instagram ad set 52624650258395** (Instagram placements only) and **Facebook ad set 52624681519995** (Facebook placements only). **Every video gets two ads, one in each** (Step 8, point 5; "Daily pool rule" below it). Old ad set 52619801900595 is full and paused: never switch it on, it would add spend. If a task prompt names one ad set or only the Instagram reel, this row wins. |
| YouTube channel | Suzu Travels `UCXJG81FqAOrT3tm18ka3yaA` via Zapier app `YouTubeV4CLIAPI` |
| Collaborator invite | `sushil.suzu` on every Instagram reel |
| Voice | ElevenLabs voice_id `cNM4k58MTssBgQ6BHNt7` ("Sushil Hindi Punjabi"), model `eleven_v4`, `generations_count` 1 |
| Image model | `gemini-nano-banana-2.1`, aspect 9:16, resolution 2K, `generations_count` 1 |

**Never:** publish to SuzuCart / Suzu Technology accounts (FB 644865482585764, IG 17841461758889387) or the page
named "Suzu Travel" (1034132319777064); create campaigns; change any budget; spend on video generation
(Kling etc.); use any other phone number; use more than 5 hashtags; post to Instagram without the AI label.

**No other travel companies (owner's rule, 2026-12-23, every slot):** never name, tag, show or link another travel
agency, tour operator or travel-booking company in a script, screen, caption or sources line, not even as a source
credit, unless the owner says that company has approved it. Take the fact from a government, news or Wikipedia page
instead; if only a travel company has it, leave it out.

## Slots

**Owner's direction, 1 Jan 2027 (overrides every older rule in this file that conflicts):** only **2 reels a day**,
published at **07:00** (`am`) and **17:00** (`pm`) IST. `gyaan` (घुमक्कड़ ज्ञान) is stopped. Both slots make
**code-animated cinematic reels** (see "Code-animated reels" below) — no AI photos with zoom-in/zoom-out. Content is
useful, little-known travel facts and information from anywhere in India that most people can use and want to share
(rules, money-saving tricks, railway/flight/permit facts, hidden facts about famous places, festivals worth a trip,
India-tourism highlights). Himachal / Kashmir weather only when there is real news tourists must know (fresh heavy
snow, IMD orange/red alert, major road/tunnel/flight closure or reopening). Voice: **fast, energetic, exciting** —
audio tags `[excited]`, `[energetic]`, one `[serious]` for a warning line; no slow-down with atempo, no long pauses;
about 150–175 Hindi words for 48–60 s. No news-anchor / bulletin / ticker look.

| Slot | Post at (IST) | Content |
|---|---|---|
| `am` | 07:00 | Real Himachal/Kashmir (or other hill) weather news for tourists **only if** there is such news; otherwise a value fact reel. |
| `pm` | 17:00 | Value fact reel (a different region and category from the `am` reel). |

Runs start early enough to be ready: build, render and check everything first, then wait until the post time
(`sleep` until 07:00 / 17:00 IST) and publish. If the run is late, publish as soon as it is ready.

### Code-animated reels (owner's rule, 1 Jan 2027)

Every reel is drawn with code and rendered by HyperFrames (HTML + GSAP → MP4), like
`episodes/2027-01-01-pm/` (the approved sample: circular journey ticket). Copy that folder's `build.py` and `hf/`
skeleton for each new episode and change the scenes to fit the story — never reuse its scenes unchanged.

* Setup once per run: `mkdir -p ~/hf && cd ~/hf && npm i hyperframes@0.10.85 gsap`; copy `gsap.min.js`, the Noto
  Devanagari and Inter fonts (`NotoSansDevanagari-ExtraBold/Bold/SemiBold.ttf`, `Inter-Black.otf`) from `assets/fonts` into `episodes/<ep>/hf/assets/` (the template folder keeps only gsap.min.js). The cover can be a static page like `hf/cover.html`, screenshotted with Playwright + /usr/bin/google-chrome. Chrome and ffmpeg are in the image
  (`npx hyperframes doctor`).
* **The 8 look points (owner, 1 Jan 2027) are compulsory in every reel: read `engine/cine/LOOK.md` before designing the scenes** and pass its
  gate at the end: detailed shapes, real textures, sky light, visible lamps, reflections, steam or mist, particles with depth, bloom and
  grade. Points 10 (real camera), 15 (sound design) and 16 (directing) there are also for every reel. For a topic with a building, street, train or landscape render one 3D hero frame with `engine/cine/cine.py` for the hook or cover.
* Look: cinematic colour grade (teal-and-orange or the story's own palette), moving gradient light blobs, drifting
  particles, film grain, vignette, a light-leak flash and a punch-in on every cut. Use cheap effects only
  (radial-gradient blobs, no big CSS `filter: blur` and no `backdrop-filter` — they make renders 5× slower).
* Motion: every scene has a real animation that explains the fact — a line/route drawing itself, a counter rolling
  up, a 3-D card flip, a stamp slam, a chart drawing, icons flying in, a calendar flip. 4–8 s per scene, a new visual
  idea in each, timed to the words in `words.json` (ElevenLabs speech returns word timings in `media[].words`; use
  them, no separate transcription needed).
* Never draw India's outer border or any state/country boundary map (boundary accuracy is a legal issue in India);
  use abstract route diagrams with city dots instead.
* Captions: 3-word chunks from `words.json`, the spoken word turns yellow, `data-track-kind="captions"`, bottom
  ~330 px up so Instagram's buttons don't cover them. Keep all other text above 1,450 px height.
* Sources line at the bottom in small text; brand chip top-left; an end card with +91 70874 88961 and suzutravels.com.
* Check: `npx hyperframes check` must pass with 0 errors; then `npx hyperframes snapshot --at <6–16 times>` and look at
  the contact sheet (no overlap, nothing cut off, no empty scene). Render with
  `npx hyperframes render -o ../video.mp4 --workers 2 --background` and poll its log (about 5–8 min for 55 s).
* Sound: `tools/mix_reel.sh episodes/<ep> "<cut times>"` does all of this — VO at full level, `assets/music/travel_upbeat.mp3` looped under it at about −22 dB,
  a `whoosh` on each cut, loudness −14 LUFS; put the cover as a 0.4 s silent first frame.
* The cover still comes from `engine/thumb.py` (2 variants, keep the stronger) using a snapshot frame of the reel as
  the background. Images from `creative_generate_image` are no longer needed (saves ElevenLabs credits).

## Old slot table (before 1 Jan 2027, kept for history)



| Slot | Time (IST) | Content |
|---|---|---|
| `am` | 07:40 | **Weather & roads bulletin.** Overnight snow/rain, closed roads & passes, alerts for today, what tourists should do. Himachal by default; switch to Uttarakhand / J&K / Ladakh when the bigger news is there. Brand header: `["हिमाचल", "स्नो बुलेटिन"]` (or e.g. `["उत्तराखंड", "मौसम बुलेटिन"]`). |
| `pm` | 18:40 | **Travel news / planner.** Rotate: travel-industry or rule news (permits, fees, trains/flights, new roads/tunnels, festivals & events), tomorrow's forecast + where to go, or a "hidden fact about a famous place" explainer (our best performers: Kanyakumari 485k views, Shrikhand 270k views). Brand header: `["सुज़ू", "ट्रैवल अपडेट"]`. |

| `gyaan` | 21:10 | **घुमक्कड़ ज्ञान** — the fun-facts series (started 15 Dec 2026). One surprising, true, shareable fact-story about travel in India, 40–60 s. Follow **"Slot gyaan"** below instead of Steps 2–6 where they differ. |

If the slot's main angle has nothing new since the last run (check `log/runs.csv`), use the other angle — never
repeat a story already covered unless there is a real update, and say what changed.

## Slot gyaan — STOPPED on 1 Jan 2027 (kept for history)

Goal: viewers say "अरे, ये तो पता ही नहीं था" and send it to a friend. Shares per reach are the main score.
Audience: Gujarat, Delhi-NCR, Rajasthan, MP, Maharashtra; 18–44; families. Favour topics from those states often.

* **Pillar by IST weekday** (pick the topic from `log/gyaan_topics.md`, or a better one you research; never repeat a
  topic already in `log/runs.csv`):
  Mon नियम जो कोई नहीं बताता (permits, train/flight/ticket rules — useful for travel agents too; add one caption line
  "ट्रैवल एजेंट हैं? हिमाचल की ग्राउंड हैंडलिंग के लिए WhatsApp करें: +91 70874 88961") · Tue मज़ेदार भारत (quirky
  places, names, stations) · Wed असली खर्च (real trip cost from Delhi/Ahmedabad/Mumbai — only prices from sources
  dated within 30 days, labelled "लगभग") · Thu 40 सेकंड में इतिहास (a famous place's little-known fact with proof) ·
  Fri इस वीकेंड कहाँ? (2-day trip from Delhi / Ahmedabad / Mumbai, rotate) · Sat पहचानो कहाँ है? (clues, answer in the
  caption's last line) · Sun मिथ बनाम सच (a travel myth checked against facts).
* **Facts**: every claim from at least one reliable source you opened (Wikipedia + a news or official page is the
  minimum for "evergreen" facts; no 48-hour rule for this slot, but no outdated prices/rules). If a fact is disputed
  or unsure, leave it out. No jokes about any religion, caste, state, community or person.
* **Script** (Hindi, 120–150 words → 45–58 s): hook in the first line (a surprise or question, never "नमस्कार") →
  3–4 fast beats, one per place/fact, each with one number or vivid detail → a light funny line is welcome →
  end: one question for comments + "ये वीडियो उस दोस्त को भेजिए जो …" (a playful, harmless type of friend).
  Audio tags `[excited]` `[curious]` `[playful]` `[laughs]` `[warmly]`. No CTA to book in the voice-over.
* **Look** (different from the bulletins): `"series": "ghumakkad-gyaan"`, `"brand": ["घुमक्कड़", "ज्ञान"]`,
  `"ticker": []`, `"music": "travel_upbeat.mp3"`, `"end": {"line": "रोज़ नया घुमक्कड़ ज्ञान"}`, cover `"date": ""` and
  cover kicker `"घुमक्कड़ ज्ञान"`. Prefer the drawn graphics: `board` (yellow Indian-Railways style board — `board`
  or `boards[{at,text,label,y,scale}]`, `stamp`, `ticket`, `line`), `split` (two states/sides with a dashed border,
  `items` per side), plus `cards`, `fact`, `duo`, `list`, `cta`. 6–8 scenes; no `map_alert`/`temp_map`/`title`.
  Make 2–3 new images (Step 5 rules) that show the specific places; crop the cover image so the subject sits in the
  middle (`cover` bg can be a pre-cropped `img/cover_*.jpg`).
* **Caption**: line 1 = the hook + ` | घुमक्कड़ ज्ञान #<n>` (n = count of gyaan rows in runs.csv + 1), 3–5 fact lines
  with emoji bullets, the comment question, the share line, "घुमक्कड़ ज्ञान — रोज़ एक नई मज़ेदार बात भारत के सफ़र की।
  फ़ॉलो कीजिए।", "📞 ट्रिप प्लान करनी है? +91 70874 88961 | suzutravels.com", sources line + AI note, then ≤ 5 hashtags
  (topic tags + `#GhumakkadGyaan #SuzuTravels`). YouTube title: hook + ` | घुमक्कड़ ज्ञान #Shorts`.
* Publishing, boost (always-on ad set), logging: same as Steps 8–9 (slot `gyaan`). After using a topic, mark it
  `DONE <date>` in `log/gyaan_topics.md` and add 2 fresh researched ideas to the bank so it never runs dry.

## Step 1 — set up and read history

```bash
cd suzu-reels && git pull
git config user.name "Sushil Kumar"; git config user.email "sushil@suzutravels.com"   # owner's rule for all commits
date "+%Y-%m-%d %H:%M %Z"; TZ=Asia/Kolkata date "+IST %Y-%m-%d %H:%M"
tail -n 15 log/runs.csv; cat log/daily_brief.md; cat log/strategy.md; ls log/ | tail -n 5
python3 -c "import PIL; print(PIL.__version__)"; ffmpeg -version | head -1
```
Episode folder: `episodes/YYYY-MM-DD-<slot>/` (IST date).

**Daily brief (owner's rule, 26 Dec 2026):** `log/daily_brief.md` is written every night by the nightly report from the
latest numbers: what is working, what is not, and what each slot should do next. Use it to choose today's topic angle,
hook and format. Where it differs from `log/strategy.md`, the brief wins (it is newer). It never overrides the fixed
rules, the facts rules or the quality gates, and real breaking news still comes first. If the brief is older than
2 days, treat it as a hint only. In the `notes` column of `log/runs.csv`, say in a few words which brief point you
followed (or why you did not).

## Step 2 — research (facts only)

* Use WebSearch (mode "standard"; "extended" when results are thin or stale) and WebFetch. Search several angles in one turn.
* Allowed sources: IMD / Meteorological Centre Shimla, state disaster-management / police / district administration,
  PTI, IANS, ANI, The Tribune, Hindustan Times, Times of India, Indian Express, Amar Ujala, Dainik Bhaskar,
  Free Press Journal, official tourism / railway / airline notices. Forecast numbers may come from the met.no
  Locationforecast API (`curl -A "SuzuTravelsReels/1.0 suzutravels.com" "https://api.met.no/weatherapi/locationforecast/2.0/compact?lat=..&lon=.."`).
* Every number on screen must appear in a source dated within the last 48 hours (or be clearly labelled
  "अनुमान" when it is a model forecast). When two sources disagree, use IMD / official, else the more
  conservative figure, and do not show the conflicting one.
* Write `episodes/<ep>/research.md`: each fact with its source title, URL and date.
* If there is no reliable fresh material at all, make an evergreen explainer (hidden fact about a place) instead.

## Step 3 — script (Hindi, 60–90 s spoken, 150–210 words)

Structure: **hook (0–5 s, a number or surprise, never "नमस्कार")** → title line ("ये है सुज़ू ट्रैवल्स का …") →
3–5 fact beats → "Suzu plan" for tourists (practical advice + soft booking line) → CTA ("फ़ॉलो कीजिए — और
… दोस्त को ये भेजिए"). Anchor style with ElevenLabs audio tags `[urgent]`, `[confidently]`, `[warmly]` at
paragraph starts. Write numbers as digits. No English words that the Devanagari font cannot draw on screen
(no Latin letters inside on-screen Hindi strings — write "फ़ोर-बाय-फ़ोर" / "4×4", "राष्ट्रीय राजमार्ग 5", not "NH-5").
Save as `episodes/<ep>/script.txt`.

## Step 4 — voice + transcript (ElevenLabs)

1. `creative_create_flow` (name `Suzu reels <ep>`), keep the `flow_id`.
2. `creative_generate_speech` with the script, voice/model above, `generations_count` 1, same `flow_id`.
3. Poll `creative_get_flow_run_status` (every ~10 s) until complete; download the audio from the returned
   `url` with `curl -s "<url>" -o episodes/<ep>/vo.mp3` (use the exact signed URL).
4. `creative_transcribe_audio` with `model_id` eleven_scribe_v1, `connect_from` = the TTS node id; poll; download
   `words_download_url` to `episodes/<ep>/words.json`.
5. Check duration 55–95 s (`ffprobe`). If outside, shorten/lengthen the script once and regenerate.

## Step 5 — visuals — REPLACED since 1 Jan 2027 by "Code-animated reels" in Slots (keep the "every reel must look new" idea: new scenes, colours and motion each time)

A viewer who saw yesterday's reel must not recognise today's backgrounds. The news changes every day, so the
pictures must change with it and match today's story. Bright, colourful, cinematic — never grey and samey.

1. **Check what was used recently.** `tail -n 8 log/visuals.csv` (columns: date, episode, cover_bg, backgrounds).
   Every `img:`/`vid:` used in the **last 4 reels** is banned for this reel. Never reuse the previous reel's
   cover image or hook background, in any slot.
2. **Make 3 new images for today's story** (`creative_generate_image`, model above, 9:16, 2K, generations_count 1,
   one at a time on the same flow). Use them for the cover, the hook scene and the biggest fact beat. Each image
   must show the *specific* place and condition in today's news — e.g. "Keylong houses buried in fresh snow at
   dawn", "queue of 4×4 vehicles at Atal Tunnel south portal", "Narkanda apple orchards under first snow" — not a
   generic snowy mountain. Vary every prompt across the three images and against recent ones:
   * time of day: dawn / bright noon / golden hour / blue hour / night lights;
   * camera: drone aerial, wide valley, low angle, street level, close-up detail (icicles, chains on tyres, a
     closed-road barrier, steaming chai at a dhaba);
   * a colour pop: red bus, yellow road sign, prayer flags, colourful houses, orange alert lights, blue sky.
   Always add: "photorealistic, cinematic, vivid colours, sharp, no text, no logos, no watermark". No real
   identifiable people, real brands or logos. Download the PNG (`content_url`), convert to JPG q90 into
   `assets/img/<descriptive_name>.jpg` so the library keeps growing.
3. **Fill the other scenes from the library** (`ls assets/img assets/vid`): only images that match the story,
   none from the banned list, each used once per reel, preferring ones not used for the longest time. If nothing
   fits a scene, re-use one of today's new images with a different crop/motion rather than an old repeat.
4. **Make the motion different too** (per-scene `bg_opts`, see `engine/render.py`): set `z0`/`z1` and `f0`/`f1`
   so neighbouring scenes alternate push-in, pull-out, left→right, right→left and bottom→top pans; `dim`
   0.30–0.40 for photos (brighter than before), `blur` only behind dense panels; `snow: true` only when the story
   is snowfall.
5. **Vary the layout**: don't copy the previous reel's scene order. Use at least 2 scene kinds that the last reel
   of the same slot did not use, and change the hook (different badge, counter or pill wording/colour).
6. After publishing, append one row to `log/visuals.csv` (Step 9).

* ElevenLabs budget: **≤ 1,500 credits per reel** (speech ≈ 600, image ≈ 150–300 each). Call `account_get_usage`
  once per run: if (remaining credits ÷ reels left until the reset, at 2 per day) is below 1,300, make 2 new images
  instead of 3 and note it in the run log. Never exceed the budget to add images.

## Step 6 — episode.json (old engine; code-animated reels use build.py + hf/ instead; the cover rules below still apply)

Write `episodes/<ep>/episode.json` (see `episodes/2026-12-10-test/episode.json` for a complete example).
Top level: `date_label` ("11 दिसंबर 2026"), `brand` (2 strings), `ticker` (4–6 short Hindi headlines),
`no_captions_from` (VO second where the CTA starts), `impacts` (VO seconds of big number reveals),
`cover` {`bg`, `kicker`, `title` [2 lines], `highlight`}, `scenes` [...].

**The cover/thumbnail decides whether people tap — treat it as the most important frame** (owner's rule).
It is drawn by `engine/thumb.py`: bright photo, brand chip, red kicker, two huge outlined lines (white + yellow),
yellow highlight pill. Rules: title lines ≤ 14 characters each, ≤ 6 words of text in total; lead with a number,
a surprise or a question ("183 सड़कें बंद", "समुद्र निगल गया पूरा मंदिर!", "कहाँ मिलेगी बर्फ़?"); pick the most
dramatic, bright, colourful image of the episode (a new generated image is fine if nothing fits); never a dark,
blurred or empty frame; text must not cover the main subject's face/focal point. Make 2 variants
(`python3 engine/thumb.py BG out.jpg --kicker .. --title .. .. --highlight ..`), look at both side by side, keep the
stronger one as `episodes/<ep>/cover.jpg` **before** `render.py all` — the cover is also burned in as the reel's first 0.4 s (silent pre-roll), so Facebook, which picks its own thumbnail frame, shows it too.

Each scene: `{"t": <VO sec it starts>, "kind": ..., "bg": "img:<name>" | "vid:<name>", "bg_opts": {"dim": .3–.6, "blur": 0–6, "rate": for video}, "snow": true|false, "params": {...}}`.
Take every `t` / `at` from `words.json` start times of the word where that beat begins. Scene kinds (params are
documented in `engine/scenes.py` docstrings):

| kind | use for |
|---|---|
| `hook` | first scene: badge, 2 lines, counter, pill |
| `title` | "Suzu … बुलेटिन" title card |
| `bars` | ranked numbers (snowfall cm, temperatures, rainfall) |
| `big_number` | one big count + breakdown rows or a warning card |
| `fact` | "मज़ेदार बात" surprising fact |
| `map_alert` | **Himachal only** district alert map (districts: lahaul-spiti chamba kangra kullu mandi kinnaur shimla una solan sirmaur hamirpur bilaspur) |
| `temp_map` | Himachal map with temperature pins (lon/lat) |
| `cards` | 1–3 place/forecast cards (any state) |
| `duo` | two big numbers side by side |
| `plan` | "सुज़ू का प्लान" with a big date box and 2 chips |
| `list` | up to 5 checklist tips |
| `promo` | booking push with the phone number |
| `statement` | generic timed headline lines |
| `cta` | follow + share (last VO scene) |

An `end` card is appended automatically. Scenes should be 4–11 s long; vary backgrounds (no image twice in a row).

## Step 7 — render and check (quality gates)

```bash
python3 engine/render.py episodes/<ep> windows
python3 engine/render.py episodes/<ep> preview /tmp/p1.jpg <one time inside every scene, output seconds = VO+0.4>
```
Open the preview with Read and check every tile: no overlapping or cut-off text, no tofu boxes (□), numbers match
research.md, captions readable, no empty-looking scene. Fix episode.json and re-preview until clean. Then:

```bash
python3 engine/render.py episodes/<ep> all      # -> reel.mp4 + cover.jpg
```
Check: duration 60–100 s; `ffmpeg -i reel.mp4 -af ebur128 -f null -` integrated ≈ −14 LUFS; extract frames at 1 s,
middle and end and look at them; open `cover.jpg` — it must be bright, readable, headline inside the middle
(3:4 grid crop), no black frame. **If any gate fails after two fix attempts, do not publish**: log status
`failed` with the reason and notify the owner.

## Step 8 — publish (Pipeboard Meta tools)

1. Hosting (owner's setup, 14 Dec 2026): media go to the public repo **sushilg5ss/suzu-reels-media**, served by
   GitHub Pages. At the start of the run attach it too (add_repo owner `sushilg5ss`, repo `suzu-reels-media`,
   access `push`) and clone it to `~/suzu-reels-media` (`git clone --depth 1`). Then
   `COVER=$(tools/host.sh episodes/<ep>/cover.jpg <ep>)` and `URL=$(tools/host.sh episodes/<ep>/reel.mp4 <ep>)`.
   The script puts the file at `https://sushilg5ss.github.io/suzu-reels-media/reels/<ep>/<file>`, waits until the
   page is live (30–90 s), re-encodes a hosting copy under 45 MB if needed, keeps only the last 7 days of files in
   one force-pushed commit (the owner approved force-push **for suzu-reels-media only** — never force-push the
   pipeline repo), and falls back to filebin.net (15-min link) only if Pages is not live after 6 min.
   The same two URLs are used for Instagram, Facebook and YouTube; GitHub links do not expire, so no fresh links
   are needed between platforms. If a URL is a filebin fallback, publish right away and note it in the log.
2. Caption (Hindi, write to `caption.txt`): headline line with emoji, 4–6 fact lines, Suzu plan line, booking line
   `📞 +91 70874 88961 | suzutravels.com`, share/follow line, sources line, "दृश्य सांकेतिक हैं, एआई द्वारा बनाए गए।",
   then **exactly ≤ 5 hashtags** (topic-specific trending ones + `#SuzuTravels`).
3. `publish_instagram_media`: instagram_user_id 17841452423207372, media_type REELS, video_url, cover_url,
   caption, collaborators ["sushil.suzu"], is_ai_generated true, share_to_feed true, skip_if_recently_published true.
4. `publish_facebook_page_post`: page_id 102371355018489, post_type VIDEO, video_url (same URL; only a filebin fallback needs a fresh link after 10 min),
   video_title (short headline), message (same caption), account_id act_206984245998270.
5. Boost: **two ads for every reel** (owner, 1 Jan 2027: Facebook and Instagram must get equal money; before the split
   Facebook got ₹53 of ₹4,200). Account act_206984245998270, page_id 102371355018489, both ads status ACTIVE:
   - Instagram: `create_existing_post_ad_creative` with source_instagram_media_id = the new media id and instagram_user_id
     17841452423207372, then `create_ad` in the **Instagram ad set** from "Fixed facts", name `Auto <ep> - IG`.
   - Facebook: `create_existing_post_ad_creative` with object_story_id = the Facebook **page post** id
     (`102371355018489_<post>`, from `get_facebook_posts`; no instagram_user_id), then `create_ad` in the **Facebook ad set**,
     name `Auto <ep> - FB`. Use the page's own post, not the Instagram reel, so views and likes land on the Facebook page.
   If one platform's post failed, make only the other ad. Then list the ads in both ad sets and **pause ads whose reel is
   older than 48 h** (keep at most the 10 newest active in each, so that days with 3 or 4 videos fit). Never touch budgets or other campaigns.
   **Ad set full (owner asked on 1 Jan 2027 that the daily boost must not stop again):** when one of the two ad sets holds
   45 or more ads, or `create_ad` fails with error_subcode 2490588 (50-ad limit), replace that ad set yourself:
   first check with `get_adsets` that another run has not already done it; **pause the full ad set first**, then `create_adset`
   in campaign 52619801881795 with the same name plus a number, POST_ENGAGEMENT, IMPRESSIONS, ON_POST, promoted_object
   page_id 102371355018489, status ACTIVE, targeting copied from the full one (same platform only) and **daily_budget equal to the one it replaces**
   (15000 = ₹150 now). Never more than one active ad set per platform, so the total stays ₹300/day.
   Create the ad there, put the new ID in "Fixed facts", commit, push. Do not delete or archive old ads.
   **Daily pool rule (owner, 1 Jan 2027):** every video uploaded to @suzutravels or the Suzu Travels page goes into this pool
   without asking: daily reels, customer testimonials, shorts, trailers, long films, team uploads, 2, 3 or 4 a day. Left out are
   only (a) videos that already have an ad in another campaign and (b) videos the owner wants boosted separately or not at all,
   listed in `log/pool_skip.md`. The scheduled task "Suzu daily boost pool" looks for missed videos three times a day.
   If `create_ad` fails for any other reason, say so in the final message with the exact error.

6. YouTube: **no slot goes to YouTube since 27 Dec 2026.** The `am` and `pm` bulletins stopped on 19 Dec 2026 (4 to 160
   views each, and repeated templates put the channel's monetisation at risk); `gyaan` stopped on 27 Dec 2026 (9 uploads in a
   row at 3 to 83 views; YouTube Sunday review, `youtube/report-2026-12-27.md`). Gyaan still goes to Instagram and Facebook.
   YouTube has its own plan and task: `youtube/YOUTUBE.md`. The upload notes below are kept for reference only
   (gyaan playlist was `PLH1GlmAF1Pt8`).
   YouTube Shorts (Zapier tools, app `YouTubeV4CLIAPI`, channel Suzu Travels UCXJG81FqAOrT3tm18ka3yaA):
   `execute_zapier_write_action` action `upload_video` (tool_name `youtube_upload_video`) with `video` = URL
   (the host.sh link of reel.mp4), `thumbnail` = COVER (cover.jpg, ≤ 2 MB), `title` ≤ 95 chars Hindi
   hook + ` #Shorts`, `description` = caption with `https://suzutravels.com`, `tags` 8–12 relevant (English
   + Hindi place names, last one "Suzu Travels"), `category_id` "19", `privacy_status` "public",
   `made_for_kids` "false", `notify_subscribers` "true", `default_language` / `default_audio_language` "hi".
   Do **not** run any extra YouTube request for the AI/altered-content disclosure — the owner dropped that step on
   2026-12-11 (one upload call per reel only).

## Step 9 — log, commit, notify

* Append a row to `log/runs.csv`: date, slot, episode, topic, ig_media_id, ig_permalink, fb_video_id, yt_video_id, ad_id,
  el_credits (sum of generation costs), status (`published` / `failed` / `partial`), notes.
* Append a row to `log/visuals.csv`: date, episode, cover_bg, and all scene backgrounds separated by `;`
  (e.g. `img:keylong_snow_dawn;vid:snow_mountain_storm;…`). Step 5 reads this to avoid repeats.
* `git add -A && git commit -m "Reel <ep>: <topic>" && git push` (no co-author or tool attribution lines).
* Send the owner one short message (Hindi/Hinglish): topic, Instagram + Facebook + YouTube links, anything that failed.

## Nightly report (separate task, 22:10 IST)

1. Read `log/runs.csv`; for reels of the last 7 days collect metrics with `get_instagram_posts`
   (include_insights), `get_facebook_posts` and `get_insights` for campaign 52619801881795 (spend, reach).
2. Pause ads in **both** current ad sets, Instagram and Facebook (see "Fixed facts"), for reels older than 48 h, and report the spend
   and reach of each platform separately (`get_insights`, breakdown publisher_platform): they should be about equal. If today's reels have no ad, or the campaign
   spent nothing today, put that in the **first line** of the owner's message with the reason (full ad set, empty ad wallet,
   rejected ad). Also say when the ad wallet (`get_account_info`, funding_source_details) is below ₹1,000.
3. Write `log/report-YYYY-MM-DD.md`: per reel views, reach, likes, comments, shares, saves; spend and cost per
   engagement; best and worst topic/slot; followers change. Commit and push.
4. **Every night: rewrite `log/daily_brief.md`** (overwrite it; the reel runs read it in Step 1 the next day). Keep it
   short and specific, based only on the numbers just collected: header line "For: <tomorrow's date> · Based on:
   report-<date>.md"; **What is working** and **What is not working** (3–4 bullets each, with the reel and its views,
   shares, shares per 1k reach); **What to do tomorrow** with one concrete bullet each for am, pm and gyaan (name
   tomorrow's gyaan pillar by weekday), plus any rule for every slot; **Audience asks** (content ideas or questions from
   comments). Suggest angles and formats, never invent facts; the reel run still researches and verifies everything.
   Commit it together with the report.
5. Sundays: add a weekly analysis — which slot/topic types win, what to do more/less next week (write it into
   `log/strategy.md` so the reel runs read it in Step 1), and whether organic reach is strong enough to suggest
   lowering the ₹300/day budget (only *suggest*; the owner changes budgets).
6. Growth checks (owner's goal, 14 Dec 2026: grow @suzutravels, the FB page and YouTube with useful + fun content):
   per slot (am / pm / gyaan) and per gyaan pillar, shares per 1,000 reach and saves per 1,000 reach; follower
   change; name any reel that got 3,000+ views and 50+ shares in its first 6 h as a candidate for an extra boost
   (suggest only). List comments that ask a question (trip, price, booking, travel agents) so the team can reply —
   never reply automatically. Sundays: a gyaan pillar weak for 4 weeks (under half the series' average shares) →
   replace it in RUNBOOK "Slot gyaan" with a new pillar and say so.
7. Send the owner a short summary message. If a Meta or ElevenLabs connection is failing, say exactly what to reconnect.
