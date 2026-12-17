# MORNING Reel (owner, 2026-12-18): "Mumbai This Morning", every day ~07:55 IST, same look every day
Goal: the one Reel a Mumbaikar watches before leaving home. 3-5 slides x 4 s, news track, title "THIS MORNING · <D Mon>", hook "Your Mumbai morning update".

1. SETUP: time in IST; read posts/news-log.txt, posts/clips.txt, posts/queue.txt; one instagram_get_ig_user_media call (no duplicates of a MORNING Reel today).
2. SLIDES (most useful first, 2-5 total):
   a) Today's weather: the weather card the 07:09 run posted today (posts/<date>-weather*.jpg). Missing -> make one with tools/weather.py per flows/weather.md.
   b) Commuter alerts for TODAY (train/Metro blocks, road closures, water cuts, strikes): official source or 2 outlets.
   c) Top 1-3 Mumbai/Maharashtra stories since 21:00 IST yesterday (news.md checks: 2 outlets or a big source, sensitive checks, no rumours).
      Reuse a card already made for a posted story (posts/*.jpg); otherwise make one with tools/news.py (same rules as news.md step 3-4).
   Nothing but the weather -> still post (weather + "Have a good day, Mumbai" is not allowed as a fake slide: use 2 real slides minimum; if only 1, skip the Reel).
3. BUILD: cd tools && python3 recap.py ../posts/<YYYY-MM-DD>-morning.mp4 --morning "<D Mon>" <slide1.jpg> <slide2.jpg> ...
   Read 3 frames: text readable, nothing cut.
4. POST as REELS (clips.md step 5). Caption: "MUMBAI THIS MORNING ☀️ <D Mon>" / one line per slide / "Send this to your Mumbai group 📲" / sources /
   #MumbaiNews #MumbaiMorning #Mumbai #MumbaiUpdates #MyBombay. Log in posts/news-log.txt ("MORNING REEL").
5. Report (SendUserMessage) with the permalink. Do "How to learn" from the PLAYBOOK, commit and push.
