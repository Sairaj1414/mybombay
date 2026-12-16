# CLIPS TEST flow (owner, 2026-12-17): TEST ONLY, run by hand. Not part of the news flow until the owner approves it.

Goal: for a story the page already posted, find a fresh video of that event shot by an ordinary person,
and get the uploader's permission before using it. The owner sends the permission messages himself from @mybombay.in.

1. PENDING: if posts/clips.txt has ASKED lines, check the page inbox ONCE (instagram_list_all_conversations) for replies
   from those handles. Clear "yes" -> mark "YES <reply time>"; "no" -> NO; asked > 24 h ago, no reply -> DROPPED.
2. FIND: pick a story from today's posts (posts/news-log.txt). WebSearch for a video of THIS event on Instagram/X/YouTube
   posted by an ordinary person. Never news channels, news sites, ANI/PTI/Reuters, or clips with a channel logo/watermark.
   Save the link only; do not download.
3. ASK: append "<date> | <story slug> | <clip URL> | @<uploader> | ASKED" to posts/clips.txt and send the owner
   (SendUserMessage) the clip link + this message to send from @mybombay.in:
   "Hi! Can @mybombay.in share your video of <story> on our page with full credit to you? Reply YES to allow 🙏"
4. USE: only after a real YES in the inbox (or the owner confirms it). Credit "🎥 @<uploader>" in the caption.
   No reply / no -> never use it. Building and posting the Reel from a YES clip is not automated yet: report it to the owner.
5. After each test, add a dated lesson to PLAYBOOK.md (what worked, what didn't).

ROUTE B (no permission needed): free stock video from Pexels/Pixabay that fits the story (e.g. city in smog for an AQI story).
Not the real event -> caption "🎥 Rep. video: <creator> / Pexels". Get the mp4 link from the page (inside the Canva button's file-url=).
Needs videos.pexels.com / cdn.pixabay.com allowed in the network settings (blocked on 2026-12-17).
