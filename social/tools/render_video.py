#!/usr/bin/env python3
"""Render a Blockmaxx Instagram Reel (1080x1920 MP4, ~10 s) from the same JSON
spec used by render.py. Same brand style: charcoal, Blockmaxx green, real logo.

Usage: python3 render_video.py spec.json output.mp4 [--seconds 10] [--fps 30]

Animation is plain CSS; each frame is captured deterministically by pausing all
animations and seeking them to the frame time, then piped into ffmpeg.
"""
import json, sys, html, re, os, tempfile, subprocess, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")

BG = "#101417"
GREEN = "#8AD230"
GREY = "#9BA1A6"
WHITE = "#F2F4F5"
W, H = 1080, 1920


def accentize(text):
    t = html.escape(text)
    return re.sub(r"\*(.+?)\*", rf'<span style="color:{GREEN}">\1</span>', t)


def build(spec):
    logo = "file://" + os.path.join(ASSETS, "logo_white.png")
    mark = "file://" + os.path.join(ASSETS, "mark_white.png")

    # Headline: balance *accents* across lines, then reveal line by line
    raw_lines = spec["headline"].split("\n")
    lines, open_star = [], False
    for ln in raw_lines:
        s = ("*" if open_star else "") + ln
        open_star = s.count("*") % 2 == 1
        if open_star:
            s += "*"
        lines.append(s)
    t0 = 1.0
    h1 = ""
    for i, ln in enumerate(lines):
        h1 += (f'<span class="ln"><span class="in" style="animation-delay:{t0 + i*0.32:.2f}s">'
               f'{accentize(ln)}</span></span>')
    t = t0 + len(lines) * 0.32 + 0.15

    rule_t = t
    body_t = t + 0.35
    body = (f'<p class="body fu" style="animation-delay:{body_t:.2f}s">{html.escape(spec["body"])}</p>'
            if spec.get("body") else "")
    bt = body_t + (0.9 if body else 0.3)
    items = ""
    for i, b in enumerate(spec.get("bullets", [])[:3]):
        d = bt + i * 0.45
        items += (f'<li class="fl" style="animation-delay:{d:.2f}s"><span class="sq">'
                  f'<span class="ck" style="animation-delay:{d+0.2:.2f}s"></span></span>{html.escape(b)}</li>')
    blist = f"<ul>{items}</ul>" if items else ""
    cta_t = bt + max(1, len(spec.get("bullets", [])[:3])) * 0.45 + 0.3
    cta = (f'<div class="cta pop" style="animation-delay:{cta_t:.2f}s, {cta_t+0.6:.2f}s">'
           f'{html.escape(spec["cta"])}</div>' if spec.get("cta") else "")

    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: I; src: url('file:///usr/share/fonts/opentype/inter/Inter-Medium.otf'); font-weight: 500; }}
@font-face {{ font-family: I; src: url('file:///usr/share/fonts/opentype/inter/Inter-Bold.otf'); font-weight: 700; }}
@font-face {{ font-family: I; src: url('file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'); font-weight: 800; }}
@font-face {{ font-family: ID; src: url('file:///usr/share/fonts/opentype/inter/InterDisplay-Black.otf'); font-weight: 900; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
body {{ width:{W}px; height:{H}px; background:{BG}; color:{WHITE}; font-family:I, sans-serif; overflow:hidden; position:relative; }}
.mark {{ position:absolute; right:-260px; top:520px; width:1150px; opacity:.05; filter:blur(1.5px);
  animation: drift 12s linear both; }}
@keyframes drift {{ from {{ transform: translateY(40px) scale(1.0); }} to {{ transform: translateY(-60px) scale(1.08); }} }}
/* green "film application" sweep at the start */
.sweep {{ position:absolute; top:0; bottom:0; width:220px; left:-260px;
  background:linear-gradient(90deg, transparent, {GREEN}55 40%, {GREEN} 50%, {GREEN}55 60%, transparent);
  animation: sweep .9s cubic-bezier(.6,0,.3,1) .05s both; z-index:5; }}
@keyframes sweep {{ from {{ left:-260px; }} to {{ left:{W+40}px; }} }}
.wrap {{ position:absolute; left:0; right:0; top:0; bottom:110px; padding:230px 92px 300px; display:flex; flex-direction:column; }}
.logo {{ width:440px; animation: fade .6s ease-out .3s both; }}
.main {{ margin:auto 0; }}
.kicker {{ font-weight:700; font-size:30px; letter-spacing:6px; color:{GREEN}; text-transform:uppercase; margin-bottom:40px;
  animation: slideR .6s cubic-bezier(.2,.8,.2,1) .65s both; }}
h1 {{ font-family:ID, I, sans-serif; font-weight:900; font-size:110px; line-height:1.02; letter-spacing:-1px; text-transform:uppercase; }}
.ln {{ display:block; overflow:hidden; padding-bottom:4px; }}
.in {{ display:block; animation: rise .55s cubic-bezier(.2,.8,.2,1) both; }}
.rule {{ width:140px; height:10px; background:{GREEN}; margin:52px 0 0; transform-origin:left;
  animation: grow .5s cubic-bezier(.2,.8,.2,1) {rule_t:.2f}s both; }}
.body {{ margin-top:48px; font-weight:500; font-size:40px; line-height:1.42; color:{GREY}; }}
ul {{ list-style:none; margin-top:44px; }}
li {{ display:flex; align-items:center; font-weight:700; font-size:40px; margin:22px 0; }}
.sq {{ width:36px; height:36px; border:3px solid {GREEN}; border-radius:7px; margin-right:28px; flex:none; position:relative; }}
.ck {{ position:absolute; left:10px; top:3px; width:10px; height:18px; border:solid {GREEN}; border-width:0 5px 5px 0;
  transform:rotate(45deg); animation: fade .25s ease-out both; }}
.cta {{ width:fit-content; margin-top:64px; background:{GREEN}; color:{BG}; font-weight:800; font-size:32px; letter-spacing:4px;
  text-transform:uppercase; padding:28px 46px; border-radius:10px; }}
.pop {{ animation: pop .5s cubic-bezier(.2,1.4,.4,1) both, pulse 1.6s ease-in-out infinite; }}
.fu {{ animation: fadeUp .6s cubic-bezier(.2,.8,.2,1) both; }}
.fl {{ animation: slideR .45s cubic-bezier(.2,.8,.2,1) both; }}
.bar {{ position:absolute; left:0; right:0; bottom:0; height:110px; background:{GREEN}; color:{BG};
  display:flex; align-items:center; justify-content:center; font-weight:800; font-size:27px; letter-spacing:4px;
  animation: barUp .6s cubic-bezier(.2,.8,.2,1) .4s both; }}
@keyframes fade {{ from {{ opacity:0; }} to {{ opacity:1; }} }}
@keyframes rise {{ from {{ transform:translateY(105%); }} to {{ transform:translateY(0); }} }}
@keyframes grow {{ from {{ transform:scaleX(0); }} to {{ transform:scaleX(1); }} }}
@keyframes fadeUp {{ from {{ opacity:0; transform:translateY(30px); }} to {{ opacity:1; transform:none; }} }}
@keyframes slideR {{ from {{ opacity:0; transform:translateX(-40px); }} to {{ opacity:1; transform:none; }} }}
@keyframes pop {{ from {{ opacity:0; transform:scale(.6); }} to {{ opacity:1; transform:scale(1); }} }}
@keyframes pulse {{ 0%,100% {{ box-shadow:0 0 0 0 {GREEN}00; }} 50% {{ box-shadow:0 0 0 14px {GREEN}33; }} }}
@keyframes barUp {{ from {{ transform:translateY(100%); }} to {{ transform:none; }} }}
</style></head><body>
<img class="mark" src="{mark}">
<div class="sweep"></div>
<div class="wrap">
 <img class="logo" src="{logo}">
 <div class="main"><div class="kicker">{html.escape(spec.get('kicker',''))}</div>
  <h1>{h1}</h1><div class="rule"></div>{body}{blist}{cta}</div>
</div>
<div class="bar">BLKMAXX.COM · DESIGNED IN LAS VEGAS, NEVADA</div>
</body></html>"""


SEEK_JS = """(ms) => { for (const a of document.getAnimations()) { a.pause(); a.currentTime = ms; } }"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--seconds", type=float, default=10.0)
    ap.add_argument("--fps", type=int, default=30)
    a = ap.parse_args()
    from playwright.sync_api import sync_playwright
    spec = json.load(open(a.spec))
    fd, tmp = tempfile.mkstemp(suffix=".html")
    with os.fdopen(fd, "w") as f:
        f.write(build(spec))
    n = int(a.seconds * a.fps)
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "image2pipe", "-framerate", str(a.fps), "-c:v", "mjpeg", "-i", "-",
        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
        "-shortest", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
        "-pix_fmt", "yuv420p", "-r", str(a.fps), "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto("file://" + tmp, wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        for i in range(n):
            pg.evaluate(SEEK_JS, i * 1000.0 / a.fps)
            ff.stdin.write(pg.screenshot(type="jpeg", quality=95))
        b.close()
    ff.stdin.close()
    rc = ff.wait()
    os.unlink(tmp)
    sys.exit(rc)


if __name__ == "__main__":
    main()
