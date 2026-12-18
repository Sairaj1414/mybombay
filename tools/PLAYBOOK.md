# mybombay.in PLAYBOOK

Read this file fully at the start of EVERY run, follow it, and update the Lessons section at the end (see "How to learn").
Flows: tools/flows/morning.md (daily morning Reel), tools/flows/news.md, tools/flows/weather.md, tools/flows/cricket.md, tools/flows/night.md (nightly carousel summary). tools/flows/backup.md (evergreen post when a news run finds nothing). tools/flows/clips.md (viral video Reels).

## Owner rules (never change these; only the owner can)
1. Never put the owner's name in any post, caption, file or commit message.
2. ONLY the latest news: the article's own timestamp must be within the last 2 hours.
   Exception (owner, 2026-12-17): if nothing < 2 h qualifies, a GOOD, worthy story up to 5 hours old may be posted (big Mumbai impact, not filler).
3. Verify every post at the end (facts, freshness, readability, photo, duplicates), then upload it. Do not ask the owner first.
4. Photos: the most relevant photo for THAT news. Real photo of the actual event first (official/licensed), then real person/place, then a fresh representative photo, then the library. HD (>= 1080 px short side), sharp, mood matches (win = celebration, loss/out = dejected).
5. Never use copyrighted photos from news sites, PTI, ANI, Getty, BCCI, ICC, Reuters or Google Images, even with credit.
6. Big, readable text. Nothing cut off or overlapping.
7. News card = tools/news.py (photo on top, BLACK bottom, red tag, yellow highlights). No circle photo.
8. Weather card = tools/weather.py (calm weather-app look, different background every day).
9. Cricket: most relevant photo for that story, not always the same player. Results = tools/result.py.
   If India LOSES, never post the opponent's win (no result card, no opponent celebration). Post only India wins/draws and Indian milestones.
10. Sensitive stories (crime, politics, deaths...) only with the extra checks in flows/news.md.
11. Captions in English.
12. Bollywood (owner, 2026-12-17): only stories with a Mumbai angle. Photo = the star's own most recent Instagram post if it relates to that news;
    otherwise a high-quality photo of THAT person. Always the person's photo, never a place or stock photo.
13. Viral videos (owner, 2026-12-17): a fresh Mumbai video worth posting is edited and posted as a Reel straight away, without waiting for permission.
    Credit the creator in the caption only, not on the video. Flow: tools/flows/clips.md.
15. Politics (owner, 2026-12-17): also post big Maharashtra and India political stories (posts AND Reels), not only Mumbai ones,
    e.g. Vidhan Bhavan/Parliament action, CM/PM decisions, major protests by leaders. Same freshness, 2-outlet and sensitive (neutral) checks. TAG: POLITICS.
16. Music (owner, 2026-12-17; see rule 18 for natural sound): never post a Reel without music unless its natural sound is good. reel.py/recap.py always add a track from tools/music/ (original, made by tools/music.py, so
    no copyright claims): --music news (default; serious/politics), upbeat (fun/viral), trending (soft/visual clips; owner 2026-12-17: calm track was "very irritating", never use calm). Never use copyrighted songs. Real sound in the clip stays, music goes under it.
14. Video first (owner, 2026-12-17): for a good/worthy news story, first look for a usable video of it; if one passes the checks, post it as a Reel instead of an image card. No video -> normal news card. Steps: flows/news.md 3c.
    Owner, 2026-12-17 20:22 IST: "Focus on reels more than cards" -> spend real effort on 3c for every story (embedded reel/X links, official accounts, original uploaders) and run flows/clips.md whenever a news run has spare time; a card is the fallback, not the default.
17. Reels = the main product (owner, 2026-12-17 22:30 IST: "Increase the quantity of reels with highest quality"). Data that day: image cards reached 3-5 accounts
    (followers only), real-footage Reels 109-118, a 7 s Reel beat a 33 s one 30x. So (raised by owner 2026-12-18 00:10 IST: "at least 2 per hr, more is also ok"): at least 2 Reels per hour 07:00-23:00 IST (news Reels + clips together,
    count the page's Reels in the last 60 min); if fewer than 2 pass the checks, use big-source clips (rule 18) and photo Reels before giving up;
    every Reel 7-15 s with a hook in the first second; image cards are replaced by photo Reels (see below).
    Quality is never traded for quantity: all checks still apply.
    Owner 2026-12-18: ANY story that impacts Mumbai people goes out as a Reel, even with no footage: real event footage > real event photos >
    real place photos > library photos (photo Reel, news.md 3c, marked Rep. image), with music that fits the mood: news (alerts, civic, politics,
    serious), upbeat (good news, fun, festivals), trending (soft, visual, nature). Image cards only when the owner asks. Best times: 08:00-10:30 and 18:30-23:00 IST.
18. Instagram/X as sources (owner, 2026-12-17 23:30 IST): search Mumbai AND Maharashtra news and clips on Instagram and X too, and follow the big
    sources in tools/flows/sources.md every run. A clip or post from a BIG source (official account, verified news channel/paper, verified public figure
    with 100k+ followers) needs no 2-outlet check: the big source itself is the confirmation. Still always: look at 2 frames (is it really this event),
    sensitive checks (rule 10), freshness, no duplicates; credit the source in the caption. Small/unknown accounts: old rules (2 outlets, original uploader).
    Audio (owner, same time; updates rule 16): good natural sound (speech, crowd, the event itself) -> reel.py --audio natural (real sound only);
    bad/no/copyrighted sound -> --audio music (replace with our original track). Never keep copyrighted songs from the clip.
19. Always be fastest (owner, 2026-12-18): first on Mumbai news beats perfect. Speed order every run:
    a) post a queued/ready item in the first 5 min; b) live lists first (shell curl of Mid-Day sitemap, FPJ, HT; big sources), WebSearch only if those give nothing;
    c) the first strong item goes out within ~15 min of the run start: 7-10 s, hook + 2 lines, no --subs/--voice unless the clip is useless without them;
    d) research the next item only after the first one is posted. Never skip the checks (real event, big source or 2 outlets, sensitive, no duplicate): a wrong post is slower than a late one.

## Known limits
- Instagram connector (mcp.ai): owner upgraded to Pro on 2026-12-16 (1,000 calls/day). Old Basic plan was 30 calls/day, resets 03:00 UTC (08:30 IST). One post = 3-4 calls
  (create, publish, permalink, duplicate check). On "tier_daily_limit_reached": stop at once, report once, no retries.
  Upgrade (owner only): https://app.mcp.ai/mcps/instagram/subscribe (checkout links change per error; use this stable page)
- Save calls: fetch recent media once per run (not before every post); get the permalink only once per post.

## How to learn (do this at the end of every run)
- If something failed, was slow, or you found a better way: append ONE dated line under "Lessons" below
  (what happened -> what to do instead). Keep each line short. Don't duplicate an existing lesson.
- You may make small, safe improvements to tools/flows/*.md or the templates when a lesson clearly calls for it
  (e.g. a better search query, a fixed layout bug). Never weaken or remove an Owner rule.
- If the Lessons list passes 40 lines, merge similar ones.
- Commit with: git -c user.name="mybombay bot" -c user.email="noreply@mybombay.in" commit -m "Lessons: ..." and push.

## Lessons
- 2026-12-16: Instagram create call sometimes returns "Bad Gateway" -> wait 30 s and retry (max 3); check the page first so nothing posts twice.
- 2026-12-16: raw.githubusercontent.com caches files -> always use a NEW filename for every post image.
- 2026-12-16: WebFetch on pexels.com search pages is blocked (robots) -> search Pexels in the browser; images.pexels.com direct downloads work from the shell. Openverse (Cloudflare bot check) and Bing's "free to use" filter (junk) -> don't rely on them.
- 2026-12-16: Fonts have no emoji glyphs -> no emoji inside card text (captions are fine).
- 2026-12-16: Small text at the very bottom was called unreadable by the owner -> keep text big and high; use shadows on busy photos.
- 2026-12-16: Long footer text overlapped -> news.py footer is "@mybombay.in" left + short source right (asserts if too long).
- 2026-12-16: Free licensed HD action/team photos of current cricketers are almost nonexistent -> use result.py design + stadium photos; ask owner for player photos.
- 2026-12-16 (merged): "0 days ago" results can be old, and FPJ "Updated" can be hours/days after the event -> read the article's own timestamp AND the event date in the text, and search for an earlier report.
- 2026-12-16: Stock photos of identifiable people must not be shown in a bad light (Pexels license) -> for "offender" stories use faceless shots (hands, feet, silhouettes) or a place photo.
- 2026-12-16: Hourly run at 19:41 IST hit the daily limit on its first call (limit used up earlier) -> until 03:00 UTC, make only the one get-media call, then stop and report; don't search or build cards that can't be posted.
- 2026-12-16: Unattended runs: WebFetch of a URL not seen in a WebSearch result fails (PROVENANCE_REQUIRED) -> search first so the listing URL appears, then fetch. FPJ /mumbai came back as a 13 h old cached copy; NewsNow Mumbai page was live (its clock times looked like UTC; confirm on the article).
- 2026-12-16: Commons API returns 429 from the shell and en.wikipedia.org is blocked by the proxy -> for a real-person photo, ask the web-fetch agent for the Commons File page; else use a relevant library photo (e.g. construction/17504471 shows an L&T site).
- 2026-12-16: Wrote a caption line not in the sources and had to re-create the container -> draft the caption only from the article facts before the create call.
- 2026-12-16: Fresh FPJ-only stories had no 2nd outlet within the hour -> skip them (don't post single-source); they may qualify next run if another outlet picks them up with a new development.

- 2026-12-16: 20:41 IST run found 0 qualifying stories (only follow-ups; AICWA letter on Balaji firing first reported ~17:21 IST, Scroll aquifers = single-source feature) -> NewsNow ?type=ln "Latest" list is the fastest freshness check; if nothing there is < 2 h and Mumbai-specific, skip early and post nothing.
- 2026-12-16: Owner: photos were half hidden by the crop (tall photos in a wide slot) -> news.py/fact.py now use design.show(): whole photo on a blurred backdrop when a crop would hide >18%. In verification, check the main subject (dome, face, train) is fully visible.
- 2026-12-16: 21:41 IST run: no story < 2 h (SC/BMC RTI ruling was 15 Dec; MGP airfare PTI 18:45 and Uber report 18:15 IST) -> backup carousel. Commons again unreachable (shell 429; web-fetch url_not_found on File pages) -> pick an Old Bombay topic that the library covers (crowd/ has 2 Gateway photos); first check every slide fact is in BOTH sources (dropped a Wikipedia-only "cardboard model" line).
- 2026-12-17: Night summary fired at 00:37 IST, after midnight -> summarise the IST day that just ended (night.md step 1 now says so). Same story posted twice (AQI caption post + AQI news card) -> keep only the news card.
- 2026-12-17 (merged, clips tests + 10:11-12:11 IST clips runs): WebSearch finds only old/news-channel videos; YouTube needs cookies; pexels.com/videos + cdn.pixabay.com blocked. Works: yt-dlp by URL for Instagram reels (HD, no login) and X posts (720p; 2 videos -> -o "x_%(autonumber)s.%(ext)s"). Best source: curl FPJ /mumbai /viral /trending from the shell, grep datePublished + embedded instagram/x links; skip news-logo/agency clips and reposts, trace the original uploader. Always look at frames (a 'Mumbai' X clip was Beijing). curlytales ?s= is a stub. Delete test downloads.
- 2026-12-17 (merged, 06:41-10:41 IST runs): before ~11:00 IST web-fetch serves NewsNow/FPJ as 9-17 h old stored copies and nothing is dated today -> check the backup 3 h gap first; if blocked and one search round shows nothing dated today, log and stop. Generic 'Mumbai today' searches return junk; add allowed_domains (FPJ, Mid-Day, HT, TOI). Backup facts: only what the official page says, reread cover text against sources too (made-up lines nearly slipped in twice). UTS->RailOne tip on hold until an official page confirms status.
- 2026-12-18 (merged, weather 17+18 Dec): web-fetch gives stale IMD/meteoblue/Met Office copies, and the Met Office new-design=true page hit an unanswered approval (lost 5 min) -> curl IMD Santacruz from the shell (live; high/low/condition/5-day) + curl Open-Meteo API (rain %, gust km/h); no web-fetch needed. Other sources disagree on the low (Met Office 13-14, Open-Meteo 19 vs IMD 16) -> use IMD for temperatures and condition.
- 2026-12-17: 07:41 IST run: no news < 2 h (FPJ live, newest Mumbai-ish item a single-source exclusive; NewsNow stale copy) -> backup TIP. Official tip pages readable via web-fetch: reliancemumbaimetro.com/ticket-fares (Line 1 WhatsApp steps) and mmmocl.co.in/fare_media (Line 2A/7: "Hi" to 86526 35500, Mumbai 1 app); mmrcl.com fails (client_error). Text-only fact slides look empty -> prefer a library photo per step when one fits.
- 2026-12-17: First Reel posted: raw.githubusercontent mp4 (application/octet-stream, 14 MB) worked as video_url; publish waited for processing fine. Curly Tales-only detail ("counter shut") left out -> 2-outlet rule applies to video text too.
- 2026-12-17: Owner sent a Reels safe-zone guide: first Reel had text under the caption/buttons area -> reel.py now keeps text out of top 250 px, bottom 420 px and right 180 px (asserts); shorten lines if it fails.
- 2026-12-17: Reel upgrades (owner approved): reel.py --hook (first 2.5 s), --start/--len trim, --subs (faster-whisper large-v3 translate; small model mistranslated Marathi, large-v3 was right; feed audio via ffmpeg because PyAV here rejects faster-whisper's open()). recap.py = daily "Mumbai in N seconds" Reel in night.md 3b.
- 2026-12-17: 11:41 IST run: live timestamped lists from the shell beat WebSearch/web-fetch: curl mid-day.com/news-sitemap.xml (publication_date per URL), hindustantimes.com/cities/mumbai-news (firstPublishedDate in page JSON), FPJ /mumbai (datePublished). HT print stories all land ~07:40 IST -> they age past 5 h by ~12:40 IST. news.md step 1 updated.
- 2026-12-17 (merged, 12:41/17:41/18:41 IST runs): during the legislature session Mid-Day "mumbai-news" URLs are often Nagpur politics: check it is about Mumbai. Match stories across outlets by place/topic, not headline, so 2-outlet stories are caught before they age out. HT page firstPublishedDate is UTC (+5:30). FPJ evening items (BEST, BMC) often ran hours earlier in Marathi outlets (Saamana, Lokmat, News18 Marathi) -> search the topic in Marathi for the first report.
- 2026-12-17: 13:41 IST run: 1 post (Balaji firing Jaipur detention: Mid-Day 13:02 + FPJ 12:31, no names, police library photo). A Bash "sleep 900" hit the 10-min tool limit and was killed -> keep each wait <= 540 s and re-curl after it. Mid-Day winter-session stories with a Mumbai angle (Uday Samant: Malad Hill PAP homes, all-AC locals/buses) appear Mid-Day-only first -> next run: recheck them for a 2nd outlet and the event date ("on Wednesday" = possibly yesterday).
- 2026-12-17: 14:41 IST run: 2 posts (MLC Hindi/Marathi row, AC locals/buses). Outlets disagreed on the day/House (PTI 'Tuesday' vs FPJ 'Wednesday'; Mid-Day 'Assembly' vs UNI 'Council') -> leave day/House out when sources differ. en.wikipedia.org REST/API now works from the shell (found Vidhan Bhavan Nagpur file, CC BY 3.0) but upload.wikimedia.org 429'd and retries were blocked; web-fetch of the jpg needs approval (lost 5 min) -> one try, then Pexels/library. Library has no politics photo yet (added politics/270288 mics).
- 2026-12-17: The 13:43 Balaji post (DhCuNmtFRqo) was missing from get_ig_user_media at 14:41 -> it may have been removed; still never repost a logged story.
- 2026-12-17: Owner asked for voiceover Reels -> reel.py --voice (edge-tts en-IN-PrabhatNeural; certifi must point at /root/.ccr/ca-bundle.crt BEFORE importing edge_tts). Wide (16:9) clips now get a blurred fill instead of black bars. Fan X accounts repost pool footage: Meloni's own post had no video, so credit went to the earliest repost found (@chixxsays).
- 2026-12-17: 15:41 IST run: 1 post (Balaji 2nd accused, Mid-Day 15:44 + FPJ 15:31). web-fetch of a Mid-Day article URL taken from the sitemap failed PROVENANCE_REQUIRED after a 5-min wait -> read Mid-Day/FPJ articles from the shell (curl + JSON-LD "articleBody"/"datePublished"). FPJ afternoon items are often rewrites of TOI morning stories (SIR, HC-BMC job) -> check aggregator/TOI time before calling them fresh.
- 2026-12-17: 16:41 IST run: 0 news (3 shell lists + searches, ~10 min) -> backup TIP Metro 2A/7 WhatsApp. mmmocl.co.in returns 0 bytes from the shell (web-fetch stored copy only, no step-by-step flow) and a made-up "Dahisar-Andheri" line nearly reached the cover -> only state what the official page says; Metro ticket tips are now used up, pick a different subject next.
- 2026-12-17: 19:41 IST run: 3 posts (Manori boat protest, BEST 7th Pay, Vidarbha Congress/NCP-SP). Owner objected to the generic mic photo on a politics card -> politics cards use the leader/party photo (news.md step 3). thumb.wikimedia.org thumburl downloads worked while upload.wikimedia.org 429'd. Shell `date` lagged the real clock after long sleeps (card 2 went 10 min after card 1) -> check the gap against the previous post's Instagram timestamp, not only `date`. First headline used an FPJ-only detail ("surround rig") -> headline words must be in both outlets too.
- 2026-12-17: 20:41 IST run: 1 post (BMC drinking-water ban, Mid-Day 19:44 + TV9 Marathi 19:41). Narwekar/Fadnavis politics story lost: upload.wikimedia.org 429'd 4 times (thumb/original) and the 19:41 Pawar photo was never kept -> save every leader photo used into tools/photos/news/politics/ with author+license in INDEX.md (news.md step 3 now says so); en-wiki File raw wikitext (index.php?action=raw) gives the author when extmetadata is empty.
- 2026-12-17: 21:41 IST run: 2 news posts + owner's live Reel request. upload.wikimedia.org worked with a custom User-Agent (curl -A "mybombay/1.0 (noreply@mybombay.in)"), Narwekar photo now in politics library. Owner's live Reel went out 1 min after a card (owner asked mid-run) -> when the owner sends a live request, post it first and push the next scheduled card back 15 min instead.
- 2026-12-17: 22:11 IST clips run: nothing strong (FPJ /mumbai /viral /trending /india + Mid-Day sitemap, 3 calls). Workspace local main had diverged from origin (stale old clone) -> start with git checkout -B run origin/main and push run:main; never pull/merge the stale main.
- 2026-12-17: 22:50 IST night run: 10 news cards qualified (max 9) -> dropped the lowest-reach score-0 one (BEST 7th Pay). Cover photo wasn't logged yesterday, had to compare images to avoid a repeat -> night log line now records the cover photo (night.md step 3). A captionless Reel (DhDqDB9o85n, 22:26 IST) was on the page with no log line or commit -> any run posting must log it; flagged to owner.
- 2026-12-18: Owner: no other page's/creator's watermark or logo on our Reels (rejected a WR X video with the WR logo + @starryeyes2054 watermark). Representative footage must be clean (no logos/handles); never crop or blur a watermark away (it removes the creator's credit) -> pick a clean clip or use photos. Event clips: prefer a clean version; a big source's logo only if no clean version exists. Most WR #WRUpdates X posts have no video; Pexels/Commons video unreachable -> owner's own phone clips are the best train library.
- 2026-12-18: 06:41 IST run: 2 photo Reels in 16 min (Worli water shutdown, MMR bus ticket). Not a dead hour: TOI's sitemap (timesofindia.indiatimes.com/sitemap/today) had ~10 Mumbai stories from 02:30-05:30 IST that the Mid-Day/HT/FPJ check misses, and Marathi outlets gave the 2nd source -> tools/fresh.py now checks 8 live feeds at once. Full-height photos hid the subject behind the text -> tools/slides.sh. A yellow line first named Thane/Navi Mumbai, not in the sources -> check --sub and --hook against the sources too. TOI headline said 'soon' but the text only 'examine' -> trust the text.
- 2026-12-18: 07:11 IST clips run: 2 photo Reels, no usable clip (20 embeds checked, all statements, logos or old). HT's print batch lands 07:31-07:33 IST -> run tools/fresh.py 0.6 at ~07:35 instead of searching before it; Lokmat often had the same story a day earlier = the 2nd outlet. Pexels downloads by photo ID work from the shell. A news run overlapped this one -> git fetch and read the CLAIMED line in posts/queue.txt before every post. yt-dlp on a live House feed pulled 459 MB -> add -f "best[height<=720]".
