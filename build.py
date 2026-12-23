#!/usr/bin/env python3
"""Static build: python3 build.py [--prod | --pages]
--prod uses real riverxia.sh links; default uses local paths for preview.
Each dist/<sub> is one deployable site root (see deploy.sh).
--pages assembles the GitHub Pages site in dist/pages-build/www/."""
import datetime, html, json, os, re, shlex, shutil, subprocess, sys
from collections import Counter
from importlib.util import find_spec
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo
import markdown
from scripts.check_links import validate_links

if find_spec("pygments") is None:
    sys.exit("syntax highlighting requires Pygments (run `make deps` first)")

ROOT = Path(__file__).parent
POSTS = ROOT / "posts"
DIST = ROOT / "dist"
DOMAIN = "riverxia.sh"
PROD = "--prod" in sys.argv
PAGES = "--pages" in sys.argv
PAGES_ORIGIN = "https://riverxia.github.io"
# scheduled posts: a post whose `date:` is after today (America/New_York) is hidden until that day.
# INCLUDE_FUTURE=1 shows them anyway (the preview target does).
TODAY = datetime.datetime.now(ZoneInfo("America/New_York")).date().isoformat()
INCLUDE_FUTURE = os.environ.get("INCLUDE_FUTURE") == "1"
HIDDEN = []  # slugs held back as scheduled; filled by load_posts

TEAMS = [
    ("idktheflag", "founded and captained (formerly)", "#58 global, #7 in the US (2026)", "https://ctftime.org/team/419270"),
    ("B4 (Bishkek Bureau of Binary Bandits)", "one of ~5 core members (team founded and captained by Vakuum)", "#10 global (2026)", "https://ctftime.org/team/431075"),
]
SOCIALS = [
    ("github", "https://github.com/Riverxia"),
    ("ctftime", "https://ctftime.org/user/249194"),
    ("osu!", "https://osu.ppy.sh/users/34415790"),
    ("ao3", "https://archiveofourown.org/users/Riverxia"),
]
SUBS = [("home", "www"), ("blog", "blog"), ("projects", "projects"), ("uses", "uses"), ("dots", "dots"), ("paste", "paste"), ("guestbook", "guestbook")]
SERIES = {
    "computing-but-disrespectful": (
        "Computing, but Disrespectful",
        "An unnecessarily comprehensive guide to humanity's increasingly elaborate methods of manipulating electricity.",
    ),
}
WORDS_PER_MINUTE = 225

ABOUT = [
    "hi! i'm riverxia (i go by river). rawr. i'm a high school hacker and programmer who lives mostly in a terminal.",
    "i captained idktheflag, one of the top high school CTF teams in the US. i mostly play crypto, web and reversing. when i'm not solving CTFs i'm building things: a CTF platform in rust, a poetry editor that scans your verse as you type, a self-hosted mail server, a school LMS client for my terminal.",
    "started programming at 7 and never stopped. competitive programming (USACO Platinum), algorithms, data structures, web dev. also osu! (top 200k global). this blog is where the writeups, rants and build logs end up.",
]
AWARDS = [
    ("National Cyber League 2026", "#1 HS / #5 overall. captain of the top high school team."),
    ("Lockheed CyberQuest 2026", "1st place, full solve, 5230 pts."),
    ("picoCTF 2026", "#14 HS / #35 global, full solve (14,500 pts)."),
    ("picoCTF 2025", "2nd place, middle school."),
    ("USACO Platinum", "full score on Gold, in-contest promotion."),
    ("CMIMC Programming 2025", "1st in the DE-Shaw problem."),
    ("MetaCTF Flash CTF 2026", "12th, full solve (individual)."),
    ("picoMini by CMU-Africa 2025", "20th globally."),
    ("Science Bowl MS 2024", "9th place."),
]
SKILLS = {
    "languages": "Python, JS/TS, C++, Java, Rust, Go",
    "tools": "React/Next.js, Node.js, TensorFlow, Q#, Git, Azure",
    "areas": "algorithms, web, cybersecurity, game dev",
}
USES = {
    "desktop & shell": [("arch + hyprland", "daily driver, tiling wm (fedora userland with mostly arch components)"), ("ghostty", "terminal. i do basically everything in it"),
                        ("fish + zoxide", "shell, and `z` instead of `cd`"), ("neovim", "custom config tuned for speed and competitive programming (see Neovim Dots on the projects page)"),
                        ("mpv, ffmpeg, yt-dlp", "media, from the terminal")],
    "languages & tooling": [("python + uv", "scripts, CTF tooling, this site's build"), ("rust + cargo", "cctf.rs, bromine-tui, anything that should be fast and correct"),
                            ("c++", "competitive programming"), ("js/ts + bun", "web stuff"), ("go", "game server work"), ("git + gh", "obviously")],
    "ctf toolbox": [("ida pro + binary ninja", "reversing, personal licenses for both"), ("pwntools, z3, sage", "the usual crypto and pwn kit"),
                    ("binwalk, zsteg, exiftool", "forensics and stego triage"), ("netcat, curl, mitmproxy", "web and traffic poking, all from the terminal")],
    "infra": [("GitHub Pages", "serves this site and its terminal downloads"), ("cloudflare workers", "static assets and edge services on the original deployment"), ("ovh vps", "mail (postfix, dovecot, rspamd, opendkim, roundcube) and dev stacks"),
              ("docker + kubernetes", "per-team challenge instancing for cctf.rs"), ("tailscale", "private networking between machines")],
    "this site": [("python-markdown + pygments", "posts are markdown files, built to static html"), ("katex", "math rendered at build time, no client js"),
                  ("make", "one command builds, checks, deploys and verifies everything")],
}
# (name, github repo, short description, install note). name = the ~/.config/<name> it links to.
DOTS = [
    ("hypr", "Riverxia/hypr", "hyprland lua config (EVA-00 // ASAHI): modules, binds, animations, a CIELAB k-means color pipeline, QML lockscreen", "built for apple silicon / asahi; needs a hyprland with lua config support"),
    ("quickshell", "Riverxia/quickshell", "the bar, wallpaper picker, mpris + karaoke lyrics, notification daemon, weather dashboard (Material You via matugen)", "needs quickshell and matugen; wallpaper picker: touch /tmp/qs-wallpaper-picker"),
    ("nvim", "Riverxia/nvim-dots", "neovim, from the ground up. lazy.nvim, custom dashboard", "avante.nvim needs `make BUILD_FROM_SOURCE=true` in its lazy dir"),
    ("fish", "Riverxia/fish-config", "fish shell: tide prompt, abbreviations, zoxide, helper functions", "some functions assume my machine (playerctl, zenity, ...)"),
    ("fastfetch", "Riverxia/fastfetch", "the NERV / MAGI fastfetch layouts, wide and narrow, with colorsync", "wants a terminal that can show images (ghostty)"),
    ("ghostty", "Riverxia/ghostty", "terminal config plus GLSL shaders", ""),
    ("mpv", "Riverxia/mpv", "mpv config, scripts and fonts", ""),
    ("yazi", "Riverxia/yazi", "yazi file manager keymap and theme", ""),
    ("rofi", "Riverxia/rofi", "launcher, clipboard and wallpaper menus", ""),
    ("swaync", "Riverxia/swaync", "notification center theme and toggles", ""),
    ("matugen", "Riverxia/matugen", "color templates that retheme everything from the wallpaper", "templates write into the other configs, install it alongside them"),
]
DOT_SHOTS = [("terminal-wide", "terminal + fastfetch (NERV layout)"), ("wallpaper-switcher-1", "wallpaper picker in quickshell"), ("dashboard-clear", "weather / calendar dashboard"),
             ("quickshell-mpris", "mpris player"), ("quickshell-karaoke", "karaoke lyrics + cava visualizer"), ("rofi", "rofi launcher"),
             ("nvim-dash", "neovim dashboard"), ("fastfetch-colorsync-wide", "colorsync: everything recolors from the wallpaper"), ("lockscreen", "QML lockscreen")]
PROJECTS = [
    ("Talon", "2026", "a student workspace that pulls in school assignments, estimates the work, and fits study blocks around the rest of your day. built with Hawk².", "TypeScript, Bun, PWA", "aluminum-prehistory-of-hawk2"),
    ("LMSpec", "2026", "an open interoperability spec for learning management systems. providers expose assignments, grades, capabilities, and sync through a shared contract.", "Protocol Buffers, gRPC, Buf", "aluminum-prehistory-of-hawk2"),
    ("OpenShelf", "2026, wip", "an open-source Droppy replacement for macOS with Droplet compatibility.", "Swift, SwiftUI, AppKit, native macOS frameworks", ""),
    ("cctf.rs", "2026", "CTFd rebuilt from scratch in Rust. hand-rolled SMTP/JWT, rhai scripting, per-team k8s instancing.", "Rust, Kubernetes", "cctf-rs"),
    ("Prosody Writer", "2026", "realtime poetry editor: live stress, meter, rhyme, sound devices and form detection. an incremental DP over the full Prosodic library, so scansion never enumerates pronunciations.", "Python, FastAPI, Prosodic, JavaScript", "prosody-writer"),
    ("Personal Website", "2026", "this site. static pages, a curl-able terminal version, and a one-line dotfiles installer.", "Python, HTML, CSS", "website-is-a-makefile"),
    ("paste.riverxia.sh", "2026", "tiny text pastebin: curl it, expiring pastes, delete tokens, rate limited.", "JavaScript, Cloudflare Durable Objects", ""),
    ("Hyprland dots", "2025-2026", "from-scratch hyprland rice on apple silicon: lua config, quickshell UI, CIELAB wallpaper color pipeline. installs with one curl.", "Lua, QML, Python, GLSL", ""),
    ("AI Vision Assistant", "2025, wip", "real-time visual analysis assistant.", "Python, TensorFlow, OpenCV", ""),
    ("Neovim Dots", "2025-2026, wip", "custom neovim config for speed and competitive programming.", "Lua, Vimscript", "nvim-is-the-goat"),
    ("Aluminum (HCHS Alt)", "2025-2026, wip", "reverse engineered Blackbaud client. closed source.", "Python, Flask, Node.js", ""),
    ("CP Trainer", "2024", "practice algorithm problems with automated testing.", "Next.js, Node.js, PostgreSQL", ""),
    ("osu! Analyzer", "2024, deprecated", "gameplay data analysis.", "Python, Flask, TensorFlow", ""),
]
PROJECT_LINKS = {
    "Talon": [("repo", "https://github.com/hawk-2/talonLMS-prod")],
    "LMSpec": [("repo", "https://github.com/hawk-2/LMSpec")],
    "paste.riverxia.sh": [("try it", "https://paste.riverxia.sh")],
    "Hyprland dots": [("repo", "https://github.com/Riverxia/dotfiles")],
    "cctf.rs": [("repo", "https://github.com/Riverxia/cctf.rs")],
    "Prosody Writer": [("repo", "https://github.com/Riverxia/prosody-writer")],
    "Neovim Dots": [("repo", "https://github.com/Riverxia/nvim-dots")],
}
SELECTED_PROJECTS = {
    "Prosody Writer": {
        "summary": "A poetry editor that scans stress and meter as you type. Its incremental parser reuses work across edits.",
        "image": ("blog", "assets/prosody-writer.webp", 1000, 617, "Prosody Writer showing two lines of verse alongside stress and meter analysis"),
        "flow": ("Browser editor", "FastAPI", "Prosodic pronunciations", "Incremental dynamic program"),
    },
    "cctf.rs": {
        "summary": "A headless CTF platform in Rust with live scoring and isolated challenge instances for each team.",
        "flow": ("Web UI or CLI", "Rust API · JSON + SSE", "Scoring and instance services", "PostgreSQL · Kubernetes"),
    },
    "Hyprland dots": {
        "summary": "A custom Hyprland desktop for Apple silicon with a Quickshell dashboard and wallpaper-driven colors.",
        "image": ("dots", "shots/terminal-wide.webp", 1600, 1000, "Hyprland desktop with the terminal and NERV-style Fastfetch dashboard"),
        "flow": ("Wallpaper", "CIELAB color extraction", "Shared theme", "Hyprland and Quickshell"),
    },
}
BUTTONS = [("GitHub", "#000", "#fff", SOCIALS[0][1]), ("CTFtime", "#900", "#fff", SOCIALS[1][1]),
           ("osu!", "#e4a", "#fff", SOCIALS[2][1]), ("AO3", "#900", "#fc9", SOCIALS[3][1])]

e = html.escape

# visitor counter: one Firestore REST call per browser session (rules: see README)
COUNTER_JS = """(function(){var P="riverxia-dev-portfolio",K="AIzaSyC1dC4f5h8_WeOQnvrblH3VJ8pdeU4Iey4",
D="projects/"+P+"/databases/(default)/documents",U="https://firestore.googleapis.com/v1/",el=document.getElementById("hits");
function show(n){el.textContent=String(n).padStart(7,"0")}
function seen(){try{return sessionStorage.getItem("hit")}catch(x){return 1}}
function mark(){try{sessionStorage.setItem("hit","1")}catch(x){}}
if(seen()){fetch(U+D+"/counters/visits?key="+K).then(function(r){return r.json()}).then(function(d){show(d.fields.count.integerValue)}).catch(function(){})}
else{fetch(U+D+":commit?key="+K,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({writes:[{transform:{document:D+"/counters/visits",fieldTransforms:[{fieldPath:"count",increment:{integerValue:"1"}}]}}]})})
.then(function(r){return r.json()}).then(function(d){show(d.writeResults[0].transformResults[0].integerValue);mark()}).catch(function(){})}})();"""


# blog tag filter: progressive enhancement, without js the full list just stays visible
TAG_JS = "<script>" + """(function(){var li=[].slice.call(document.querySelectorAll("#posts li")),ch=[].slice.call(document.querySelectorAll("#tagbar a")),none=document.getElementById("none");
function cur(){return new URLSearchParams(location.search).get("tag")||""}
function apply(t){var n=0;li.forEach(function(x){var hide=!!t&&(","+x.dataset.tags+",").indexOf(","+t+",")<0;x.hidden=hide;if(!hide)n++});
ch.forEach(function(a){a.classList.toggle("on",a.dataset.tag===t)});none.hidden=n>0;document.title=(t?"#"+t+" - ":"")+"blog - riverxia"}
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[data-tag]");if(!a||e.metaKey||e.ctrlKey||e.shiftKey)return;
e.preventDefault();var t=a.dataset.tag;history.pushState(null,"",t?"?tag="+encodeURIComponent(t):location.pathname);apply(t)});
window.addEventListener("popstate",function(){apply(cur())});apply(cur())})();""" + "</script>"


# --- math: $inline$ and $$display$$ are rendered to static HTML at build time with KaTeX (node) ---
CODE_RE = re.compile(r"```.*?```|`[^`\n]*`", re.S)
DISPLAY_RE = re.compile(r"\$\$(.+?)\$\$", re.S)
INLINE_RE = re.compile(r"(?<![\\$])\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\d)")


def extract_math(text):
    """swap math for MATHXnX tokens (code spans/blocks are left alone); returns (text, [(display, latex)])."""
    codes, exprs = [], []
    t = CODE_RE.sub(lambda m: (codes.append(m.group(0)), f"\x01C{len(codes) - 1}\x01")[1], text)

    def disp(m):
        exprs.append((True, m.group(1).strip()))
        return f"\n\nMATHX{len(exprs) - 1}X\n\n"

    def inl(m):
        exprs.append((False, m.group(1)))
        return f"MATHX{len(exprs) - 1}X"

    t = INLINE_RE.sub(inl, DISPLAY_RE.sub(disp, t))
    t = re.sub(r"\x01C(\d+)\x01", lambda m: codes[int(m.group(1))], t)
    return t, exprs


def render_math(htmltext, exprs):
    if not exprs:
        return htmltext
    out = subprocess.run(["node", str(ROOT / "render_math.js")], input=json.dumps([{"e": e, "d": d} for d, e in exprs]),
                         capture_output=True, text=True, cwd=ROOT)
    if out.returncode != 0:
        sys.exit("math rendering failed (run `npm install` first):\n" + out.stderr)
    rendered = json.loads(out.stdout)
    for i, (d, _) in enumerate(exprs):
        tok = f"MATHX{i}X"
        if d:
            htmltext = htmltext.replace(f"<p>{tok}</p>", f'<div class="math-display">{rendered[i]}</div>').replace(tok, rendered[i])
        else:
            htmltext = htmltext.replace(tok, rendered[i])
    return htmltext


def url(sub, path=""):
    if PAGES:
        return f"/{path}" if sub == "www" else f"/{sub}/{path}"
    if not PROD:
        return f"/{sub}/{path}"
    host = DOMAIN if sub == "www" else f"{sub}.{DOMAIN}"
    return f"https://{host}/{path}"


def public_url(sub, path=""):
    if PROD and not PAGES:
        return url(sub, path)
    prefix = "" if sub == "www" else f"{sub}/"
    return f"{PAGES_ORIGIN}/{prefix}{path}"


def project_links(title, post, link_to=url):
    links = list(PROJECT_LINKS.get(title, []))
    if post:
        links.append(("writeup", link_to("blog", f"{post}.html")))
    if title == "Hyprland dots":
        links.insert(0, ("gallery + installer", link_to("dots")))
    return links


def selected_projects():
    cards = []
    for title, project in SELECTED_PROJECTS.items():
        _, _, _, stack, post = next(p for p in PROJECTS if p[0] == title)
        links = " ".join(
            f'<a href="{e(href)}">[{e(label)}]</a>' for label, href in project_links(title, post)
        )
        media = ""
        if "image" in project:
            sub, path, width, height, alt = project["image"]
            src = url(sub, path)
            media = f'<a href="{src}"><img src="{src}" width="{width}" height="{height}" alt="{e(alt)}" loading="lazy" decoding="async"></a>'
        steps = "".join(f"<li>{e(step)}</li>" for step in project["flow"])
        diagram = f'<figure class="project-flow"><figcaption>Architecture</figcaption><ol>{steps}</ol></figure>'
        cards.append(
            f'<section class="box selected-project"><h3>{e(title)}</h3><p>{e(project["summary"])}</p>'
            f'<p class="dim">{e(stack)}</p><p>{links}</p>{media}{diagram}</section>'
        )
    return '<section class="selected-work"><h2>selected projects</h2><div class="selected-grid">' + "".join(cards) + "</div></section>"


def page(sub, title, body, desc="", extra="", head_extra=""):
    current = ' class="on" aria-current="page"'
    nav = "".join(
        f'<li><a{current if s == sub else ""} href="{url(s)}">{n}</a></li>'
        for n, s in SUBS if not (PAGES and s == "paste")
    )
    asset_base = "/" if PAGES else ""
    btns = "".join(f'<a class="b88" style="background:{bg};color:{fg}" href="{u or "#"}">{e(n)}</a>' for n, bg, fg, u in BUTTONS)
    button_html = f'<a href="{public_url("www")}"><img src="{public_url("www", "riverxia.gif")}" width="88" height="31" alt="riverxia"></a>'
    mq = " &#9733; ".join(["welcome to my site", "CTF player", "competitive programmer", "osu! enjoyer", "rust haver", "thanks for visiting"] * 2)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc or title)}">
<link rel="icon" type="image/png" sizes="16x16" href="{asset_base}favicon.png">
<link rel="stylesheet" href="{asset_base}style.css">
{head_extra}</head><body>
<a class="skip-link" href="#main-content">Skip to content</a>
<div class="top"><div class="logo"><a href="{url('www')}">river<span>xia</span></a></div>
<div class="marq"><span>{mq}</span></div></div>
<div class="frame site-frame">
<nav class="site-nav" aria-label="Main navigation">
<div class="box"><h3>~ menu ~</h3><ul class="menu">{nav}</ul></div>
</nav>
<main id="main-content" tabindex="-1">
{body}
<footer><hr>this page is best viewed in anything, at any resolution.<br>hand-made, no trackers. &copy; 2026 riverxia &middot; <a href="https://github.com/Riverxia/Profile-Website">source</a></footer>
</main>
<aside class="site-extras" aria-label="Elsewhere and site extras">
<div class="box"><h3>elsewhere</h3><div class="btns">{btns}</div></div>
<div class="box mybtn"><h3>link to me</h3><p><picture><source media="(prefers-reduced-motion: reduce)" srcset="{asset_base}riverxia.png"><img src="{asset_base}riverxia.gif" width="88" height="31" alt="riverxia site button"></picture></p>
<details><summary class="dim">copy the html</summary><textarea readonly rows="5" onfocus="this.select()">{e(button_html)}</textarea></details></div>
<div class="box"><h3>stats</h3><p class="cnt">you are visitor<br><b id="hits">???????</b></p></div>
</aside>
</div>
<script>{COUNTER_JS}</script>
{extra}
</body></html>
"""


def load_posts():
    """posts/<slug>.md -> url /<slug>.html. `id:` in front matter is the legacy numeric comment id (keeps old Firestore
    comments attached); posts without one use their slug as the comment key."""
    out = []
    for f in sorted(POSTS.glob("*.md")):
        t = f.read_text()
        meta, body = {}, t
        m = re.match(r"---\n(.*?)\n---\n(.*)", t, re.S)
        if m:
            for line in m.group(1).splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            body = m.group(2)
        legacy = int(meta["id"]) if meta.get("id", "").isdigit() else None
        series = meta.get("series")
        if series is not None and series not in SERIES:
            raise ValueError(f"{f.name}: unknown series {series!r}")
        # optional `time: HH:MM` orders posts that share a date (display shows only the date)
        when = meta.get("time", "") if re.fullmatch(r"\d{1,2}:\d{2}", meta.get("time", "")) else ""
        readable = re.sub(r"\]\([^\n)]*\)", "]", body)
        words = len(re.findall(r"[^\W_]+(?:[’'-][^\W_]+)*", readable))
        read_minutes = max(1, (words + WORDS_PER_MINUTE - 1) // WORDS_PER_MINUTE)
        out.append(dict(slug=f.stem, title=meta.get("title", f.stem), date=meta.get("date", ""), time=when.zfill(5) if when else "",
                        desc=meta.get("description", ""), tags=[x.strip() for x in meta.get("tags", "").split(",") if x.strip()],
                        body=body, series=series, read_minutes=read_minutes,
                        legacy_id=legacy, comment_key=str(legacy) if legacy is not None else f.stem))
    HIDDEN.clear()
    if not INCLUDE_FUTURE:
        HIDDEN.extend(p["slug"] for p in out if p["date"] > TODAY)
        out = [p for p in out if p["date"] <= TODAY]
    # newest first. same date: later `time:` first; posts without a time sort after those with one,
    # then by legacy id (higher = newer), then by slug so the order is always deterministic.
    out.sort(key=lambda p: (p["date"], p["time"], p["legacy_id"] or 0, p["slug"]), reverse=True)
    return out


def post_meta(post):
    return f'{post["date"]} &middot; {post["read_minutes"]} min read'


def build_series(posts):
    """Write series pages and return their links and installment navigation."""
    members = {}
    for post in reversed(posts):
        if post["series"]:
            members.setdefault(post["series"], []).append(post)

    links = []
    navigation = {}
    post_slugs = {post["slug"] for post in posts}
    for series, installments in members.items():
        slug = f"series-{series}"
        if slug in post_slugs:
            raise ValueError(f"series {series!r} and post {slug!r} share a URL")
        filename = f"{slug}.html"
        title, description = SERIES[series]
        series_link = f'<a href="{filename}">{e(title)}</a>'
        links.append(f"<li>{series_link}</li>")
        post_links = [f'<a href="{p["slug"]}.html">{e(p["title"])}</a>' for p in installments]
        entries = "".join(
            f'<li>{link} <span class="dim">{post_meta(p)}</span></li>'
            for p, link in zip(installments, post_links)
        )
        body = (f'<p><a href="{url("blog")}">&lt;&lt; back to blog</a></p>'
                f'<h1>{e(title)}</h1><p class="tagline">{e(description)}</p>'
                f'<section class="box"><ol class="loose">{entries}</ol></section>')
        (DIST / "blog" / filename).write_text(page("blog", f"{title} - riverxia", body, description))

        for i, post in enumerate(installments):
            label = f'{series_link} <span class="dim">({i + 1} of {len(installments)})</span>'
            previous = f"<li>Previous: {post_links[i - 1]}</li>" if i else ""
            following = f"<li>Next: {post_links[i + 1]}</li>" if i + 1 < len(installments) else ""
            navigation[post["slug"]] = (
                f'<nav class="box" aria-label="Series"><p>{label}</p>'
                + (f"<ul>{previous}{following}</ul>" if previous or following else "")
                + "</nav>"
            )
    index = f'<section class="box"><h2>Series</h2><ul>{"".join(links)}</ul></section>' if links else ""
    return index, navigation


def build_tui(posts):
    """dist/www/riverxia.sh: bash TUI of the site (template in tui/riverxia.sh, site data embedded as shell strings)."""
    host = lambda sub: public_url(sub).rstrip("/")
    installer = public_url("dots", "dots.sh")
    legacy = PROD and not PAGES
    services = [
        f"* {host('guestbook')} - guestbook, open to everyone: curl -d name=you -d message=hi guestbook.{DOMAIN}",
        f"* {host('paste')} - tiny text pastebin: echo hi | curl --data-binary @- paste.{DOMAIN}",
    ] if legacy else [f"* {host('guestbook')} - guestbook"]
    nl = "\n\n"
    texts = [
        nl.join(["## about", *ABOUT, "## elsewhere", *[f"* {n}: {u}" for n, u in SOCIALS],
                 "## skills", *[f"* {k}: {v}" for k, v in SKILLS.items()],
                 "## around the site", f"* {host('blog')} - writeups, rants, build logs", f"* {host('projects')} - things i made", f"* {host('uses')} - tools, languages, infra",
                 f"* {host('dots')} - hyprland rice + one-line installer (see the dots tab)",
                 *services]),
        "",  # posts tab is a list, generated at runtime
        nl.join(["## ctf teams", *[f"* {n} - {r}, {k} {u}" for n, r, k, u in TEAMS], "## awards & stuff", *[f"* {a} - {b}" for a, b in AWARDS]]),
        nl.join(["## projects", *[f"* {t} ({y}) - {d} stack: {s}" + "".join(f" [{n}: {u}]" for n, u in project_links(t, post, public_url))
                                  for t, y, d, s, post in PROJECTS if legacy or t != f"paste.{DOMAIN}"]]),
        nl.join(f"## {k}\n" + "\n".join(f"* {n} - {d}" for n, d in v) for k, v in USES.items()),
        nl.join(["## dots", f"hyprland on apple silicon, built from scratch. gallery: {host('dots')}",
                 "## install", f"* all of it, interactively: curl -fsSL {installer} | bash", f"* just some: curl -fsSL {installer} | bash -s -- --only nvim,ghostty,fish",
                 "* flags: --list --dry-run --all --yes. existing configs are moved to a backup, never deleted. no sudo.",
                 "## components", *[f"* {n} - {d} (github.com/{r})" for n, r, d, _ in DOTS]]),
    ]
    data = ["TAB_NAMES=(home posts ctf projects uses dots)"]
    data += [f"TEXT_{i}={shlex.quote(t)}" for i, t in enumerate(texts)]
    for var, key in (("P_SLUG", "slug"), ("P_DATE", "date"), ("P_TITLE", "title")):
        data.append(f"{var}=(" + " ".join(shlex.quote(p[key]) for p in posts) + ")")
    data.append("P_TAGS=(" + " ".join(shlex.quote(",".join(p["tags"])) for p in posts) + ")")
    data.append(f"BLOG={shlex.quote(host('blog'))}\nSITE={shlex.quote(host('www'))}")
    tpl = (ROOT / "tui" / "riverxia.sh").read_text()
    (DIST / "www" / "riverxia.sh").write_text(tpl.replace("#@DATA@", "\n".join(data)))


def build(posts):
    if DIST.exists():
        shutil.rmtree(DIST)
    css = (ROOT / "style.css").read_text()
    for _, sub in SUBS:
        (DIST / sub).mkdir(parents=True)
        (DIST / sub / "style.css").write_text(css)
        for f in ("riverxia.png", "riverxia.gif", "favicon.png"):
            shutil.copy(ROOT / "button" / f, DIST / sub / f)

    awards = "".join(f"<li><b>{e(a)}</b> <span class='dim'>&mdash; {e(b)}</span></li>" for a, b in AWARDS)
    sk = "".join(f"<li><b>{k}</b>: {e(v)}</li>" for k, v in SKILLS.items())
    teams = "".join(f'<li><b><a href="{u}">{e(n)}</a></b> <br><span class="dim">{e(r)} &middot; {e(k)}</span></li>' for n, r, k, u in TEAMS)
    latest = "".join(
        f'<li><time class="dim" datetime="{p["date"]}">{p["date"]}</time> '
        f'<a href="{url("blog", p["slug"] + ".html")}">{e(p["title"])}</a></li>'
        for p in posts[:6]
    )
    terminal = public_url("www", "riverxia.sh")
    installer = public_url("dots", "dots.sh")
    paste_link = "" if PAGES else f'<li><a href="{url("paste")}">paste</a> <span class="dim">tiny text pastebin</span></li>'
    body = f"""<div class="home-index">
<h1>~*~ hi, i'm river ~*~</h1>
<p class="tagline">ur friendly pansexual paragirlflux genderfae hecker/best otokonoko:3<br>aka gaslight gatekeep get shell (she/her/they/them)</p>
<section class="box home-about"><h2>about me</h2>
<figure class="home-mascot"><img src="favicon.png" alt="Nybble, the purple pixel-art mascot" width="96" height="96">
<figcaption><a href="{url('blog', 'nybble-but-management.html')}">Nybble</a><br><span class="dim">official site pet</span></figcaption></figure>
{''.join(f'<p>{e(x)}</p>' for x in ABOUT)}</section>
<div class="home-columns">
<div>
<section class="box"><h2>latest posts</h2><ul>{latest}</ul><p><a href="{url('blog')}">all posts and series</a></p></section>
<section class="box"><h2>ctf teams</h2><ul>{teams}</ul><p><a href="{SOCIALS[1][1]}">my CTFtime profile</a></p></section>
</div>
<div>
<section class="box"><h2>awards &amp; stuff</h2><ul>{awards}</ul></section>
<section class="box"><h2>skills</h2><ul>{sk}</ul></section>
</div>
<div>
<section class="box"><h2>site map</h2><ul>
<li><a href="{url('blog')}">blog</a> <span class="dim">writeups, rants, build logs</span></li>
<li><a href="{url('projects')}">projects</a> <span class="dim">things i made</span></li>
<li><a href="{url('uses')}">uses</a> <span class="dim">tools, languages, infra</span></li>
<li><a href="{url('dots')}">dots</a> <span class="dim">hyprland rice + one-line installer</span></li>
{paste_link}
<li><a href="{url('guestbook')}">guestbook</a> <span class="dim">say hi!</span></li></ul></section>
<section class="box"><h2>terminal version</h2><p>read the site in your terminal:</p>
<pre class="wrap"><code>curl -fsSL {terminal} | bash</code></pre>
<p class="dim">or with wget:</p>
<pre class="wrap"><code>wget -O riverxia.sh {terminal} &amp;&amp; bash riverxia.sh</code></pre>
<p>and my dotfiles, one line:</p>
<pre class="wrap"><code>curl -fsSL {installer} | bash</code></pre>
<p><a href="{url('www', 'riverxia.sh')}">read the script</a> or see <a href="{url('blog', 'curl-riverxia-sh-bash.html')}">how it works</a>.</p></section>
</div>
</div>
</div>"""
    (DIST / "www" / "index.html").write_text(page("www", "riverxia", body, "river's corner of the internet"))
    gb = f"""<h1>~*~ guestbook ~*~</h1><p class="tagline">sign it! no account, no approval. entries show up right away (rate limited, so be nice).</p>
<section class="box" id="guestbook"><noscript>the guestbook form needs javascript. from a terminal: <code>curl -d name=you -d message=hi guestbook.{DOMAIN}</code></noscript></section>
<p class="dim">terminal: <code>curl guestbook.{DOMAIN}</code> to read it, <code>curl -d name=you -d message='hi!' guestbook.{DOMAIN}</code> to sign it.</p>"""
    guestbook_client = "guestbook-client.js"
    if PAGES:
        gb = ('<h1>~*~ guestbook ~*~</h1><p class="tagline">say hi! no account needed.</p>'
              '<section class="box" id="guestbook"><noscript>the guestbook needs javascript.</noscript></section>')
        guestbook_client = "guestbook-firebase.js"
    (DIST / "guestbook" / "index.html").write_text(page("guestbook", "guestbook - riverxia", gb, "sign river's guestbook", extra='<script type="module" src="guestbook.js"></script>'))
    shutil.copy(ROOT / guestbook_client, DIST / "guestbook" / "guestbook.js")
    (DIST / "www" / "_redirects").write_text(f"/guestbook https://guestbook.{DOMAIN}/ 301\n/guestbook.html https://guestbook.{DOMAIN}/ 301\n")

    items = ""
    for t, y, d, s, post in PROJECTS:
        if t in SELECTED_PROJECTS or (PAGES and t == f"paste.{DOMAIN}"):
            continue
        ls = project_links(t, post)
        l = "<p>" + " ".join(f'<a href="{e(u)}">[{e(n)}]</a>' for n, u in ls) + "</p>" if ls else ""
        items += f"<section class='box'><h2>{e(t)}</h2><p class='dim'>{e(y)}</p><p>{e(d)}</p><p class='dim'>stack: {e(s)}</p>{l}</section>"
    (DIST / "projects" / "index.html").write_text(page("projects", "projects - riverxia", f"<h1>projects</h1>{selected_projects()}<h2>other projects</h2><div class='cols'>{items}</div>"))

    shots = "".join(f"<figure class='shot'><a href='shots/{f}.webp'><img src='shots/{f}.webp' alt='{e(c)}' loading='lazy'></a><figcaption class='dim'>{e(c)}</figcaption></figure>" for f, c in DOT_SHOTS)
    comps = "".join(f"<li><b><a href='https://github.com/{r}'>{e(n)}</a></b> <span class='dim'>&mdash; {e(d)}</span>" + (f"<br><span class='dim'>note: {e(note)}</span>" if note else "") + "</li>" for n, r, d, note in DOTS)
    dots_body = f"""<h1>dotfiles</h1><p class="tagline">hyprland on apple silicon, built from scratch. nothing copied from anyone else.</p>
<section class="box"><h2>install</h2><p>pick what you want, it asks first:</p><pre class="wrap"><code>curl -fsSL {installer} | bash</code></pre>
<p class="dim">or just some of it (no questions beyond the confirm):</p><pre class="wrap"><code>curl -fsSL {installer} | bash -s -- --only nvim,ghostty,fish</code></pre>
<p class="dim">wget: <code>wget -O dots.sh {installer} &amp;&amp; bash dots.sh</code>. flags: <code>--list</code> <code>--dry-run</code> <code>--all</code> <code>--yes</code>.
it shallow-clones each repo into <code>~/.local/share/riverxia-dots</code> and symlinks it into <code>~/.config</code>. anything already there is <b>moved</b> to a timestamped backup, never deleted. no sudo, no package installs.
<a href="{url('dots', 'dots.sh')}">read the script first</a>, please.</p>
<p class="dim">heads up: these were written for one machine (an M-series macbook running asahi). expect to adjust monitors, paths and packages.</p></section>
<section class="box"><h2>components</h2><ul>{comps}</ul>
<p class="dim">sddm (NERV theme) needs root so the installer skips it: <a href="https://github.com/Riverxia/nerv-sddm">nerv-sddm</a>. everything also lives together in <a href="https://github.com/Riverxia/dotfiles">dotfiles</a>.</p></section>
<h2>screenshots</h2><div class="shots">{shots}</div>"""
    (DIST / "dots" / "index.html").write_text(page("dots", "dots - riverxia", dots_body, "river's hyprland dotfiles and a one-line installer"))
    inst = (ROOT / "dots" / "install.sh").read_text()
    data = ["C_NAME=(" + " ".join(shlex.quote(n) for n, *_ in DOTS) + ")", "C_REPO=(" + " ".join(shlex.quote(r) for _, r, *_ in DOTS) + ")",
            "C_DESC=(" + " ".join(shlex.quote(d) for _, _, d, _ in DOTS) + ")", "C_NOTE=(" + " ".join(shlex.quote(n) for *_, n in DOTS) + ")"]
    (DIST / "dots" / "dots.sh").write_text(inst.replace("#@DATA@", "\n".join(data)))
    shutil.copytree(ROOT / "dots" / "shots", DIST / "dots" / "shots")

    paste_body = f"""<h1>paste.{DOMAIN}</h1><p class="tagline">a tiny text pastebin. pastes expire; nothing lives forever.</p>
<section class="box"><h2>new paste</h2><form method="post" action="/" class="cform"><textarea name="c" rows="14" required placeholder="paste text here" maxlength="262144"></textarea>
<label>expires in <select name="ttl"><option value="1h">1 hour</option><option value="1d">1 day</option><option value="7d" selected>7 days</option><option value="30d">30 days</option></select></label>
<button type="submit">paste it</button></form></section>
<section class="box"><h2>from a terminal</h2><pre class="wrap"><code>echo hello | curl --data-binary @- paste.{DOMAIN}
curl -T notes.txt "paste.{DOMAIN}?ttl=1d"
some-command 2>&1 | curl --data-binary @- paste.{DOMAIN}</code></pre>
<p class="dim">you get the url back. the delete token comes back in the <code>x-delete-token</code> header (<code>curl -i</code> to see it): <code>curl -X DELETE -H 'x-delete-token: ...' url</code>.
text only, 256 KiB max, 30 pastes per hour per ip, ttl one of 1h 1d 7d 30d. raw: <code>/raw/&lt;id&gt;</code>. don't paste secrets, i can read the database.</p></section>"""
    (DIST / "paste" / "index.html").write_text(page("paste", "paste - riverxia", paste_body, "text pastebin on cloudflare durable objects"))

    ub = "".join(f"<section class='box'><h2>{e(k)}</h2><ul>" + "".join(f"<li><b>{e(n)}</b> <span class='dim'>&mdash; {e(d)}</span></li>" for n, d in v) + "</ul></section>" for k, v in USES.items())
    (DIST / "uses" / "index.html").write_text(page("uses", "uses - riverxia", f"<h1>uses</h1><p class='tagline'>the tools, languages and infra i actually use</p><div class='cols'>{ub}</div>"))

    md = markdown.Markdown(extensions=["fenced_code", "tables", "codehilite"],
                           extension_configs={"codehilite": {"noclasses": True, "pygments_style": "native"}})
    series_index, series_navigation = build_series(posts)
    rows = ""
    for p in posts:
        md.reset()
        tags = " ".join(f"<a class='tag' href='{url('blog')}?tag={e(t)}'>{e(t)}</a>" for t in p["tags"])
        text, exprs = extract_math(p["body"].replace("/blog/assets/", "assets/"))
        content = render_math(md.convert(text), exprs)
        has_math = bool(exprs)
        series_nav = series_navigation.get(p["slug"], "")
        (DIST / "blog" / f"{p['slug']}.html").write_text(page("blog", p["title"] + " - riverxia",
            f"<p><a href='{url('blog')}'>&lt;&lt; back to blog</a></p><h1>{e(p['title'])}</h1><p class='dim'>{post_meta(p)} {tags}</p>{series_nav}<article class='box'>{content}</article><section class='box' id='comments' data-post='{e(p['comment_key'])}'><noscript>comments need javascript.</noscript></section>", desc=p["desc"], extra='<script type="module" src="comments.js"></script>',
            head_extra='<link rel="stylesheet" href="katex/katex.min.css">\n' if has_math else ""))
        chips = " ".join(f"<a class='tag' href='?tag={e(t)}' data-tag='{e(t)}'>{e(t)}</a>" for t in p["tags"])
        rows += f"<li data-tags='{e(','.join(p['tags']))}'><span class='dim'>{post_meta(p)}</span> <a href='{p['slug']}.html'>{e(p['title'])}</a> {chips}<br><span class='dim'>{e(p['desc'])}</span></li>"
        post_text = f"# {p['title']}\n{p['date']}  [{', '.join(p['tags'])}]\n\n{p['body'].strip()}\n"
        (DIST / "blog" / f"{p['slug']}.md").write_text(post_text)
        with (DIST / "blog" / f"{p['slug']}.txt").open("wb") as terminal_post:
            subprocess.run(
                ["awk", "-v", "width=76", "-f", str(ROOT / "tui" / "format-post.awk")],
                input=re.sub(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]", "", post_text),
                encoding="utf-8", stdout=terminal_post, check=True,
            )
    counts = Counter(t for p in posts for t in p["tags"])
    tagbar = ("<div class='box' id='tagbar'><b>filter by tag:</b> <a class='tag on' href='.' data-tag=''>all</a> "
              + " ".join(f"<a class='tag' href='?tag={e(t)}' data-tag='{e(t)}'>{e(t)} ({n})</a>" for t, n in sorted(counts.items(), key=lambda x: (-x[1], x[0])))
              + "</div>")
    (DIST / "blog" / "index.html").write_text(page("blog", "blog - riverxia", f"<h1>~*~ blog ~*~</h1><p><a href='rss.xml'>[rss]</a></p>{series_index}{tagbar}<section class='box'><ul class='loose' id='posts'>{rows}</ul><p id='none' class='dim' hidden>no posts with that tag.</p></section>", extra=TAG_JS))
    feed_origin = PAGES_ORIGIN if PAGES else ""
    feed = "".join(f"<item><title>{e(p['title'])}</title><link>{feed_origin}{url('blog', p['slug'] + '.html')}</link><description>{e(p['desc'])}</description></item>" for p in posts)
    (DIST / "blog" / "rss.xml").write_text(f'<?xml version="1.0"?><rss version="2.0"><channel><title>riverxia</title><link>{feed_origin}{url("blog")}</link><description>blog</description>{feed}</channel></rss>')
    redirects = []  # old /postN urls -> new slugs (cloudflare workers static assets honours _redirects)
    for p in posts:
        if p["legacy_id"] is not None:
            redirects += [f"/post{p['legacy_id']} /{p['slug']} 301", f"/post{p['legacy_id']}.html /{p['slug']} 301"]
    (DIST / "blog" / "_redirects").write_text("\n".join(redirects) + "\n")
    shutil.copy(ROOT / "comments.js", DIST / "blog" / "comments.js")
    kdist = ROOT / "node_modules" / "katex" / "dist"
    if kdist.exists():
        (DIST / "blog" / "katex" / "fonts").mkdir(parents=True)
        shutil.copy(kdist / "katex.min.css", DIST / "blog" / "katex" / "katex.min.css")
        for f in (kdist / "fonts").glob("*.woff2"):
            shutil.copy(f, DIST / "blog" / "katex" / "fonts" / f.name)
    shutil.copytree(ROOT / "assets", DIST / "blog" / "assets")
    shutil.copy(ROOT / "bimi.svg", DIST / "www" / "bimi.svg")  # BIMI logo (SVG Tiny PS)
    recent = "".join(f'<li><a href="{url("blog", p["slug"] + ".html")}">{e(p["title"])}</a></li>' for p in posts[:5])
    nf = f"""<h1>404</h1>
<pre class="wrap" aria-hidden="true">  ,_,     ~ page not found ~
 (o,o)    this url went off to play osu!
 {{`"'}}    and never came back.
 -"-"-</pre>
<p>whatever you were looking for isn't here (or moved). try one of these:</p>
<ul><li><a href="{url('www')}">home</a></li><li><a href="{url('blog')}">blog</a> <span class="dim">(filterable by tag)</span></li>
<li><a href="{url('projects')}">projects</a></li><li><a href="{url('uses')}">uses</a></li></ul>
<h2>latest posts</h2><ul>{recent}</ul>"""
    for _, sub in SUBS:
        (DIST / sub / "404.html").write_text(page(sub, "404 - riverxia", nf))
    build_tui(posts)


if __name__ == "__main__":
    import fcntl  # one build at a time: two builds racing in dist/ crash each other (a second one waits here)
    _lock = open(ROOT / ".build.lock", "w")
    fcntl.flock(_lock, fcntl.LOCK_EX)
    posts = load_posts()
    if PAGES:
        DIST = ROOT / "dist" / "pages-build"
    build(posts)
    if PAGES:
        for sub in ("blog", "projects", "uses", "dots", "guestbook"):
            (DIST / sub / "404.html").unlink()
            (DIST / sub / "_redirects").unlink(missing_ok=True)
            (DIST / sub).rename(DIST / "www" / sub)
        (DIST / "www" / "_redirects").unlink()
        (DIST / "www" / ".nojekyll").touch()
        validate_links({urlsplit(PAGES_ORIGIN).hostname: (DIST / "www").resolve()},
                       retired_hosts=(DOMAIN, "riverxia.vercel.app", "togiferretferret.github.io"))
    elif PROD:
        validate_links({urlsplit(url(sub)).hostname: (DIST / sub).resolve() for _, sub in SUBS},
                       clean_urls=True)
    else:
        validate_links({"preview.invalid": DIST.resolve()})
    print("built", len(posts), "posts" + (f" ({len(HIDDEN)} scheduled, hidden until their date: {', '.join(HIDDEN)})" if HIDDEN else ""))
