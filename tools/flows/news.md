# NEWS flow (every 15 min): ONE fresh Mumbai news card per run, posted within 15 minutes of the run starting

SETUP
- 4 runs per hour (:11 :26 :41 :56), each posts ONE story. Before making the card, CLAIM the story: append "<date> | <headline> | CLAIMED <time> | <url>" to posts/news-log.txt, commit and push at once. If the push is rejected, pull, and if another run already claimed or posted that story, pick another.
- Current time in Asia/Kolkata first (current_time tool, or `TZ=Asia/Kolkata date`).
- Read posts/news-log.txt (one line per handled story: date | headline | source URL | article time | photo source).
- Call instagram_get_ig_user_media for "me" ONCE (fields caption,timestamp). Never repost a story in the log or on the page, even reworded.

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
 python3 news.py out.png <photo> "<TAG>" "<Headline 5-9 words, *key words*>" "<summary, max 2 lines>" "<Outlet1, Outlet2 · 📷 Source | Rep. image>"
 TAG: CIVIC, TRAFFIC, TRAIN, METRO, WEATHER, AIR QUALITY, BUSINESS, SPORTS, CITY, CRIME, POLITICS, BREAKING. Shorten and rerun if it asserts.

5. FINAL VERIFICATION (owner rule) — Read out.png and confirm: facts match; article still < 3 h old; text big/readable, nothing cut/overlapping; best available photo, sharp, licensed, credited; sensitive checks pass; not a duplicate. Fix or skip.

6. PUBLISH right after verification. Owner rule: one post every 15 min, so the whole run (find, photo, card, check, post) must finish within 15 minutes. If no story passes every check by ~13 min, post nothing this slot.
- JPG q92 -> posts/<YYYY-MM-DD>-<slug>.jpg (new name). Append to posts/news-log.txt. Commit, push, check raw URL = 200.
- instagram_post_ig_user_media (ig_user_id "me", image_url, alt_text, caption) -> instagram_post_ig_user_media_publish -> instagram_get_ig_media (PUBLISHED id, fields permalink).
- Caption: CAPS hook + 1 emoji (none for tragedies); 2-3 fact lines; Mumbai angle; 1 question (not for tragedies); "Source: ..."; photo credit; 5-8 hashtags ending #MumbaiNews #MyBombay.

7. REPORT — SendUserMessage: posted (headline, article time, real/rep photo, permalink); skipped + why. Then do "How to learn" from PLAYBOOK.md.
