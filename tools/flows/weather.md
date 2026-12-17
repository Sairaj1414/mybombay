# WEATHER flow (daily morning): one Mumbai weather card

1. Weather: weather_fetch for Mumbai (lat 19.076, lon 72.8777); fallback WebSearch "Mumbai weather today",
   then web-fetch IMD Santacruz (city.imd.gov.in/citywx/citywxnew.php?id=43003: high/low/condition/5-day)
   + Met Office weather.metoffice.gov.uk/forecast/te7g9mhy4?new-design=true (rain %, "Max gust" mph). Skip meteoblue (stale copy).
   Today's high, low, condition, rain chance, max gust + next 5 days (condition, high). °F->°C, mph->km/h (x1.609), whole numbers.
2. data.json:
   {"date": "Thu, 17 Dec", "cond": "Mostly Cloudy", "high": 30, "low": 20, "rain": 10, "wind": 37,
    "tip": "Pleasant morning, warm afternoon",
    "week": [{"day": "FRI", "cond": "cloudy", "high": 31}, ... exactly 5]}
   cond 1-3 words Title Case; tip <= ~40 chars, no emoji; week cond words: sunny, partly cloudy, cloudy, rain, haze.
3. Render from tools/: python3 weather.py out.png data.json   (background picked automatically, different daily)
   Tip too long -> shorten and rerun. Other error -> stop and report.
4. FINAL VERIFICATION: Read out.png. Numbers match, text readable, icons match, background fits the weather, looks like samples/weather-sample.png.
5. Publish: JPG q92 -> posts/<YYYY-MM-DD>-weather.jpg, commit, push, raw URL 200. Check no weather post today already (one instagram_get_ig_user_media call).
   instagram_post_ig_user_media -> _publish -> get_ig_media permalink.
   Caption: "GOOD MORNING MUMBAI <weather emoji>" / "Today: <cond>, high <h>°C, low <l>°C, rain chance <n>%." / tip / "How's the weather in your area? 👇" / "📷 Pexels" / #MumbaiWeather #Mumbai #MumbaiNews #MyBombay #WeatherUpdate
6. Report (SendUserMessage): permalink + numbers, or why nothing was posted. Then "How to learn" from PLAYBOOK.md.
