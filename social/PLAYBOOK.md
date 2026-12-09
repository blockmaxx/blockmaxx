# Blockmaxx daily Instagram playbook

Brand: Blockmaxx — automotive & architectural security film and PPF (paint protection film). Site: blkmaxx.com. Instagram: @blockmaxx.
Brand style is built into tools/render.py: charcoal #101417, Blockmaxx green #8AD230, real logo from assets/, green footer bar (matches the PPF roll seal). Do not change colors or logo.
Give PPF and security film equal weight across the week (alternate them).
Language: **English** (captions and art).
Schedule: one post per day at **13:09 America/Sao_Paulo**, published automatically via Metricool (brand/blogId 7989245).
Format alternates every day: **static image (POST)** one day, **animated Reel (REEL)** the next. Decide from the format of the most recent line in `log.md` (a line without a format counts as `image`): last was `image` → today is `reel`; last was `reel` → today is `image`.

## Daily steps
1. Read `log.md` to see recent topics; pick the next topic from the rotation below, not used in the last 14 days.
2. Write `posts/YYYY-MM-DD.json` (fields: kicker, headline with `\n` and `*accent*`, body, bullets ≤3, cta).
   Headline ≤ 3 short lines, ~22 characters per line max.
3. Render the image: `python3 tools/render.py posts/YYYY-MM-DD.json posts/YYYY-MM-DD.png`, then look at the PNG to check nothing overflows.
   On Reel days also render the video: `python3 tools/render_video.py posts/YYYY-MM-DD.json posts/YYYY-MM-DD.mp4` (1080x1920, 10 s, silent). Extract a frame near the end (`ffmpeg -ss 9 -i … -frames:v 1 frame.png`) and check nothing overflows.
4. Commit and push to `main`. Media URL (`.png` on image days, `.mp4` on Reel days):
   `https://raw.githubusercontent.com/blockmaxx/blockmaxx/main/social/posts/YYYY-MM-DD.png`
   Confirm the URL returns HTTP 200 before scheduling.
5. Schedule in Metricool: instagram, `instagramData.type` POST (image days) or REEL (Reel days), autoPublish true, 13:09 that day, caption (hook line + 2–4 short lines + CTA "DM us or visit blkmaxx.com" + 8–12 relevant hashtags).
   If Metricool rejects the Reel, schedule the PNG as a POST instead, log the day as `image`, and report it.
6. Append a line to `log.md`: date | topic | headline | format (`image` or `reel`), newest first under the header.

## Topic rotation
- What PPF is and how it works
- Self-healing PPF (heat removes swirl marks)
- Rock chips on highways — PPF as insurance
- Gloss vs matte (satin) PPF
- Full front vs full body coverage
- PPF vs ceramic coating (and combining both)
- Security film for car windows ("Israeli protection system", anti smash-and-grab, 5-year warranty)
- Security film for homes and storefronts (break-in delay)
- Heat rejection & UV protection (99% UV, interior protection)
- Privacy / tint levels explained
- Myth vs fact (e.g. "PPF yellows" — modern films don't)
- Aftercare tips (wash after 7 days, avoid pressure washer at edges)
- Resale value protection
- Behind the install (process steps)
- New car? Protect it before the first drive
- Warranty & film quality (PPF: 10-year warranty, 8.5 mil, Covestro substrate; lines Gloss, Matte, Jet Black)
- Seasonal: summer heat, holidays, road trips
- FAQ: how long does install take

Never invent prices, promotions, other warranty terms or customer reviews — keep claims general unless the owner provides specifics.
