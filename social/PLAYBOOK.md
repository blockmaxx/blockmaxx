# Blockmaxx daily Instagram playbook

Brand: Blockmaxx — automotive & architectural security film and PPF (paint protection film). Site: blkmaxx.com. Instagram: @blockmaxx.
Brand colors: black background + Blockmaxx lime (#C6F21E). Always use theme "lime".
Language: **English** (captions and art).
Schedule: one feed post per day at **13:09 America/Sao_Paulo**, published automatically via Metricool (brand/blogId 7989245).

## Daily steps
1. Read `log.md` to see recent topics; pick the next topic from the rotation below, not used in the last 14 days.
2. Write `posts/YYYY-MM-DD.json` (fields: kicker, headline with `\n` and `*accent*`, body, bullets ≤3, cta, theme lime (brand default)|cyan|amber|red).
   Headline ≤ 3 short lines, ~22 characters per line max.
3. Render: `python3 tools/render.py posts/YYYY-MM-DD.json posts/YYYY-MM-DD.png`, then look at the PNG to check nothing overflows.
4. Commit and push to `main`. Image URL:
   `https://raw.githubusercontent.com/blockmaxx/blockmaxx/main/social/posts/YYYY-MM-DD.png`
   Confirm the URL returns HTTP 200 before scheduling.
5. Schedule in Metricool: instagram POST, autoPublish true, 13:09 that day, caption (hook line + 2–4 short lines + CTA "DM us or visit blkmaxx.com" + 8–12 relevant hashtags).
6. Append a line to `log.md`: date | topic | headline.

## Topic rotation
- What PPF is and how it works
- Self-healing PPF (heat removes swirl marks)
- Rock chips on highways — PPF as insurance
- Gloss vs matte (satin) PPF
- Full front vs full body coverage
- PPF vs ceramic coating (and combining both)
- Security film for car windows (anti-smash, anti-theft)
- Security film for homes and storefronts (break-in delay)
- Heat rejection & UV protection (99% UV, interior protection)
- Privacy / tint levels explained
- Myth vs fact (e.g. "PPF yellows" — modern films don't)
- Aftercare tips (wash after 7 days, avoid pressure washer at edges)
- Resale value protection
- Behind the install (process steps)
- New car? Protect it before the first drive
- Warranty & film quality
- Seasonal: summer heat, holidays, road trips
- FAQ: how long does install take

Never invent prices, promotions, warranty years or customer reviews — keep claims general unless the owner provides specifics.
