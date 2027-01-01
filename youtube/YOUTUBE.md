# Suzu Travels on YouTube: runbook

Goal (owner, 19 Dec 2026): organic growth, subscribers and monetisation of the channel `UCXJG81FqAOrT3tm18ka3yaA`
(@suzutravels). YouTube has its own plan, separate from Instagram and Facebook. Publishing is fully automatic, so the
gates below replace human review: never publish a video that fails a gate.

## Why this plan (measured 19 Sep to 17 Dec 2026)

* 61,034 views: **50% from YouTube Search** (30,324), 47% from the Shorts feed. Top searches: rohtang pass (manali),
  malana village, sukhna lake, himachal pradesh ka sulphur gaon.
* Long videos gave 210 minutes in 90 days. Shorts watch time in the feed does not count for monetisation, so only
  long videos can reach the watch-hour route.
* Story Shorts of 90 to 120 s (place + story) gain most subscribers: Pushkar 24, Alha 20, Kanyakumari 18. Daily news
  bulletins got 4 to 160 views each, so since 19 Dec 2026 they are not uploaded to YouTube.
* In the niche, "Complete Tour Guide" videos of 12 to 20 min reach 90k to 5 lakh views in weeks or months; AI
  "रहस्यमयी गाँव / मंदिर" list videos mostly stay under 1,000.
* Monetisation: fan funding = 500 subs + 3,000 qualified hours in 365 days (or 3M Shorts views in 90 days). Ads from
  1 Feb 2027 = 1,000 subs + 8,000 hours (or 20M Shorts views). Subscribers are already enough.
* YouTube judges the whole channel for "generic or repetitive content". So: no templated filler, every video needs its
  own facts, structure and pictures, and real photos come before AI pictures.

## Week (IST)

| Day | Make | Length |
|---|---|---|
| Tue, Thu, Sat | **Long guide** (16:9) | 7.5 to 10 min |
| Mon, Wed, Fri | **Story Short** (9:16) | 75 to 115 s |
| Sun | **Review**: numbers, strategy, topic bank, old-video SEO | – |

घुमक्कड़ ज्ञान (21:10 task) stopped going to YouTube on 27 Dec 2026 (weak 9 times in a row), so the channel gets 1 to 2 uploads
a day, never more than 3.
Every run also does **Old-video SEO** (below) after its main job.

## Start of every run

1. If `add_repo` is missing, clone `https://github.com/sushilg5ss/suzu-reels-pipeline` directly (this works), and
   `suzu-reels-media` to `~/suzu-reels-media` the same way. `git pull`; set the git user to Sushil Kumar <sushil@suzutravels.com>. Read this file, `youtube/strategy.md`,
   `youtube/topics.md`, the last 15 rows of `youtube/runs.csv`. If today's main video is already in runs.csv, do not
   make another one.
2. ElevenLabs `account_get_usage`. Free credits = limit − used − 4,300 × days until the reset (the reels need that).
   Long needs ≤ 3,900, Short ≤ 1,200. If a long does not fit, make a Short; if nothing fits, do old-video SEO only
   and say so.

## Long guide

1. **Topic**: the first `todo` under "Long guides" in topics.md, unless something seasonal is clearly better. Check
   YouTube search for the main keyword (Zapier `youtube_find_video`, order viewCount, last 180 days, region IN), note
   what the top 5 titles and lengths promise, and cover it better.
2. **Facts**: first source is our own page (`curl` the WordPress API: `/wp-json/wp/v2/posts?slug=<slug>` on
   suzutravels.com), then check anything that changes (roads, dates, fares, permits) with WebSearch / WebFetch from
   official sites or reliable news. Write `research.md` with each number, source, date. Leave out what you cannot
   verify. Costs are ranges and "करीब". Never promise snow or an open road.
3. **Script**: 6,500 to 7,600 characters in files `parts/1.txt … N.txt`, **each at most 650 characters** (the voice then
   comes back with word timings and needs no paid transcript). Spoken, friendly Hindi as Sushil ("मैं हूँ सुशील, सुज़ू ट्रैवल्स
   से"). Part 1 = hook: a real surprising event or number in the first sentence, what the viewer gets, and one promise
   kept for the end. Then 5 to 7 topics (weather, places, road, day plan, cost, best dates, mistakes; change the set and
   order to suit the topic), last part = a comment question, share, subscribe, phone on screen. Digits for numbers. Audio tags like
   `[excited]` at paragraph starts. No banned words: 24/7, best DMC, No.1, guaranteed, most trusted.
4. **Voice**: one flow; `creative_generate_speech` per part (voice `cNM4k58MTssBgQ6BHNt7`, `eleven_v4`,
   generations_count 1). Then `creative_get_flow_run_status` with `_save_result_to_file` true until all are completed,
   and `python3 tools/voice.py EP STATUS.json`. If a part is reported without words, transcribe only that part.
5. **Photos**: `python3 tools/photos.py find EP "place" "place 2" …` gets real credited photos from our own website.
   Look at the contact sheets. At least 80% of the shots must be real photos of the exact place; at most 5 AI pictures
   from `assets/img` (the renderer labels them सांकेतिक). Never label a photo as a place or season it does not show.
   No close-up of a guest or child as the main subject.
   **Look (owner, 1 Jan 2027, every video, long or short):** read `engine/cine/LOOK.md` and use its 8 points wherever something is drawn, rendered or
   generated (detail, real textures, sky light, visible lamps, reflections, steam or mist, particles with depth, bloom and grade), add points 9 to 16 (camera, sound design, directing and more), and pass its gate.
   Real photos stay real: only grade, light dust and a slow depth move.
6. **Scenes**: write `EP/make.py` that dumps `episode.json` (see `youtube/2026-12-19-manali-january/make.py`; kinds and
   parameters are in the docstrings of `engine/long.py`). A new picture every 3 to 8 seconds; use a table, route,
   ladder or list whenever numbers are spoken. Do not copy the last guide's order of scenes or its thumbnail layout.
7. **Check**: `python3 engine/long.py EP check` (voice match ≥ 0.95), then `preview /tmp/p.jpg` and look at every tile:
   no overlaps, cut text or boxes (□), numbers equal research.md, photo matches the label. Fix and repeat.
8. **Thumbnail**: 3 variants in `thumbs`, `python3 engine/long.py EP thumb`. At most 5 big words, a bright real photo,
   true to the video. Keep the strongest as `thumb.jpg`.
9. **Render**: `python3 engine/long.py EP all` (about 5 min; run in the foreground with a 600000 ms timeout). Gates:
   1920×1080, 7 to 11 min, loudness −16 to −13 LUFS, 10 sampled frames look right.
10. **Publish**: `tools/host_big.sh FILE <episode>` for thumb.jpg and long.mp4 (filebin links live 15 min, so upload at once; if filebin
    is down it uses GitHub Pages by itself), then Zapier
    `youtube_upload_video`: public, category 19, made_for_kids false, languages hi, notify true.
    * Title ≤ 95 characters: the searched keyword in English first, then the Hindi promise
      ("Shimla in January 2027: बर्फ़, 4 दिन का प्लान और ख़र्च | Shimla Tour Guide").
    * Description: 2 keyword lines in Hindi and English, chapters from `chapters.txt`, key facts, links to our page(s),
      the comment question, subscribe link, +91 70874 88961, sources, AI note, photo credits, 3 hashtags.
    * 15 to 18 tags: exact search phrases in English and Hindi, last one "Suzu Travels".
    * Add it to playlist "Complete Travel Guide" `PLAqVbO_xBpZ8`.
    * **If the upload call times out, look at the uploads playlist first** (UUXJG81FqAOrT3tm18ka3yaA); never upload twice.
    * After 3 minutes read the video back: public, no rejectionReason, right duration and thumbnail.

## Story Short

The 8 look points in `engine/cine/LOOK.md` apply to every scene of a Short too.

Use the 9:16 engine (`engine/render.py`, RUNBOOK.md Steps 3 to 7), folder `episodes/YYYY-MM-DD-yts/`,
`"series": "bharat-darshan"`, `"brand": ["भारत", "दर्शन"]`, `"ticker": []`, music `travel_upbeat.mp3`.

* Topic from "Story Shorts" in topics.md: a place people already search + one true, surprising story whose proof can
  still be seen. 220 to 300 words, a real story arc: question → build-up → twist → what stands there today → comment
  question. The first 2 seconds must show and say the strangest thing. No booking line in the voice.
* Legends are told as "मान्यता है"; history needs two sources. Nothing that mocks a religion, caste, region or person.
* 2 new images at most plus real photos (crop to 9:16). Duration gate for this slot: 75 to 115 s.
* Title: story hook + searched place name in Hindi and English + `#Shorts`, ≤ 95 characters. Add it to the playlist
  "Bharat Darshan" `PLR1hY-40f8ao`. YouTube only; do not post it to Instagram or Facebook.
* In the description link the matching long guide if there is one.

## Old-video SEO (every run, 5 videos)

Take the next 5 from `youtube/old_videos.csv` with status `todo`. (Sunday: refill it with the uploads playlist, most
viewed first.) Read the video's current snippet, save it to `youtube/metadata_backup.jsonl`, then `videos.update`
(part=snippet; send title, categoryId, defaultLanguage, description and tags together, because missing fields are erased):
* remove every phone number except +91 70874 88961; add the subscribe link and website;
* describe what the video really shows, add 10 to 14 search tags, at most 3 hashtags, category 19;
* **change a title only** when it has no place name or says just "Episode 8" or a date, and never on a video that
  got more than 200 search views in the last 90 days;
* never delete or hide a video, never change thumbnails of old videos, never add facts you have not checked.

## Sunday review

With Zapier `youtube_make_api_get_request` on `https://youtubeanalytics.googleapis.com/v2/reports` (ids channel==MINE):
1. last 28 days vs the 28 before, by `creatorContentType`; 2. top videos with averageViewPercentage and
subscribersGained; 3. `insightTrafficSourceDetail` for YT_SEARCH (top 25 terms); 4. **monetisation meter**: hours of
`videoOnDemand` in 365 days / 3,000 and / 8,000, and subscribers.
Write `youtube/report-YYYY-MM-DD.md` and update `youtube/strategy.md` (do more / do less, from data only). Add new
search terms that bring views as topics. Rules: a long guide under 25% average viewed → stronger hook and shorter
intro next time; a Shorts theme weak in 4 tries → drop it; a guide above 1,000 views in 7 days → make 2 sibling
guides. List questions from comments for the team; never reply automatically.

## Log and report

Append to `youtube/runs.csv`: date, type (long|short|review), episode, topic, main_keyword, video_id, credits, status,
notes. Mark the topic `DONE <date> <video_id>` and add 1 new researched topic. Commit and push (no attribution lines).
Do not commit mp4, mp3 or photos of the episode. Final message to the owner: simple Hinglish, max 6 lines.

## Never

Post to SuzuCart / Suzu Technology; buy views, subs or ads; reply to or delete comments; use video-generation models; use
copied footage or music (only `assets/music`); show an AI picture as a real live update; publish two long guides on one
day; change scheduled tasks; add any Claude or Anthropic attribution anywhere.

**No other travel companies (owner's rule, 2026-12-23):** never name, tag, show or link another travel agency, tour
operator or travel-booking company in a video, title, description, tags or sources, not even as a source credit, unless
the owner says that company has approved it. Use government, news or Wikipedia sources instead; if only a travel
company has a fact, leave it out. Remove such names from old descriptions during old-video SEO.
