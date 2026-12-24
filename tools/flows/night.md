# NIGHT SUMMARY flow (daily, ~22:45 IST): one carousel "Today in Mumbai" = cover + today's top posted stories

Owner asked for this on 2026-12-16. It only repeats stories the page ALREADY posted today (already verified),
so the 2-hour freshness rule does not apply to it. No new stories, no new facts.

1. TODAY'S POSTS
- Current time IST. If the run starts between 00:00 and 05:00 IST, "today" = the previous IST date (the day that just ended); use that date in cover, caption and filenames.
- Call instagram_get_ig_user_media for "me" ONCE (fields caption,timestamp,media_type, limit 30).
- Keep posts from today (IST). Drop: weather posts, backup posts (OLD BOMBAY / MUMBAI TIPS), earlier night summaries, stories/reels.
- Cricket: keep only ONE card per match (the result if India won/tied, else the latest innings/milestone card).
  Duplicates of the same story (e.g. two century posts): keep one.
- Order (owner, 2026-12-16): most engaged first. One instagram_get_ig_media_insights call with ig_media_ids
  [all kept ids], metric [reach,likes,comments,saved,shares]. Score = likes + 2*comments + 3*(saved+shares); reach breaks ties.
  Insights missing for a post -> rank it by judgement. Never put a death/tragedy story after a light one that's
  directly next to it in a joking way. Max 9 stories (carousel limit is 10 items incl. cover).
- MEASURE first (PLAYBOOK rule 22f), even when the summary is skipped: the get-media call above already lists today's Reels -> one bulk insights call (views, shares, ig_reels_avg_watch_time) + get_user_info followers -> one GROWTH line in posts/growth.txt.
- Fewer than 2 stories -> post nothing, report why, stop. (Reels under ~1 h old show 0 views in insights: leave them out of the GROWTH top/median.) Since rule 17 the page posts almost only Reels, so most days end here: still append a SKIPPED night line to posts/news-log.txt so the owner can see it ran.

2. SLIDES
- For each kept post, use the exact card that was posted: posts/<date>-*.jpg (the log line's file if listed,
  else the file whose name matches the story). Read it to confirm it is the posted card (same headline).
  Not found -> skip that story (don't rebuild from memory).
- Cover (new file every day):
  cd tools && python3 news.py out.png photos/weather/clear/<dusk/skyline photo, different from the one in yesterday's NIGHT SUMMARY log line> "NIGHT SUMMARY" "Today in *Mumbai*" "<Weekday>, <D Month>. <3-4 topics, short, ' · ' separated>" "Daily roundup"
  Note: *highlight* markers only work around whole words separated by spaces (no "*word*:").
  then add the swipe arrow: python3 swipe.py out.png cover.png
  Read the cover: big text, nothing cut off, summary max 2 lines, SWIPE pill not touching the summary.

3. PUBLISH (one carousel)
- Cover JPG q92 -> posts/<YYYY-MM-DD>-night-cover.jpg. Commit, push, check every slide's raw URL = 200
  (https://raw.githubusercontent.com/Sairaj1414/mybombay/main/posts/<file>).
- instagram_create_carousel_container (ig_user_id "me", child_image_urls [cover, slide1, ...], caption)
  -> instagram_post_ig_user_media_publish (creation_id) -> instagram_get_ig_media (fields permalink).
- On "Bad Gateway": check the page first so nothing posts twice, wait 30 s, retry (max 3).
- Caption (English, from the posted captions only):
  "TODAY IN MUMBAI 🌙 <D Month>"
  one line per story: "1. <short headline>" (no emoji on tragedy lines)
  "Which story caught your eye? 👇" (drop it if the day's top story is a death/tragedy)
  "Swipe for details. Sources and photo credits are on each post."
  #MumbaiNews #Mumbai #MumbaiToday #MumbaiUpdates #MyBombay
- Append "<date> | NIGHT SUMMARY (POSTED HH:MM IST) | <n> stories | posts/<cover file> | cover photo photos/weather/clear/<id>.jpg | <permalink>" to posts/news-log.txt, commit, push.

3b. RECAP REEL (owner, 2026-12-17: Reels reach more people). After the carousel, same stories, same order, no cover:
- cd tools && python3 recap.py ../posts/<YYYY-MM-DD>-recap.mp4 "<D Mon>" <slide1.jpg> <slide2.jpg> ...
- Read 3 frames (first 2 s show the "Mumbai in N seconds" hook; card + counter readable). Commit, push, raw URL 200.
- instagram_post_ig_user_media media_type REELS, video_url, share_to_feed false (the carousel is already in the feed), caption:
  "MUMBAI IN <N> SECONDS ⏱️ <D Month>" / one line per story as in the carousel caption / "Follow @mybombay.in for Mumbai news every day" /
  #MumbaiNews #Mumbai #MumbaiToday #Reels #MyBombay  -> _publish -> permalink. Add the permalink to the report.

4. REPORT (SendUserMessage): permalink + story list, or why nothing was posted. Then "How to learn" from PLAYBOOK.md.
