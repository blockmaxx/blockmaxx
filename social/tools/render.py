#!/usr/bin/env python3
"""Render a Blockmaxx Instagram post (1080x1350 PNG) from a JSON spec.

Usage: python3 render.py spec.json output.png

spec fields:
  kicker   short label above the headline, e.g. "PPF TIP"
  headline main text (use \n for line breaks; wrap a word in *stars* for accent color)
  body     optional supporting sentence
  bullets  optional list of up to 4 short strings
  cta      optional call to action, e.g. "Book your install today"
  theme    optional: "cyan" (default), "amber", "red"
"""
import json, sys, html, re
from playwright.sync_api import sync_playwright

LIME = "#C6F21E"  # Blockmaxx brand lime (adjust to exact brand hex)
THEMES = {
    "lime": LIME,
    "cyan": "#3DD6F5",
    "amber": "#F5B83D",
    "red": "#FF4D4D",
}

def accentize(text, color):
    t = html.escape(text)
    t = re.sub(r"\*(.+?)\*", rf'<span style="color:{color}">\1</span>', t)
    return t.replace("\n", "<br>")

def build(spec):
    c = THEMES.get(spec.get("theme", "lime"), THEMES["lime"])
    bullets = "".join(
        f'<li><span class="dot" style="background:{c}"></span>{html.escape(b)}</li>'
        for b in spec.get("bullets", [])[:4]
    )
    body = f'<p class="body">{html.escape(spec["body"])}</p>' if spec.get("body") else ""
    blist = f'<ul>{bullets}</ul>' if bullets else ""
    cta = (f'<div class="cta" style="border-color:{c};color:{c}">{html.escape(spec["cta"])}</div>'
           if spec.get("cta") else "")
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: M; src: url('file:///usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'); font-weight: 100 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; font-family:M, sans-serif; color:#fff; overflow:hidden;
  background: radial-gradient(1200px 900px at 85% -10%, #1d2530 0%, #0b0d10 55%, #050607 100%); position:relative; }}
.sheen {{ position:absolute; top:-200px; left:-300px; width:900px; height:1900px; transform:rotate(28deg);
  background: linear-gradient(90deg, rgba(255,255,255,0) 0%, rgba(255,255,255,.05) 45%, rgba(255,255,255,0) 100%); }}
.grid {{ position:absolute; inset:0; background-image: linear-gradient(rgba(255,255,255,.025) 1px, transparent 1px),
  linear-gradient(90deg, rgba(255,255,255,.025) 1px, transparent 1px); background-size: 54px 54px; }}
.wrap {{ position:absolute; inset:0; padding:90px 88px; display:flex; flex-direction:column; }}
.top {{ display:flex; justify-content:space-between; align-items:center; }}
.logo {{ font-weight:900; font-size:40px; letter-spacing:10px; }}
.logo span {{ color:{c}; }}
.tag {{ font-weight:600; font-size:22px; letter-spacing:4px; color:#9aa4ae; }}
.main {{ margin-top:auto; margin-bottom:auto; }}
.kicker {{ display:inline-block; font-weight:700; font-size:26px; letter-spacing:6px; color:{c};
  border-left:6px solid {c}; padding-left:20px; margin-bottom:40px; }}
h1 {{ font-weight:900; font-size:96px; line-height:1.02; letter-spacing:-1px; text-transform:uppercase; }}
.body {{ margin-top:40px; font-weight:500; font-size:36px; line-height:1.4; color:#c9d1d9; max-width:880px; }}
ul {{ list-style:none; margin-top:44px; }}
li {{ display:flex; align-items:center; font-weight:600; font-size:36px; margin:20px 0; color:#e6ebef; }}
.dot {{ width:16px; height:16px; border-radius:50%; margin-right:26px; flex:none; }}
.bottom {{ display:flex; justify-content:space-between; align-items:center; }}
.cta {{ font-weight:700; font-size:28px; letter-spacing:2px; text-transform:uppercase; border:3px solid; padding:20px 34px; border-radius:60px; }}
.site {{ font-weight:600; font-size:26px; color:#9aa4ae; letter-spacing:2px; }}
</style></head><body><div class="grid"></div><div class="sheen"></div>
<div class="wrap">
 <div class="top"><div class="logo">BLOCK<span>MAXX</span></div><div class="tag">SECURITY FILM · PPF</div></div>
 <div class="main"><div class="kicker">{html.escape(spec.get('kicker','').upper())}</div>
  <h1>{accentize(spec['headline'], c)}</h1>{body}{blist}</div>
 <div class="bottom">{cta}<div class="site">blkmaxx.com</div></div>
</div></body></html>"""

def main():
    spec = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        import tempfile, os
        fd, tmp = tempfile.mkstemp(suffix=".html")
        with os.fdopen(fd, "w") as f:
            f.write(build(spec))
        pg.goto("file://" + tmp, wait_until="networkidle")
        os.unlink(tmp)
        pg.wait_for_timeout(300)
        pg.screenshot(path=out, type="png")
        b.close()

if __name__ == "__main__":
    main()
