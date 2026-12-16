# CRICKET flow — most relevant photo for each cricket post (not always the same player)

OWNER RULE: cricket checks run ONLY on days India's men's team plays (checked each morning with fetch_sports_data); no checks on other days.
OWNER RULE: if India loses a match, do NOT post the result or anything celebrating the opponent. Skip it and just report to the owner.

Order of choice:
1. The player the post is about (the one who scored, took wickets, got out, or was player of the match):
   a licensed photo (Wikimedia Commons, credited) or one the owner sent. Cut out with rembg for hero.py.
   Mood must match: celebrating for milestones and wins, dejected or walking off for wickets and losses.
2. The team or the occasion: india_fans/ (Indian fans and flag, for India wins or big India moments),
   stadium/ (packed stadiums day/night, sunset, for results, toss, innings breaks, or when India loses),
   action/ (generic cricket action). Use these with news.py (photo card), marked "Rep. image".
3. Never reuse the same player photo for a different player's story. Never photos from BCCI, ICC, PTI,
   ANI, Getty, Cricinfo or news sites (copyrighted).
All Pexels, free to use; credit "📷 Representative image (Pexels)".

## Templates
- Match RESULT: tools/result.py (no player photo needed; stadium/ photo tinted in the winner's colour):
  python3 result.py out.png photos/cricket/stadium/<id>.jpg "<WINNER>" "won by X runs|wickets" "IND" "397/8" "50 overs" "SL" "345/10" "48.2 overs" "<top performers>" "<series status>"
  Use a team-celebration photo instead of the stadium only if a licensed one exists (Wikimedia Commons, credited).
- Player MILESTONE (50/100/5 wickets): hero.py with that player's own cut-out (celebrating). No cut-out of that player = use news.py with a stadium/ or action/ photo.
- WICKET / player out: news.py with an action/ photo or that player's own photo (dejected).


## MATCH DAY LOOP (daily cricket task)
1. Morning: fetch_sports_data scores, league cricket, team India. Keep only India men's senior matches (skip Women, India A, U19) starting today (IST). None -> stop, post nothing, no report.
2. Match today: send_later to this session at the start time. Then every 5 min: fetch game_stats and post only big moments:
   - an Indian century or 5-wicket haul
   - India's innings total
   - the result, ONLY if India win or tie (never post an opponent win)
   Each post must be verified first. Never post the same moment twice (check posts/news-log.txt).
3. After the result (or abandonment), stop the loop and send one short report.
