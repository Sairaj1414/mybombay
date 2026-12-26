# WEATHER flow (daily morning): one Mumbai weather card

1. Weather, both with curl from the shell (web-fetch returns stale copies):
   - IMD Santacruz https://city.imd.gov.in/citywx/citywxnew.php?id=43003 -> high, low, condition, next 5 days (strip the HTML tags).
     Check "Dated" is today or yesterday (before ~08:30 IST it is yesterday's bulletin; use today's row of its forecast table).
   - https://api.open-meteo.com/v1/forecast?latitude=19.076&longitude=72.8777&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max,wind_gusts_10m_max,weather_code&timezone=Asia/Kolkata&forecast_days=7
     -> rain % and max gust (already km/h). Temperatures differ -> IMD wins.
   IMD citywx gave 404 on 23 AND 24 Dec and timed out 25+26 Dec: try it once (curl -m 5), then use Open-Meteo + the three below together and take the MEDIAN high/low of all that answer
   (24 Dec: Open-Meteo 31.5/21.1, wttr 29/22, met.no 32.5/20.5, 7timer 30/24 -> 31/22); rain % + gust from Open-Meteo, else wttr.in.
   Fallback if one is down: weather_fetch tool, or WebSearch + web-fetch of the Met Office page (mph).
   Fallback that worked 2026-12-23 (IMD citywx 404/500, Open-Meteo 'daily limit'; web-fetch Met Office/FPJ copies were days old):
     curl -A "mybombay/1.0 (noreply@mybombay.in)" 'https://api.met.no/weatherapi/locationforecast/2.0/complete?lat=19.08&lon=72.88' (temps, sky symbols; no gusts),
     curl 'https://wttr.in/Mumbai?format=j1' (maxtempC/mintempC, hourly chanceofrain, WindGustKmph, haze), curl 'https://www.7timer.info/bin/civillight.php?lon=72.88&lat=19.08&output=json'.
     Take the MEDIAN of the three for each high/low (they differ by 2-3 °C); rain % and gust from wttr.in.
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
   instagram_post_ig_user_media -> _publish (its result already has the permalink; call get_ig_media only if it doesn't).
   Caption: "GOOD MORNING MUMBAI <weather emoji>" / "Today: <cond>, high <h>°C, low <l>°C, rain chance <n>%." / tip / "How's the weather in your area? 👇" / "📷 Pexels" / #MumbaiWeather #Mumbai #MumbaiNews #MyBombay #WeatherUpdate
6. Report (SendUserMessage): permalink + numbers, or why nothing was posted. Then "How to learn" from PLAYBOOK.md.
