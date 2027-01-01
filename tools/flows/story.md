# STORY REEL flow (owner rule 20): the page's standard Reel
2-15 Jan 2027: rule 28 and tools/flows/test.md decide the format; this file is only the how-to for story.py.
Why (22 Reels measured 22 Dec 2026): Instagram showed each to ~115 accounts and stopped. Average watch 4-6 s, almost no shares, video or photo alike.
The first 2 s and a reason to share/comment decide whether it goes further.
GATE: owner rule 27 decides what is made (python3 tools/score.py, 65+ of 100). The 0-6 score and "4+" below are only background.
PICK LIKE THE BIG PAGES (public Reel views of Aamchi Mumbai, Free Press Journal, Mid-Day, Brut India read on 22 Dec 2026, ~65 Reels):
   WINS: "this happens to ME" (bike-taxi crackdown 367K, chemist overcharging complaint 222K); a visible moment on video (coral snake 40K, monkey in a flat 67K, tunnel firecrackers 290K, office-firing CCTV 61K);
         people clash or are called out (comedian vs dancers 375K FPJ / 1.7M Brut, Hayabusa influencer 67K); a live local dispute with a face talking (Mahim Mela 114K, 2,401 sends); new things to see in the city (drones 134K).
   FLOPS on the same pages: AQI/fog (4-10K), leader or panel soundbites (5-10K), plain policy (AC trains 4K), interviews (1K), an accident with no strong clip (5K).
   GROWTH MODE (rule 22): add +2 when a named person/brand is in a clash or reveal; -2 for a plain notice on stock photos. Post only 4+.
   So score each story 0-2 on: affects the viewer's money/commute/home; something visible happens on video; people will disagree or send it to a friend. Post 4+ first. 0-1 = skip unless it is a safety or travel alert.
   LOOK: the real clip fills the frame from second 0; ONE headline of 6-10 plain words that already tells the story (who did what, where), with 1-2 words highlighted; it stays on screen. Quote people's real words. Name the exact area (Malad West, Ghatkopar).
   CARE: the 290K tunnel clip was later fact-checked. Viral is not verified: our checks stay. Copy ideas, never their clips, captions or audio.
HOT TOPIC FIRST (owner 2026-12-22): run python3 tools/hot.py and see what 3+ outlets carry in tools/fresh.py. Hot topic + Mumbai angle + real clip = best story. A hot topic with only stock/still photos stays weak
   (our fake-RailOne and fish-market photo Reels got ~150-170 views on topics that were hot elsewhere).
EDITING STYLE: choose by the footage (frames of 10 niche Reels compared 22 Dec 2026):
   A) REAL CLIP of the moment exists (CCTV, phone video, clash, animal, protest, person speaking) -> LEAVE IT RAW. Winners had almost no cuts, their own sound, and ONE headline fixed from the first second:
      monkey 67K, bike-taxi 367K, chemist 222K, snake 40K. Use tools/reel.py with --audio natural, NO --hook box (it hides the action), no AI voice, no zooms/shake. Start on the action, not before it.
      Reaction + event together (split screen, person above, clip below) also works: comedian 375K, fish market 63K.
   B) No single clip, but a strong fact -> tools/story.py. The most heavily edited flop (AC trains: split screens, effects, bus b-roll) got 4K, so editing cannot rescue a story where nothing happens.
BRANDING (owner 2026-12-22: "see how we add logo and add like that not randomly"): every Reel uses reel.overlay(): yellow MY BOMBAY tag top left, red category tag, white 2-line headline, yellow line. Never the round profile logo, never a new layout.
HOOK: frame 0 already shows the subject doing the thing. Headline on screen by 0-1 s and says the whole story: WHO + DID WHAT + WHERE ("Monkey gets into Waghbil flat, raids kitchen"), not a teaser or a label
   ("Mumbai weather update", "But who will pay?" both flopped). Best hook types: caught on camera / banned or fined / cheated / clash / "you will now have to...". Big readable text: 2 lines, not a paragraph.
   WEAK first frames: haze, buildings, buses, logo, podium, a phone screen, a title card.
0. BALANCE (rule 21): python3 tools/mix.py -> pick from the topics it lists as missing or low before anything else.
1. FOOTAGE FIRST: python3 tools/xvideos.py "<English|Marathi keywords>" -> download, make a frame grid, note the best seconds. Older official footage of the same
   subject (same pipeline, station, road) is fine if the caption says "File video". Then real place/person photos (Wikimedia). No stock for story Reels.
   Never pass file footage off as today's event. No other page's watermark or news-channel graphics (an official logo such as BMC's is fine, don't crop it).
2. SCRIPT, 4 short beats, 10-15 s (rule 23g), spoken English, talk to "you". Every line must be in the sources:
   a) HOOK: the most surprising true fact or number, never a greeting, never "Mumbai news". b) what it means for the viewer. c) the change (before -> now).
   d) what happens next (drop it if it adds no new fact). e) a fair either/or question with 1-word options -> "poll": ["A", "B"] in the spec (story.py shows COMMENT 1 = A / 2 = B and loops the last shot back to the first).
   Never exaggerate, blame or make a possibility sound certain. Numbers that differ between outlets: "about", range in the caption.
3. python3 tools/story.py spec.json posts/<date>-reel-<slug>.mp4 (copy tools/story-example.json; pip install edge-tts). One shot per ~1 s, strongest shot first.
   "level" only for levels/percentages. Music by story (rule 16).
4. CHECK: python3 tools/qc.py <mp4> (add --clip for a style A raw event clip) must print QC OK (rule 23), then the .check.jpg grid: text readable, no face covered, shots match the words. Delete it before committing.
5. CAPTION: hook fact in CAPS, the question on line 2, 2-4 facts, "Send this to someone who ...", 🎥/📷 credits with "File" where true, Source, hashtags.
6. LOG with the word STORY and the topic: "POSTED STORY <TOPIC>: ..." (topics: see tools/mix.py). EVERY story gets this edit (owner 2026-12-22: "whatever news but we need edit"). Deaths, accidents, sexual crime, victims, religion/caste: same tool with
   "calm": true, music sad/news, plain factual hook, no shock words, no question, no graphic detail.
   A clip whose own sound is the story (speech, rescue) -> reel.py --audio natural, with the strongest 2 s first.
C) CREATIVE ANIMATED EXPLAINER (owner 2026-12-23: "we need video that is creative and has potential to connect with people and get viral"): when a story passes every check but has NO real clip,
   make it as an animated explainer instead of a photo slideshow. Load the matching animation skill (map-route for a route/closure/commute, stick-figure or zach-d-films for a "what if / what changes for you" story,
   graph for one big number, kurzgesagt/vox for a "why" explainer) and keep it 15-30 s with voiceover + 1-3 word captions, the yellow MY BOMBAY tag, and the question at the end.
   Same rules as everything else: freshness, 2 outlets or a big source, every line in the sources, calm mode for sensitive stories (no cartoons about deaths, crime victims, religion). Real footage (A) still beats this.
