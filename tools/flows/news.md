# NEWS flow (hourly): up to 4 fresh Mumbai news cards: first one as soon as it is ready, then the rest about 15 min apart
MOST Reels use the story style (owner rule 20): choose and check the story here, then make it with tools/flows/story.md instead of slides.sh/reel.py.

SETUP
- Current time in Asia/Kolkata first (current_time tool, or `TZ=Asia/Kolkata date`).
- Fresh containers lack tools: `pip install -q --break-system-packages yt-dlp edge-tts` before the first download or story.py.
- Queue first (READY civic notices: also check the civic body's own X post, rule 18): posts/queue.txt holds Reels prepared at night and "# READY ... needs a 2nd outlet" Reels from earlier runs (recheck each with fresh.py 6 "<keyword>"; post if confirmed and not past its stale-after time). Any line with post_after (IST) in the past and not marked POSTED -> post it now (clips.md step 5, caption from its file), mark the line "POSTED <permalink>", log it, then go on.
- Other runs overlap (clips :11, morning): `git fetch` again before building and before posting; skip anything marked CLAIMED in posts/queue.txt by another run, and push your own '# CLAIMED by <run>: <item> ~HH:MM' line first.
- Read posts/news-log.txt (one line per handled story: date | headline | source URL | article time | photo source).
- Call instagram_get_ig_user_media for "me" ONCE (fields caption,timestamp). Never repost a story in the log or on the page, even reworded.

1. FIND FRESH STORIES
- WebSearch mode "extended": "Mumbai news today", "Mumbai BMC today", "Mumbai police today", "Mumbai local train today", "Mumbai traffic today" (put outlet names in the query, e.g. "freepressjournal mid-day"; allowed_domains with mode extended gets PROXY_REJECTED; plain queries return Wikipedia junk). Also WebFetch newsnow.com/us/World/Asia/India/Mumbai (live, best fresh list), freepressjournal.in/mumbai and mid-day.com/mumbai-news (search for them first so the fetch is allowed; FPJ may be a stale cache).
- START HERE: python3 tools/hot.py (national/state stories trending in Mumbai) + python3 tools/fresh.py 5 (TOI, Mid-Day, FPJ, IE, HT, Loksatta, Prahaar, TV9: all live, IST times; TOI city stories land 02:30-05:30 IST). For the 2nd outlet search the topic in Marathi.
- Morning print items (Loksatta URLs with -print-news-, HT 07:4x, Mid-Day 08:xx): first `python3 tools/fresh.py 48 "<marathi|english keyword>"` to find an earlier report; most are yesterday's news.
- Breaking item on one outlet only: WebSearch it in Marathi once; Lokmat live blog (curl, strip tags, grep) and News18 Marathi often carry it first.
- One search per run for Mumbai sports news (Mumbai Indians, Wankhede, Mumbai Ranji team): the feeds above show it late.
- Fastest live check (shell curl, not stored copies): mid-day.com/news-sitemap.xml (grep /mumbai + publication_date), hindustantimes.com/cities/mumbai-news (firstPublishedDate, in UTC: add 5:30), freepressjournal.in/mumbai (datePublished). Do this first; skip searches if nothing is fresh. HT: the headline sits up to ~3000 chars BEFORE each firstPublishedDate. Read article text from the shell too (JSON-LD "articleBody"); web-fetch of sitemap URLs can fail PROVENANCE_REQUIRED.
- Stock market stories: wait for the 15:30 IST close and use closing figures from 2 outlets; intraday 'lakh crore lost' numbers often halve by the close.
- Read articles with python3 tools/article.py <url> ... (time, text, embedded reel/X links).
- TOI page empty from the shell: curl -A "Mozilla/5.0 (Linux; Android 10)" the same URL with articleshow -> amp_articleshow and read "articleBody".
- Official Instagram photo/carousel posts (rules, notices, schedules): yt-dlp --ignore-no-formats-error -J <post URL>, curl each entry's last thumbnail and read the slides. Facts only, don't reuse their graphics.
- Open each article; keep it only if its published/updated time is within the last 2 hours IST. No time shown = skip.
- Nothing < 2 h qualifies -> one GOOD story (big Mumbai impact: court/BMC/railway/airport action affecting many people; not filler) up to 5 h old is allowed (owner rule 2 exception). Log "5 h window". Try this before the backup flow.
- Instagram/X (owner rule 18): check the big sources in flows/sources.md and search "Mumbai news today" / "Maharashtra news today" with x.com / instagram in the query. A post by a big source counts as confirmed (no 2nd outlet needed); its video goes to 3c.
- Politics (owner rule 15): big Maharashtra/India political stories also qualify (search "Maharashtra politics today", "Vidhan Bhavan today", "Parliament today"); neutral facts only.
- Must be about Mumbai or Maharashtra (rules 15, 18) and confirmed by a big source's own post (rule 18) or 2 trusted outlets (PTI, ANI, TOI, HT, Mid-Day, Indian Express, FPJ, Mumbai Live, official BMC/police/railway). Facts from the articles only. No rumours.
- An older ongoing story only if a genuinely new development is < 2 hours old; the card is about that development.

2. SENSITIVE STORIES (crime, police/court cases, politics, religion, caste, accidents, deaths, disasters, minors): post only if ALL pass, else skip
- Accused named only if police/court named them officially and 2 outlets report it; "accused"/"allegedly", never "guilty" unless convicted.
- Never name/show victims, minors or their families. No graphic details.
- Politics: neutral facts and who said what; no opinion or slant.
- Religion/caste: official facts only; skip anything inflammatory.
- Deaths/accidents: official numbers, respectful tone, no light emojis, no comment question.

3. PHOTO (fresh for every story)
 a) Real photo of THIS event from an official source that releases photos for media use (BMC, Mumbai Police, CR/WR, CMO Maharashtra, DGIPR, MMRDA, PIB, or the organisation's own press release). Highest resolution, shows this exact event, >= 1080 px preferred (never < 800). Credit "📷 <Source>".
 b) Real photo of the person/place (Wikimedia Commons, author + license credited).
    Find the file from the shell: curl en.wikipedia.org/api/rest_v1/page/summary/<Title> (lead image) + en.wikipedia.org/w/api.php?action=query&titles=File:<name>&prop=imageinfo&iiprop=url|size|extmetadata (author/license). upload.wikimedia.org often 429s: send a User-Agent (curl -A "mybombay/1.0 (noreply@mybombay.in)"); one try, then go to c)/d).
 c) Fresh representative photo for this story from Pexels/Unsplash via the browser (Pexels download: https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=2000), >= 1080 px. Save it into tools/photos/news/<topic>/. Mark "Rep. image".
 d) Library: tools/photos/news/<topic>/ (INDEX.md) or tools/photos/weather/*. Mark "Rep. image".
 POLITICS (owner, 2026-12-17): use a photo of the leader/party in the story (b: Commons; Indian govt PIB/ministry photos are GODL-India, credit "File photo"), never the generic mic photo. Fetch via the thumburl (thumb.wikimedia.org, iiurlwidth=1600 in the imageinfo call): it works when upload.wikimedia.org 429s.
 Save every leader/party photo you use into tools/photos/news/politics/<name>.jpg and add a line (person, author, license) to tools/photos/news/INDEX.md, so the next politics story still has a photo when Wikimedia 429s.
 Never news-site/agency photos. Never a different person/event passed off as this one. No faces of accused, victims, minors. Nothing fits = skip.

3c. VIDEO FIRST (owner rule 14): for every story that passes steps 1-2, BEFORE the photo/card, look for a video of THIS event:
 the organisation's own post (BMC, Mumbai Police, CR/WR, MMRDA, airport...) or an ordinary person's original post, found via the articles' embedded
 instagram.com/reel/ or x.com/.../status/ links (grep the page) or the official accounts. X post from an embed: curl -A "Mozilla/5.0" api.fxtwitter.com/<handle>/status/<id> gives time + media URLs. Same rules as flows/clips.md steps 1-4: original uploader
 only, never a news-site/channel/agency logo, look at 4 frames (really this event), every line in 2 outlets, sensitive checks.
 Found -> make a Reel with tools/reel.py using the story's TAG (not "VIRAL VIDEO") and post it as REELS (clips.md step 5; caption credits "🎥 Video: @<uploader>").
 Log it in posts/news-log.txt ("REEL") AND posts/clips.txt; it counts toward the clips daily limit.
 No video clip but REAL photos of this exact event from an official source (3a) -> photo Reel: ffmpeg slow zoom on each photo (2-3 photos, ~3 s each,
 bash tools/slides.sh src.mp4 "p1.jpg|0.5" "p2.jpg|0" ...: keeps the photo above the text), then reel.py with --voice (facts from the 2 outlets).
 No video and no real event photo -> photo Reel anyway from real place photos or the library (rule 17, owner 2026-12-18: Mumbai-impact stories are always Reels; --music by story, playbook rule 16). Image card (step 4) only if the owner asks.

4. CARD (from tools/)
 python3 news.py out.png <photo> "<TAG>" "<Headline 5-9 words, *key words*>" "<summary, max 2 lines>" "<Outlet1, Outlet2 · Photo: Source | Rep. image>"  (no emoji on the card: fonts lack them)
 TAG: CIVIC, TRAFFIC, TRAIN, METRO, WEATHER, AIR QUALITY, BUSINESS, SPORTS, CITY, CRIME, POLITICS, BREAKING. Shorten and rerun if it asserts.

5. FINAL VERIFICATION (owner rule) — Read out.png and confirm: facts match; article still < 3 h old (< 6 h for a 5 h-window story); text big/readable, nothing cut/overlapping; best available photo, sharp, licensed, credited, main subject fully visible (not cut by the crop); sensitive checks pass; not a duplicate. Fix or skip.

3b. BOLLYWOOD stories (owner rule 12): same freshness, 2-outlet and sensitive checks. Mumbai angle only (civic issue a star raised, shoot/Film City/theatre news, voting, festivals, local train/Metro). No gossip, rumours, relationships, "sources say".
 Photo: the star's OWN most recent Instagram post (from their verified account, not a fan or paparazzi page) if it relates to this news -> download it with yt-dlp/instaloader by post URL, credit "📷 @<handle> (Instagram)".
 Not related -> a high-quality photo of THAT person (HD, sharp, recent look): an older post from their own account, Wikimedia Commons (credit author + license),
 or official film/brand promo material. Never a place/stock photo, never paparazzi/agency/news-site photos (rule 5). No usable photo of the person -> skip. TAG: ENTERTAINMENT.

6. PUBLISH: post the first Reel/card as soon as it passes verification, then about 15 min between posts (owner rule: never all at once). Prepare the next card while waiting (shell waits: sleep <= 540 s per call, the tool stops at 600 s).
- JPG q92 -> posts/<YYYY-MM-DD>-<slug>.jpg (new name). Append to posts/news-log.txt (end the line with "| posts/<file>.jpg"; the night summary reuses it). Commit, push, check raw URL = 200.
- instagram_post_ig_user_media (ig_user_id "me", image_url, alt_text, caption) -> instagram_post_ig_user_media_publish -> instagram_get_ig_media (PUBLISHED id, fields permalink).
- Caption: CAPS hook + 1 emoji (none for tragedies); 2-3 fact lines; Mumbai angle; 1 question (not for tragedies); "Source: ..."; photo credit; 5-8 hashtags ending #MumbaiNews #MyBombay.

6b. NO POSTABLE STORY this run -> follow tools/flows/backup.md (one evergreen post, if its limits allow). Check the 3 h backup gap in the log BEFORE researching a backup topic.

7. REPORT — SendUserMessage: posted (headline, article time, real/rep photo, permalink); skipped + why. Then do "How to learn" from PLAYBOOK.md.
