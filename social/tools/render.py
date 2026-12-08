#!/usr/bin/env python3
"""Render a Blockmaxx Instagram post (1080x1350 PNG) from a JSON spec, in the
Blockmaxx brand style (dark charcoal + Blockmaxx green, as on the PPF roll seal).

Usage: python3 render.py spec.json output.png

spec fields:
  kicker   short label above the headline, e.g. "PAINT PROTECTION FILM"
  headline main text (use \n for line breaks; wrap words in *stars* for green)
  body     optional supporting sentence
  bullets  optional list of up to 3 short strings
  cta      optional call to action, e.g. "Book your install"
"""
import json, sys, html, re, os, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")

# Brand palette (sampled from Blockmaxx PPF roll seal / labels)
BG = "#101417"       # charcoal background
PANEL = "#1E2225"    # secondary dark
GREEN = "#8AD230"    # Blockmaxx green
GREY = "#9BA1A6"     # secondary text
WHITE = "#F2F4F5"

def accentize(text):
    t = html.escape(text)
    t = re.sub(r"\*(.+?)\*", rf'<span style="color:{GREEN}">\1</span>', t)
    return t.replace("\n", "<br>")

def build(spec):
    logo = "file://" + os.path.join(ASSETS, "logo_white.png")
    mark = "file://" + os.path.join(ASSETS, "mark_white.png")
    bullets = "".join(
        f'<li><span class="sq"></span>{html.escape(b)}</li>' for b in spec.get("bullets", [])[:3]
    )
    body = f'<p class="body">{html.escape(spec["body"])}</p>' if spec.get("body") else ""
    blist = f"<ul>{bullets}</ul>" if bullets else ""
    cta = f'<div class="cta">{html.escape(spec["cta"])}</div>' if spec.get("cta") else ""
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: I; src: url('file:///usr/share/fonts/opentype/inter/Inter-Medium.otf'); font-weight: 500; }}
@font-face {{ font-family: I; src: url('file:///usr/share/fonts/opentype/inter/Inter-Bold.otf'); font-weight: 700; }}
@font-face {{ font-family: I; src: url('file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'); font-weight: 800; }}
@font-face {{ font-family: ID; src: url('file:///usr/share/fonts/opentype/inter/InterDisplay-Black.otf'); font-weight: 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:1080px; height:1350px; background:{BG}; color:{WHITE}; font-family:I, sans-serif; overflow:hidden; position:relative; }}
.mark {{ position:absolute; right:-170px; top:300px; width:880px; opacity:.045; filter: blur(1.5px); }}
.wrap {{ position:absolute; left:0; right:0; top:0; bottom:96px; padding:96px 92px 80px; display:flex; flex-direction:column; }}
.logo {{ width:400px; }}
.main {{ margin:auto 0; padding-top:40px; }}
.kicker {{ font-weight:700; font-size:26px; letter-spacing:6px; color:{GREEN}; text-transform:uppercase; margin-bottom:34px; }}
h1 {{ font-family:ID, I, sans-serif; font-weight:900; font-size:100px; line-height:1.0; letter-spacing:-1px; text-transform:uppercase; }}
.rule {{ width:120px; height:8px; background:{GREEN}; margin:44px 0 0; }}
.body {{ margin-top:40px; font-weight:500; font-size:35px; line-height:1.42; color:{GREY}; max-width:860px; }}
ul {{ list-style:none; margin-top:40px; }}
li {{ display:flex; align-items:center; font-weight:700; font-size:35px; margin:18px 0; }}
.sq {{ width:30px; height:30px; border:3px solid {GREEN}; border-radius:6px; margin-right:26px; flex:none; position:relative; }}
.sq::after {{ content:''; position:absolute; left:8px; top:2px; width:8px; height:15px; border:solid {GREEN}; border-width:0 4px 4px 0; transform:rotate(45deg); }}
.cta {{ align-self:flex-start; background:{GREEN}; color:{BG}; font-weight:800; font-size:28px; letter-spacing:4px; text-transform:uppercase; padding:24px 40px; border-radius:8px; }}
.bar {{ position:absolute; left:0; right:0; bottom:0; height:96px; background:{GREEN}; color:{BG};
  display:flex; align-items:center; justify-content:center; font-weight:800; font-size:25px; letter-spacing:4px; }}
</style></head><body>
<img class="mark" src="{mark}">
<div class="wrap">
 <img class="logo" src="{logo}">
 <div class="main"><div class="kicker">{html.escape(spec.get('kicker',''))}</div>
  <h1>{accentize(spec['headline'])}</h1><div class="rule"></div>{body}{blist}</div>
 {cta}
</div>
<div class="bar">BLKMAXX.COM · DESIGNED IN LAS VEGAS, NEVADA</div>
</body></html>"""

def main():
    from playwright.sync_api import sync_playwright
    spec = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    fd, tmp = tempfile.mkstemp(suffix=".html")
    with os.fdopen(fd, "w") as f:
        f.write(build(spec))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto("file://" + tmp, wait_until="networkidle")
        pg.wait_for_timeout(300)
        pg.screenshot(path=out, type="png")
        b.close()
    os.unlink(tmp)

if __name__ == "__main__":
    main()
