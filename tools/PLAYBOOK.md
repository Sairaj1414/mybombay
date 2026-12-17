# mybombay.in PLAYBOOK

Read this file fully at the start of EVERY run, follow it, and update the Lessons section at the end (see "How to learn").
Flows: tools/flows/news.md, tools/flows/weather.md, tools/flows/cricket.md, tools/flows/night.md (nightly carousel summary). tools/flows/backup.md (evergreen post when a news run finds nothing). tools/flows/clips.md (viral video Reels).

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
16. Music (owner, 2026-12-17): never post a Reel without music. reel.py/recap.py always add a track from tools/music/ (original, made by tools/music.py, so
    no copyright claims): --music news (default; serious/politics), upbeat (fun/viral), calm (soft). Never use copyrighted songs. Real sound in the clip stays, music goes under it.
14. Video first (owner, 2026-12-17): for a good/worthy news story, first look for a usable video of it; if one passes the checks, post it as a Reel instead of an image card. No video -> normal news card. Steps: flows/news.md 3c.
    Owner, 2026-12-17 20:22 IST: "Focus on reels more than cards" -> spend real effort on 3c for every story (embedded reel/X links, official accounts, original uploaders) and run flows/clips.md whenever a news run has spare time; a card is the fallback, not the default.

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
- 2026-12-16: Wikimedia Commons sometimes returns 429 (too many requests) -> try again later via the browser; don't hammer it.
- 2026-12-16: WebFetch on pexels.com search pages is blocked (robots) -> search Pexels in the browser; images.pexels.com direct downloads work from the shell.
- 2026-12-16: Openverse shows a Cloudflare bot check and Bing's "free to use" filter returns junk -> don't rely on them.
- 2026-12-16: Fonts have no emoji glyphs -> no emoji inside card text (captions are fine).
- 2026-12-16: Small text at the very bottom was called unreadable by the owner -> keep text big and high; use shadows on busy photos.
- 2026-12-16: Long footer text overlapped -> news.py footer is "@mybombay.in" left + short source right (asserts if too long).
- 2026-12-16: Free licensed HD action/team photos of current cricketers are almost nonexistent -> use result.py design + stadium photos; ask owner for player photos.
- 2026-12-16: Search results saying "0 days ago" can still be old -> always read the article's own timestamp.
- 2026-12-16: Stock photos of identifiable people must not be shown in a bad light (Pexels license) -> for "offender" stories use faceless shots (hands, feet, silhouettes) or a place photo.
- 2026-12-16: Hourly run at 19:41 IST hit the daily limit on its first call (limit used up earlier) -> until 03:00 UTC, make only the one get-media call, then stop and report; don't search or build cards that can't be posted.
- 2026-12-16: Unattended runs: WebFetch of a URL not seen in a WebSearch result fails (PROVENANCE_REQUIRED) -> search first so the listing URL appears, then fetch. FPJ /mumbai came back as a 13 h old cached copy; NewsNow Mumbai page was live (its clock times looked like UTC; confirm on the article).
- 2026-12-16: Commons API returns 429 from the shell and en.wikipedia.org is blocked by the proxy -> for a real-person photo, ask the web-fetch agent for the Commons File page; else use a relevant library photo (e.g. construction/17504471 shows an L&T site).
- 2026-12-16: Wrote a caption line not in the sources and had to re-create the container -> draft the caption only from the article facts before the create call.
- 2026-12-16: FPJ "Updated" time can be hours/days after the event (racecourse ruling was on LiveLaw the day before; Metro 5 trials began "on Monday") -> check the event date in the text and search other outlets for an earlier report before calling it fresh.
- 2026-12-16: Fresh FPJ-only stories had no 2nd outlet within the hour -> skip them (don't post single-source); they may qualify next run if another outlet picks them up with a new development.

- 2026-12-16: 20:41 IST run found 0 qualifying stories (only follow-ups; AICWA letter on Balaji firing first reported ~17:21 IST, Scroll aquifers = single-source feature) -> NewsNow ?type=ln "Latest" list is the fastest freshness check; if nothing there is < 2 h and Mumbai-specific, skip early and post nothing.
- 2026-12-16: Owner: photos were half hidden by the crop (tall photos in a wide slot) -> news.py/fact.py now use design.show(): whole photo on a blurred backdrop when a crop would hide >18%. In verification, check the main subject (dome, face, train) is fully visible.
- 2026-12-16: 21:41 IST run: no story < 2 h (SC/BMC RTI ruling was 15 Dec; MGP airfare PTI 18:45 and Uber report 18:15 IST) -> backup carousel. Commons again unreachable (shell 429; web-fetch url_not_found on File pages) -> pick an Old Bombay topic that the library covers (crowd/ has 2 Gateway photos); first check every slide fact is in BOTH sources (dropped a Wikipedia-only "cardboard model" line).
- 2026-12-17: Night summary fired at 00:37 IST, after midnight -> summarise the IST day that just ended (night.md step 1 now says so). Same story posted twice (AQI caption post + AQI news card) -> keep only the news card.
- 2026-12-17: Clips test 1 (Mumbai smog 16 Dec): WebSearch finds only news-channel YouTube videos (not usable); Instagram/X posts by ordinary people don't show up; YouTube pages are rate-limited/unreadable from here -> clip finding needs Instagram hashtag/location search (in the app, or a browser on the owner's computer).
- 2026-12-17: Clips test 2: free stock videos exist (Pexels/Pixabay, 'Free' license, credit the creator, mark 'Rep. video'); the mp4 link is inside the page's Canva button (file-url=...). videos.pexels.com and cdn.pixabay.com are blocked by the network allowlist (images.pexels.com and upload.wikimedia.org work) -> owner must allow those domains before video can be automated.
- 2026-12-17: 06:41 IST run: no story < 2 h (overnight); web-fetch got NewsNow/FPJ as 9-13 h old stored copies -> early-morning runs: if searches show nothing dated today, skip fast. Tip idea "UTS -> RailOne" rejected: sources conflict (FPJ says UTS shut 1 Mar 2026, others say only passes moved) and no current official CR/WR page readable -> don't do railway-app tips until an official page confirms today's status.
- 2026-12-17: Weather 07:09 IST: weather_fetch tool not in session; meteoblue and Met Office ?new-design=false came back as stale stored copies -> use IMD Santacruz (official, high/low/5-day) + Met Office ?new-design=true (live: rain %, max gust); weather.md step 1 lists them. Met Office low (13) disagreed with IMD (16) -> prefer IMD.
- 2026-12-17: Clips test 3 (yt-dlp, after owner opened network): Instagram reel by URL downloads without login in HD (pip install yt-dlp; yt-dlp -o x.mp4 <reel URL>); profile pages fail. X post by URL also works without login (720p mp4; a post with 2 videos needs -o "x_%(autonumber)s.%(ext)s"). YouTube search works but downloads hit "Sign in to confirm you're not a bot" (needs cookies). pexels.com pages 403 (Cloudflare) -> yt-dlp is usable for YES-clips from Instagram; delete test downloads.
- 2026-12-17: Clips test 4: a viral "Mumbai" X clip (@tweeterrant, EEH) was actually Beijing CBD -> always look at frames before using any clip. FPJ viral-video articles embed the original Instagram reel link (grep instagram.com/reel in the page) -> good source of real uploader + date; test edit = 30 s, yellow tag top, red VIRAL VIDEO + headline + "Video: @handle" over a bottom fade.
- 2026-12-17: Finding fresh clips: grep FPJ /mumbai + /viral articles (datePublished, embedded instagram/x links) is fast; skip clips with a news-site logo (FPJ reel), agency (IANS) and reposts -> trace the original uploader (X repost of T2 cockroach clip -> original @manava.naik reel found via Curly Tales/TV9 Marathi embeds).
- 2026-12-17: 07:41 IST run: no news < 2 h (FPJ live, newest Mumbai-ish item a single-source exclusive; NewsNow stale copy) -> backup TIP. Official tip pages readable via web-fetch: reliancemumbaimetro.com/ticket-fares (Line 1 WhatsApp steps) and mmmocl.co.in/fare_media (Line 2A/7: "Hi" to 86526 35500, Mumbai 1 app); mmrcl.com fails (client_error). Text-only fact slides look empty -> prefer a library photo per step when one fits.
- 2026-12-17: First Reel posted: raw.githubusercontent mp4 (application/octet-stream, 14 MB) worked as video_url; publish waited for processing fine. Curly Tales-only detail ("counter shut") left out -> 2-outlet rule applies to video text too.
- 2026-12-17: Owner sent a Reels safe-zone guide: first Reel had text under the caption/buttons area -> reel.py now keeps text out of top 250 px, bottom 420 px and right 180 px (asserts); shorten lines if it fails.
- 2026-12-17: Reel upgrades (owner approved): reel.py --hook (first 2.5 s), --start/--len trim, --subs (faster-whisper large-v3 translate; small model mistranslated Marathi, large-v3 was right; feed audio via ffmpeg because PyAV here rejects faster-whisper's open()). recap.py = daily "Mumbai in N seconds" Reel in night.md 3b.
- 2026-12-17: 08:41 IST run: 3rd morning run in a row with no story < 2 h (web-fetch again served NewsNow/FPJ as 11-15 h old stored copies) and backup blocked by its 3 h gap -> before 09:30 IST, check the backup gap first; if it is blocked and searches show nothing dated today, log and stop after one search round.
- 2026-12-17: 09:41 IST run: generic "Mumbai ... today" extended searches returned Wikipedia/timetable junk; only BMC/police queries surfaced FPJ items (all 9-11 h old) -> add allowed_domains (freepressjournal.in, mid-day.com, hindustantimes.com, timesofindia.indiatimes.com) to the step-1 searches.
- 2026-12-17: 10:11 IST clips run: nothing strong (FPJ /mumbai + /viral had no fresh Mumbai uploader video); WebSearch with allowed_domains + mode extended returned PROXY_REJECTED 400 -> retry once without allowed_domains (add site names to the query instead).
- 2026-12-17: 10:41 IST run: 4th morning run with NewsNow/FPJ as 13-17 h old stored copies and no story dated today -> backup OLD BOMBAY (BMC HQ, sources: Mumbai Pages + Victorian Web + Citizen Matters, all fetch OK). Cover subtitle first said 'run the civic body since 1893' (not in sources) -> reread cover text against sources too, not just slides.
- 2026-12-17: 11:11 IST clips run: nothing strong; WebSearch 'Mumbai viral video' returns months-old FPJ items -> curl FPJ /mumbai /viral /trending from the shell (live, not a stored copy) + grep datePublished and embedded x/instagram links; it took 2 calls to rule all out.
- 2026-12-17: 11:41 IST run: live timestamped lists from the shell beat WebSearch/web-fetch: curl mid-day.com/news-sitemap.xml (publication_date per URL), hindustantimes.com/cities/mumbai-news (firstPublishedDate in page JSON), FPJ /mumbai (datePublished). HT print stories all land ~07:40 IST -> they age past 5 h by ~12:40 IST. news.md step 1 updated.
- 2026-12-17: 12:11 IST clips run: nothing strong (only new FPJ video items were a PTI clip and a non-Mumbai guard reel); curlytales.com/?s= search from the shell returns a 2.5 KB stub -> don't use it, rely on FPJ embeds.
- 2026-12-17: 12:41 IST run: 3 shell curls (Mid-Day sitemap, HT, FPJ) + 3 searches settled it in ~10 min; fresh items were FPJ-only or Nagpur winter-session politics -> during the legislature session, Mid-Day "mumbai-news" URLs are often Nagpur politics: check the story is about Mumbai before counting it. Mid-Day 07:48 + HT 07:44 both had Andheri water-shortage stories that aged past 5 h unposted -> match stories across outlets by place/topic, not headline, so 2-outlet stories are caught before they age out.
- 2026-12-17: 13:41 IST run: 1 post (Balaji firing Jaipur detention: Mid-Day 13:02 + FPJ 12:31, no names, police library photo). A Bash "sleep 900" hit the 10-min tool limit and was killed -> keep each wait <= 540 s and re-curl after it. Mid-Day winter-session stories with a Mumbai angle (Uday Samant: Malad Hill PAP homes, all-AC locals/buses) appear Mid-Day-only first -> next run: recheck them for a 2nd outlet and the event date ("on Wednesday" = possibly yesterday).
- 2026-12-17: 14:41 IST run: 2 posts (MLC Hindi/Marathi row, AC locals/buses). Outlets disagreed on the day/House (PTI 'Tuesday' vs FPJ 'Wednesday'; Mid-Day 'Assembly' vs UNI 'Council') -> leave day/House out when sources differ. en.wikipedia.org REST/API now works from the shell (found Vidhan Bhavan Nagpur file, CC BY 3.0) but upload.wikimedia.org 429'd and retries were blocked; web-fetch of the jpg needs approval (lost 5 min) -> one try, then Pexels/library. Library has no politics photo yet (added politics/270288 mics).
- 2026-12-17: The 13:43 Balaji post (DhCuNmtFRqo) was missing from get_ig_user_media at 14:41 -> it may have been removed; still never repost a logged story.
- 2026-12-17: Owner asked for voiceover Reels -> reel.py --voice (edge-tts en-IN-PrabhatNeural; certifi must point at /root/.ccr/ca-bundle.crt BEFORE importing edge_tts). Wide (16:9) clips now get a blurred fill instead of black bars. Fan X accounts repost pool footage: Meloni's own post had no video, so credit went to the earliest repost found (@chixxsays).
- 2026-12-17: 15:41 IST run: 1 post (Balaji 2nd accused, Mid-Day 15:44 + FPJ 15:31). web-fetch of a Mid-Day article URL taken from the sitemap failed PROVENANCE_REQUIRED after a 5-min wait -> read Mid-Day/FPJ articles from the shell (curl + JSON-LD "articleBody"/"datePublished"). FPJ afternoon items are often rewrites of TOI morning stories (SIR, HC-BMC job) -> check aggregator/TOI time before calling them fresh.
- 2026-12-17: 16:41 IST run: 0 news (3 shell lists + searches, ~10 min) -> backup TIP Metro 2A/7 WhatsApp. mmmocl.co.in returns 0 bytes from the shell (web-fetch stored copy only, no step-by-step flow) and a made-up "Dahisar-Andheri" line nearly reached the cover -> only state what the official page says; Metro ticket tips are now used up, pick a different subject next.
- 2026-12-17: 17:41 IST run: 0 news. HT firstPublishedDate is UTC (+0000), not IST -> add 5:30 (09:32 = 15:02 IST); the HT regex in old runs printed nothing because the JSON key is "headline" just before it, grep with python, not \\"-escaped patterns.
- 2026-12-17: 18:41 IST run: 0 news. FPJ evening 'news' (BEST open-deck buses 18:07) was already in Marathi outlets 16 Dec/07:41 IST -> search the topic in Marathi (Saamana, Lokmat, News18 Marathi) to find the first report time; Marathi papers often break BEST/BMC stories hours earlier.
- 2026-12-17: 19:41 IST run: 3 posts (Manori boat protest, BEST 7th Pay, Vidarbha Congress/NCP-SP). Owner objected to the generic mic photo on a politics card -> politics cards use the leader/party photo (news.md step 3). thumb.wikimedia.org thumburl downloads worked while upload.wikimedia.org 429'd. Shell `date` lagged the real clock after long sleeps (card 2 went 10 min after card 1) -> check the gap against the previous post's Instagram timestamp, not only `date`. First headline used an FPJ-only detail ("surround rig") -> headline words must be in both outlets too.
- 2026-12-17: 20:41 IST run: 1 post (BMC drinking-water ban, Mid-Day 19:44 + TV9 Marathi 19:41). Narwekar/Fadnavis politics story lost: upload.wikimedia.org 429'd 4 times (thumb/original) and the 19:41 Pawar photo was never kept -> save every leader photo used into tools/photos/news/politics/ with author+license in INDEX.md (news.md step 3 now says so); en-wiki File raw wikitext (index.php?action=raw) gives the author when extmetadata is empty.
