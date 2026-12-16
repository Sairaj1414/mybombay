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
- No politics, religion, caste or crime topics.

2. PHOTO (owner rule 4/5)
- OLD BOMBAY: real photo of that place: Wikimedia Commons (old public-domain photos are best), author + license
  in caption; else tools/photos/news/<topic>/ library photo of the SAME place. Wrong place = pick another topic.
- TIPS: library photo matching the subject (train, metro, traffic, airport...), "Rep. image".

3. CARD
 cd tools && python3 news.py out.png <photo> "OLD BOMBAY" "<5-9 words, *key words*>" "<max 2 lines>" "<Source · 📷 credit>"
 (TAG "MUMBAI TIPS" for tips). Then the usual FINAL VERIFICATION from flows/news.md (facts, readability, photo, duplicate).

4. PUBLISH: same as flows/news.md step 6. Log line:
 "<date> | BACKUP <OLD BOMBAY|MUMBAI TIPS> | <topic> (POSTED HH:MM IST) | <source URLs> | posts/<file>.jpg"
- Caption: OLD BOMBAY: "DID YOU KNOW? 🏛️" hook, 2-3 fact lines, "Have you been here? 👇", sources, photo credit,
  #OldBombay #MumbaiHistory #Mumbai #MumbaiNews #MyBombay. TIPS: "MUMBAI TIP 💡" hook, 3 numbered steps,
  "Save this for later 📌", source, #MumbaiTips #MumbaiLocal #Mumbai #MumbaiNews #MyBombay.

5. Mention it in the run's report ("no fresh news; posted backup: ...").
Night summary: backup posts are not news; leave them out of the nightly carousel.
