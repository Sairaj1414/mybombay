# BACKUP flow: evergreen post when an hourly news run finds NO postable story (owner, 2026-12-16)

Types (owner chose these two): OLD BOMBAY (history/facts about a place, building, landmark, first-ever),
MUMBAI TIPS (practical how-tos from official info: railway, BEST, BMC, Metro, airport).
Not news, so the 2-hour freshness rule does not apply. All other owner rules do.

WHEN (check posts/news-log.txt, lines tagged BACKUP)
- Only if this news run posted 0 stories.
- Max 1 backup post every 3 hours, max 3 per day. Never 2 of the same type in a row.
- Never repeat a topic already in the log (any date), even reworded.

1. TOPIC
- OLD BOMBAY: one place or "first" with a clear story (e.g. CSMT, Gateway of India, Flora Fountain, Banganga,
  Bombay's first local train 1853, BEST's first bus). Facts from 2 reliable sources (Wikipedia via a fetched
  Commons/encyclopedia page, government/heritage sites, Britannica, newspaper archives). Dates/numbers must match in both.
- MUMBAI TIPS: one task, 3 short steps, from the official source only (Indian Railways/UTS, CR/WR, BEST,
  MMRDA/MMMOCL, BMC, Mumbai airport). Must still be true today: check the official page now; any doubt -> pick another tip.
- Official pages that read OK from here (2026-12-17): reliancemumbaimetro.com/ticket-fares, mmmocl.co.in/fare_media. Used: Metro 1 WhatsApp ticket, Metro 2A/7 WhatsApp ticket. Next idea: something other than Metro ticketing (e.g. a BEST or railway how-to from an official page).
- No politics, religion, caste or crime topics.

2. PHOTO (owner rule 4/5)
- OLD BOMBAY: real photo of that place (Commons often fails from here: check the library first, e.g. crowd/ = Gateway of India, civic/40002863+40002865 = BMC HQ, civic/31926212 = Gothic building near Fort (unidentified), traffic/38986352 = CSMT): Wikimedia Commons (old public-domain photos are best), author + license
  in caption; else tools/photos/news/<topic>/ library photo of the SAME place. Wrong place = pick another topic.
- TIPS: library photo matching the subject (train, metro, traffic, airport...), "Rep. image".

3. CAROUSEL (owner, 2026-12-16: backup posts are carousels, 4-6 slides)
- Cover: cd tools && python3 news.py c.png <photo> "OLD BOMBAY" "<5-9 words, *key words*>" "<max 2 lines>" "<Source · Photo: credit>"
  then python3 swipe.py c.png c.png   (TAG "MUMBAI TIPS" for tips)
- Then 3-5 slides, one fact (OLD BOMBAY) or one step (TIPS) each:
  python3 fact.py sN.png <photo | -> "<01 | STEP 1>" "<heading, *key words*>" "<body, max ~4 lines>" "<short source · Photo: credit>"
  Photo per slide (owner, 2026-12-16): each slide gets a photo matching THAT fact (same place/building/subject;
  Commons old photos, other angles of the place, library). Same photo rules as the cover. No fitting photo -> "-" (text only),
  never a wrong place. Try not to repeat the cover photo.
- Each slide's fact must be in both sources. Read every slide: big text, nothing cut off, SWIPE pill on the cover ONLY (owner, 2026-12-16).
- Usual FINAL VERIFICATION from flows/news.md (facts, readability, photo, duplicate).

4. PUBLISH: JPG q92 each -> posts/<date>-<slug>-<n>.jpg (new names), commit, push, every raw URL = 200.
 instagram_create_carousel_container (ig_user_id "me", child_image_urls [cover, s1...], caption)
 -> instagram_post_ig_user_media_publish -> instagram_get_ig_media (permalink). Log line (cover file):
 "<date> | BACKUP <OLD BOMBAY|MUMBAI TIPS> | <topic> (POSTED HH:MM IST) | <source URLs> | posts/<file>.jpg"
- Caption: OLD BOMBAY: "DID YOU KNOW? 🏛️" hook, one line per slide fact, "Swipe for the story 👉", "Have you been here? 👇", sources, photo credit,
  #OldBombay #MumbaiHistory #Mumbai #MumbaiNews #MyBombay. TIPS: "MUMBAI TIP 💡" hook, 3 numbered steps,
  "Save this for later 📌", source, #MumbaiTips #MumbaiLocal #Mumbai #MumbaiNews #MyBombay.

5. Mention it in the run's report ("no fresh news; posted backup: ...").
Night summary: backup posts are not news; leave them out of the nightly carousel.
