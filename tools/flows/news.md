# NEWS flow (hourly): up to 4 fresh Mumbai news cards: first one as soon as it is ready, then the rest about 15 min apart

SETUP
- Current time in Asia/Kolkata first (current_time tool, or `TZ=Asia/Kolkata date`).
- Read posts/news-log.txt (one line per handled story: date | headline | source URL | article time | photo source).
- Call instagram_get_ig_user_media for "me" ONCE (fields caption,timestamp). Never repost a story in the log or on the page, even reworded.
- Pending clips: if posts/clips.txt has ASKED lines, check the page inbox ONCE (instagram_list_all_conversations) for replies from those handles. Clear "yes" -> mark YES with the reply time; "no" -> NO; asked > 24 h ago with no reply -> DROPPED.

1. FIND FRESH STORIES
- WebSearch mode "extended": "Mumbai news today", "Mumbai BMC today", "Mumbai police today", "Mumbai local train today", "Mumbai traffic today". Also WebFetch newsnow.com/us/World/Asia/India/Mumbai (live, best fresh list), freepressjournal.in/mumbai and mid-day.com/mumbai-news (search for them first so the fetch is allowed; FPJ may be a stale cache).
- Open each article; keep it only if its published/updated time is within the last 2 hours IST. No time shown = skip.
- Must be about Mumbai and confirmed by 2 trusted outlets (PTI, ANI, TOI, HT, Mid-Day, Indian Express, FPJ, Mumbai Live, official BMC/police/railway). Facts from the articles only. No rumours.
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
 c) Fresh representative photo for this story from Pexels/Unsplash via the browser (Pexels download: https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&cs=tinysrgb&w=2000), >= 1080 px. Save it into tools/photos/news/<topic>/. Mark "Rep. image".
 d) Library: tools/photos/news/<topic>/ (INDEX.md) or tools/photos/weather/*. Mark "Rep. image".
 Never news-site/agency photos. Never a different person/event passed off as this one. No faces of accused, victims, minors. Nothing fits = skip.

4. CARD (from tools/)
 python3 news.py out.png <photo> "<TAG>" "<Headline 5-9 words, *key words*>" "<summary, max 2 lines>" "<Outlet1, Outlet2 · Photo: Source | Rep. image>"  (no emoji on the card: fonts lack them)
 TAG: CIVIC, TRAFFIC, TRAIN, METRO, WEATHER, AIR QUALITY, BUSINESS, SPORTS, CITY, CRIME, POLITICS, BREAKING. Shorten and rerun if it asserts.

5. FINAL VERIFICATION (owner rule) — Read out.png and confirm: facts match; article still < 3 h old; text big/readable, nothing cut/overlapping; best available photo, sharp, licensed, credited, main subject fully visible (not cut by the crop); sensitive checks pass; not a duplicate. Fix or skip.

6. PUBLISH: post the first card as soon as it passes verification, then about 15 min between posts (owner rule: never all at once). Prepare the next card while waiting.
- JPG q92 -> posts/<YYYY-MM-DD>-<slug>.jpg (new name). Append to posts/news-log.txt (end the line with "| posts/<file>.jpg"; the night summary reuses it). Commit, push, check raw URL = 200.
- instagram_post_ig_user_media (ig_user_id "me", image_url, alt_text, caption) -> instagram_post_ig_user_media_publish -> instagram_get_ig_media (PUBLISHED id, fields permalink).
- Caption: CAPS hook + 1 emoji (none for tragedies); 2-3 fact lines; Mumbai angle; 1 question (not for tragedies); "Source: ..."; photo credit; 5-8 hashtags ending #MumbaiNews #MyBombay.

6c. CLIP REQUEST (owner, 2026-12-17; phase 1: the owner sends the messages himself)
- For each card posted this run, search (WebSearch) for a fresh video of THIS event posted by an ordinary person on Instagram/X/YouTube.
  Never news channels, news sites, ANI/PTI/Reuters, or anything with a channel logo/watermark. Never download it yet.
- Found one -> append to posts/clips.txt: "<date> | <story slug> | <clip URL> | @<uploader> | ASKED" and put in the report:
  the clip link + a ready message for the owner to send from @mybombay.in:
  "Hi! Can @mybombay.in share your video of <story> on our page with full credit to you? Reply YES to allow 🙏"
- A clip is used ONLY after the uploader's YES is in the inbox (or the owner confirms it). Credit "🎥 @<uploader>" in the caption.
  No reply / no -> never use it. (Building the Reel from a YES clip: not automated yet; report it to the owner.)

6b. NO POSTABLE STORY this run -> follow tools/flows/backup.md (one evergreen post, if its limits allow).

7. REPORT — SendUserMessage: posted (headline, article time, real/rep photo, permalink); skipped + why. Then do "How to learn" from PLAYBOOK.md.
