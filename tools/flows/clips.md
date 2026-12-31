# VIRAL VIDEO flow (owner rule 13): find a fresh Mumbai video worth posting, edit it, post it as a Reel straight away
MOST Reels use the story style (owner rule 20): choose and check the story here, then make it with tools/flows/story.md instead of slides.sh/reel.py.
Runs HOURLY (owner, 2026-12-17). Post only STRONG stories: big Mumbai impact (city-wide problem, action by BMC/police/railway/airport,
a big public reaction, a star with a Mumbai civic angle) AND a video that grabs attention in the first 2 s. Most hours will post nothing; that's fine.
More than one strong video in a run -> post each, strongest first, 10-15 min apart (owner: never all at once); prepare the next while waiting.
SCORE (owner, 2026-12-17: upload by score). Score every candidate that passes the checks, out of 10:
  Mumbai impact 0-3 (3 city-wide/many Mumbaikars, 2 a big place like the airport/a station/a whole area, 1 one spot, 0 not really Mumbai)
  (owner rule 15: a big Maharashtra/India political story scores Mumbai impact 2-3, e.g. a leader's protest at Vidhan Bhavan/Parliament = 2)
  Freshness 0-2 (2 video < 12 h, 1 < 24 h, 0 < 48 h)
  Video strength 0-2 (2 grabs you in the first 2 s, clear and HD; 1 okay; 0 shaky/dark/slow)
  Spread 0-2 (2 three+ outlets or a very big reaction like 10k+ likes; 1 two outlets)
  Action 0-1 (1 an authority responded: BMC, police, railway, airport, FDA...)
  POST ONLY 7+. Highest score first. Write the score in the log line ("POSTED 8/10 <permalink>", "SKIPPED 5/10 <reason>").
  Calibration: Mumbai Airport T2 cockroach reel = 2+0+2+2+1 = 7 (posted); Nariman Point khau galli = 1+0+1+1+0 = 3 (skip).
GROWTH MODE (owner rule 22, 2026-12-23): no daily cap: post every story scoring 4+, at least 1 an hour 08:00-23:00 if anything scores 3+; below 3 post nothing.
LIMITS (owner, 2026-12-17, raised 22:30 IST by rule 17): at least 2 Reels per hour 07:00-23:00 IST (owner 2026-12-18), no daily cap except Instagram's API limit (~50 posts per 24 h: stop at 45 and tell the owner); max 4 per run, 10+ min apart.
Quality bar stays 7+/10. Strong clip found at night (23:00-07:00 IST) -> prepare it, commit the mp4 and add it to posts/queue.txt (post_after | mp4 | caption file | log line); the first run after post_after posts it if still < 24 h old.
Before each post, check the page's latest post time (the one get-media call, refreshed before later posts): at least 10 min since ANY post. Queue first: post any due line in posts/queue.txt (same as news.md SETUP). Fast exit: first read posts/clips.txt; skip any URL already there (POSTED, DROPPED or SKIPPED).

1. FIND (rule 18): first the big sources in tools/flows/sources.md, then Instagram/X search, then outlet embeds.
   From the cloud: Instagram/X profile pages and X search need a login (blocked); what works: WebSearch (mode extended) like
   "Mumbai video today site:x.com", "Mumbai reel today instagram", "<big source> Mumbai video", "Maharashtra viral video today",
   outlets' embedded instagram.com/reel/ and x.com/.../status/ links, and yt-dlp by post URL (yt-dlp -O "%(timestamp)s %(uploader)s %(title)s" <URL>).
   Big source clip -> 2-outlet check not needed (rule 18), only frames + sensitive + freshness. Video posted within the last 48 h (check the post's own timestamp: yt-dlp -O "%(timestamp)s"), about Mumbai, with real news value / viral potential.
   Politics (rule 15): also check FPJ /india + /mumbai political video stories; leaders' own X/Instagram posts count as the original uploader.
   Fast route: FPJ /mumbai + /viral (and Curly Tales, TV9 Marathi, eSakal) articles of the last 48 h; grep the page for embedded
   instagram.com/reel/ or x.com/.../status/ links. Big verified channels' own clips are allowed (owner, rule 18; credit "🎥 Video: @<channel>"); if Instagram flags/removes one, stop using that
   channel and tell the owner. Small accounts: never reposts, trace the ORIGINAL uploader (other outlets' embeds usually show it).
2. CHECK (skip if any fails):
   - Look at 4 frames: it really is Mumbai and really is this event (a "Mumbai highway" clip was Beijing).
   - Small accounts: story confirmed by 2 outlets; every line on the video/caption is in both. Big source (rule 18): its own post is enough; text only from what it says.
   - Sensitive checks from flows/news.md. No shaming ordinary private people (metro hair-combing, drunk fights), no stunts that invite copying.
   - Not already on the page (one instagram_get_ig_user_media call) or in posts/clips.txt.
3. DOWNLOAD: (fresh machine: pip install -q --break-system-packages yt-dlp faster-whisper) then yt-dlp -o src.mp4 <post URL> (Instagram/X work without login; YouTube is blocked as a bot).
4. EDIT: python3 tools/reel.py posts/<date>-reel-<slug>.mp4 src.mp4 "VIRAL VIDEO" "White line 1|White line 2" --sub "Yellow line"
          --hook "<question/shock line, max 3 short lines>" --start <best moment s> --len <7-15> [--subs if people speak] --music <mood that fits THIS story, rule 16 list> [--audio natural|music|mix] [--voice "<script>"] [--fill 0-1]
   Hook = first 2.5 s, makes people stop scrolling; facts only (from the 2 outlets). Keep the best 7-15 s (rule 17: a 7 s Reel beat a 33 s one 30x), never the whole clip. Hook text must be on screen from frame 1.
   --subs: English subtitles via Whisper; READ the printed subtitles: any wrong/odd line or a name not in the sources -> rerun without --subs.
   No creator handle on the video (owner). All text stays in the Reels safe zone (reel.py asserts it: lines <= ~840 px wide, so keep them short).
   --voice (owner, 2026-12-17): Indian-English AI voiceover (tools/narrate.py, playbook rule 27d). Script = facts from the 2 outlets only,
   ~2.4 words/s, must end before the clip (asserts). Use it when the clip has no speech worth hearing. Check it by transcribing the result.
   --fill (owner, 2026-12-17: "like the moneycontrol Reels"): wide clips are zoomed to a tight 4:5 crop on the action; pick the
   value from a timed frame grid (0 = left, 1 = right). --music trending = original warm melodic track in that style.
   Never copy another page's Reel audio, even if the owner likes it (rule 16): make a similar original track with tools/music.py.
   Audio (rule 18): listen-check by transcribing/volumedetect: good natural sound -> --audio natural; bad/none/a copyrighted song -> --audio music; check the result has an audio stream (ffprobe).
   Read 3 frames of the result: text big, nothing cut/overlapping.
5. POST: commit + push the mp4, raw URL 200. instagram_post_ig_user_media media_type REELS, video_url, share_to_feed true, caption ->
   _publish (it waits for processing) -> get_ig_media permalink.
   Useful-info Reels (blocks, water cuts, closures): end the caption with "Send this to someone who needs it 📲" (shares spread the page).
   Caption: CAPS hook + 1 emoji / 2-3 fact lines / question / "🎥 Video: @<uploader> (Instagram|X)" / "Source: <outlets>" / 5-8 hashtags ending #MumbaiNews #MyBombay.
6. LOG: every candidate you checked but didn't post -> "<date> | <slug> | <post URL> | @<uploader> | SKIPPED <reason>" so later runs don't redo it.
   Append "<date> | <slug> | <post URL> | @<uploader> | POSTED <permalink>" to posts/clips.txt. Report to the owner (SendUserMessage + PushNotification) with permalink, uploader profile and news date.
   Nothing posted -> no message, no notification (hourly runs must stay quiet).
   If the creator or Instagram asks for removal, tell the owner at once.
