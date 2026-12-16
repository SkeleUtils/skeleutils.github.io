# Loaded by generate.py after all pages are written.
# Applies: new header/nav/search, footer, explore + share blocks, CTR-oriented titles/descriptions, OG/Twitter tags,
# WebApplication / WebSite schema, shared cached assets, client-side search index, homepage, /search/.
import re as _r, glob as _glob, hashlib as _hl
SITE = cfg["site_name"]
def _loadj(n):
    try: txt = open(os.path.join(ROOT, n), encoding="utf-8").read()
    except Exception as e: print("WARN could not read", n, e); return {}
    try: return json.loads(txt)
    except Exception as e:
        try:
            d = json.loads(_r.sub(r",(\s*[\]}])", r"\1", txt)); print("WARN", n, "has a JSON syntax problem (", e, ") - trailing commas were ignored. Please fix the file."); return d
        except Exception as e2: raise SystemExit("ERROR: %s is not valid JSON: %s" % (n, e2))
SC = _loadj("site_content.json"); TD = {k: v for k, v in _loadj("tool_descriptions.json").items() if not k.startswith("_")}
SEO = SC.get("seo", {})
TAGLINE = SC.get("tagline", "Skele-Tools, No login, No Paywall.")
_TD_EXPORT = {}
def _pick(lst, path, salt=""):
    return lst[int(_hl.md5((path + salt).encode()).hexdigest(), 16) % len(lst)] if lst else ""
def _jl(x): return [j for j in (x or []) if isinstance(j, str) and j.strip()]
def jokes_for(path, kind="tool"):
    if not SC.get("jokes_enabled", True): return []
    if kind == "home": return _jl(SC.get("home_jokes"))
    if kind == "404": return _jl(SC.get("not_found_jokes"))
    if _jl(SC.get("by_path", {}).get(path)): return _jl(SC["by_path"][path])
    for k, lst in SC.get("by_path_contains", {}).items():
        if k in path and _jl(lst): return _jl(lst)
    if int(_hl.md5((path + "cov").encode()).hexdigest(), 16) % 1000 < SC.get("default_coverage", 0.4) * 1000: return _jl(SC.get("default"))
    return []
def joke_for(path, kind="tool"):
    l = jokes_for(path, kind); return _pick(l, path) if l else ""
def _jattr(path, kind):
    l = jokes_for(path, kind)
    return (' data-j="%s"' % esc(json.dumps(l, ensure_ascii=False))) if len(l) > 1 else ""
def skelby_box(text, attr=""):
    if not text: return ""
    return '<aside class="skelby" aria-label="%s"><div class="skt">%s</div><div class="skb">%s<p class="bub"%s>%s</p></div></aside>' % (esc(SC.get("mascot_name", "Skelby")), esc(SC.get("bubble_title", "Skelby says")), MASCOT, attr, esc(text))
_TABS = [("Converters", "/converters/", ("/converters/", "/cooking/", "/currency-converter/", "/calculators/", "/niche-tools/")), ("Images & video", "/image-tools/", ("/image-tools/", "/editors/", "/art-tools/")), ("PDF", "/pdf-tools/", ("/pdf-tools/",)),
         ("How-to guides", "/guides/", ("/guides/",)), ("Game dev", "/game-tutorials/", ("/game-tutorials/", "/godot-tutorials/", "/unity-tutorials/", "/unity-vs-godot/", "/game-mechanics/", "/renpy-tutorials/", "/fnf-modding/", "/codename-engine/", "/hollow-knight-modding/", "/silksong-modding/", "/minecraft-modding/", "/visual-novel", "/game-dev-tools/", "/level-editor/", "/godot-unity-", "/unity-to-godot")), ("Text & dev", "/text-tools/", ("/text-tools/", "/unicode/")), ("Games", "/gaming-tools/", ("/gaming-tools/", "/game-tests/", "/gta-6-tools/")), ("Study", "/study/", ("/study/",)), ("All tools", "/all-tools/", ("/all-tools/",))]
def tabs_html(path):
    hub = HUB_OF.get(path, path)
    return '<nav class="tabs" aria-label="Main sections">%s</nav>' % "".join('<a href="%s%s"%s>%s</a>' % (PREFIX, u, ' class="on" aria-current="page"' if (hub in g or any(path.startswith(x) for x in g if x != "/converters/")) else "", esc(n)) for n, u, g in _TABS)
def _has(p): return os.path.exists(os.path.join(OUT, p.strip("/"), "index.html"))
CARDS = [("🎓", "Game dev tutorials", "/game-tutorials/", "Free step-by-step Godot and Unity courses with code"), ("📖", "How-to guides", "/guides/", "Merge PDFs, compress images, trim video, make QR codes and more"), ("🧰", "Niche tools", "/niche-tools/", "Sourdough, pace, Ohm's law, paint, capo and 30 more calculators"), ("📚", "Study guides", "/study/", "School systems and curricula by country, in many languages"), ("✂️", "Editors & recorders", "/editors/", "Photo & video editor, screen recorder, no watermark"), ("🧪", "Game & hardware tests", "/game-tests/", "Click speed, reaction, typing, dead pixel, keyboard tests"), ("🔣", "Unicode symbols", "/unicode/", "Copy any symbol with HTML, CSS and code values"), ("🎮", "GTA 6 tools", "/gta-6-tools/", "Download time, price in your currency, cost per hour"), ("🔁", "Unit converters", "/converters/", "Length, weight, temperature, volume and 12 more"), ("🍳", "Cooking conversions", "/cooking/", "Cups, tablespoons and grams for 30 ingredients"),
         ("💱", "Currency converter", "/currency-converter/", "Live rates for 20 major currencies"), ("🖼️", "Image tools", "/image-tools/", "Convert, compress, resize and crop images privately"),
         ("📄", "PDF tools", "/pdf-tools/", "Merge, split, compress and sign PDFs in your browser"), ("▦", "QR code tools", "/qr-tools/", "QR codes for links, Wi-Fi, contacts and more"),
         ("🎮", "Gaming tools", "/gaming-tools/", "Sensitivity converters, FPS and eDPI calculators"), ("🛠️", "Game dev", "/game-dev-tools/", "Godot & Unity guides, DPS, XP and drop-rate calculators"),
         ("🎵", "Music tools", "/music-tools/", "Metronome, scales, chords, piano and BPM tools"), ("🎨", "Art & design", "/art-tools/", "Palettes, contrast checker, pixel art, print sizes"),
         ("⌨️", "Text & dev tools", "/text-tools/", "JSON, Base64, hashes, regex and text utilities"), ("🧮", "Calculators", "/calculators/", "Loans, percentages, BMI, timers and more"),
         ("🌍", "Time zones", "/time-difference/", "Time differences between cities and meeting hours"), ("🕑", "Time zone abbreviations", "/timezone-converters/", "EST to PST, UTC to IST and more"),
         ("🖥️", "Screen sizes & specs", "/monitor-sizes/", "PPI and dimensions for monitors, laptops and TVs"), ("🧾", "US tax 2026", "/us-tax-reference/", "Sourced 2026 IRS brackets and deductions"),
         ("✈️", "City distances", "/distance-between-cities/", "Distances and flight times between major cities"), ("📚", "Reference", "/reference/", "Glossary, HTTP codes, comparisons, cheat sheets")]
CARDS = [c for c in CARDS if _has(c[2])]
HUB_OF = {}  # path -> hub path for "explore more" exclusion (from breadcrumb registry)
for _p, _tr in CR.items(): HUB_OF[_p] = _tr[-1][1]
def _card(c): return '<a class="card" href="%s%s">%s<span><b>%s</b><small>%s</small></span></a>' % (PREFIX, c[2], _bdg(c), esc(c[1]), esc(c[3]))
LOGO = '<defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a627c"/><stop offset="1" stop-color="#2a3b4d"/></linearGradient></defs><rect width="64" height="64" rx="14" fill="url(#lg)"/><g transform="translate(6.4 12) scale(.8)"><path d="M32 4C18 4 9 14 9 27c0 8 4 13 9 16v7c0 2 1 4 3 4h22c2 0 3-2 3-4v-7c5-3 9-8 9-16C55 14 46 4 32 4z" fill="#f3efe4" stroke="#1f2430" stroke-width="3" stroke-linejoin="round"/><ellipse cx="22" cy="27" rx="7" ry="8" fill="#1f2430"/><ellipse cx="42" cy="27" rx="7" ry="8" fill="#1f2430"/><circle cx="24" cy="25" r="2" fill="#f3efe4"/><circle cx="44" cy="25" r="2" fill="#f3efe4"/><path d="M32 33l-3.5 7h7z" fill="#1f2430"/><path d="M22 50v-6M28 50v-6M34 50v-6M40 50v-6" stroke="#1f2430" stroke-width="2.5" fill="none" stroke-linecap="round"/></g><path d="M15 24C15 12 24 6 32 6s17 6 17 18z" fill="#e8741a" stroke="#8a3a02" stroke-width="2" stroke-linejoin="round"/><rect x="10" y="22" width="44" height="5" rx="2.5" fill="#cc6410" stroke="#8a3a02" stroke-width="2"/><rect x="29" y="6" width="6" height="10" rx="1.5" fill="#f5a35a"/>'
LOGO = '<svg viewBox="0 0 64 64" aria-hidden="true">' + LOGO + '</svg>'
MASCOT = '<svg viewBox="0 0 64 64" width="58" height="58" role="img" aria-label="Skelby the skeleton mascot" style="flex:none"><g transform="translate(0 4) scale(1)"><g transform="translate(0 6)"><path d="M32 4C18 4 9 14 9 27c0 8 4 13 9 16v7c0 2 1 4 3 4h22c2 0 3-2 3-4v-7c5-3 9-8 9-16C55 14 46 4 32 4z" fill="#f3efe4" stroke="#1f2430" stroke-width="3" stroke-linejoin="round"/><ellipse cx="22" cy="27" rx="7" ry="8" fill="#1f2430"/><ellipse cx="42" cy="27" rx="7" ry="8" fill="#1f2430"/><circle cx="24" cy="25" r="2" fill="#f3efe4"/><circle cx="44" cy="25" r="2" fill="#f3efe4"/><path d="M32 33l-3.5 7h7z" fill="#1f2430"/><path d="M22 50v-6M28 50v-6M34 50v-6M40 50v-6" stroke="#1f2430" stroke-width="2.5" fill="none" stroke-linecap="round"/></g><path d="M13 22C13 10 23 4 32 4s19 6 19 18z" fill="#e8741a" stroke="#8a3a02" stroke-width="2" stroke-linejoin="round"/><rect x="10" y="22" width="44" height="5" rx="2.5" fill="#cc6410" stroke="#8a3a02" stroke-width="2"/><rect x="29" y="6" width="6" height="10" rx="1.5" fill="#f5a35a"/></g></svg>'
FAV = 'data:image/svg+xml,' + '%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 64 64%22%3E%3Cdefs%3E%3ClinearGradient id=%22fv%22 x1=%220%22 y1=%220%22 x2=%220%22 y2=%221%22%3E%3Cstop offset=%220%22 stop-color=%22%234a627c%22/%3E%3Cstop offset=%221%22 stop-color=%22%232a3b4d%22/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width=%2264%22 height=%2264%22 rx=%2214%22 fill=%22url%28%23fv%29%22/%3E%3Cg transform=%22translate%286.4 12%29 scale%28.8%29%22%3E%3Cpath d=%22M32 4C18 4 9 14 9 27c0 8 4 13 9 16v7c0 2 1 4 3 4h22c2 0 3-2 3-4v-7c5-3 9-8 9-16C55 14 46 4 32 4z%22 fill=%22%23f3efe4%22 stroke=%22%231f2430%22 stroke-width=%223%22 stroke-linejoin=%22round%22/%3E%3Cellipse cx=%2222%22 cy=%2227%22 rx=%227%22 ry=%228%22 fill=%22%231f2430%22/%3E%3Cellipse cx=%2242%22 cy=%2227%22 rx=%227%22 ry=%228%22 fill=%22%231f2430%22/%3E%3Ccircle cx=%2224%22 cy=%2225%22 r=%222%22 fill=%22%23f3efe4%22/%3E%3Ccircle cx=%2244%22 cy=%2225%22 r=%222%22 fill=%22%23f3efe4%22/%3E%3Cpath d=%22M32 33l-3.5 7h7z%22 fill=%22%231f2430%22/%3E%3Cpath d=%22M22 50v-6M28 50v-6M34 50v-6M40 50v-6%22 stroke=%22%231f2430%22 stroke-width=%222.5%22 fill=%22none%22 stroke-linecap=%22round%22/%3E%3C/g%3E%3Cpath d=%22M15 24C15 12 24 6 32 6s17 6 17 18z%22 fill=%22%23e8741a%22 stroke=%22%238a3a02%22 stroke-width=%222%22 stroke-linejoin=%22round%22/%3E%3Crect x=%2210%22 y=%2222%22 width=%2244%22 height=%225%22 rx=%222.5%22 fill=%22%23cc6410%22 stroke=%22%238a3a02%22 stroke-width=%222%22/%3E%3Crect x=%2229%22 y=%226%22 width=%226%22 height=%2210%22 rx=%221.5%22 fill=%22%23f5a35a%22/%3E%3C/svg%3E'
def _skel_inner(hat=True, tilt=-4):
    o = "#1f2430"
    g = ('<g stroke-linejoin="round" stroke-linecap="round"><path d="M50 14C29 14 15 29 15 47c0 11 5 19 13 24v9c0 6 5 9 10 9h24c5 0 10-3 10-9v-9c8-5 13-13 13-24C85 29 71 14 50 14z" fill="#f3efe4"/>'
         '<path d="M72 71c8-5 13-13 13-24 0-12-6-22-15-28 5 7 8 15 7 24-1 12-6 21-14 26v7h9z" fill="#ddd5bf"/>'
         '<path d="M50 14C29 14 15 29 15 47c0 11 5 19 13 24v9c0 6 5 9 10 9h24c5 0 10-3 10-9v-9c8-5 13-13 13-24C85 29 71 14 50 14z" fill="none" stroke="%s" stroke-width="4"/>'
         '<path d="M18 38c14 8 50 8 64 0v6c-14 8-50 8-64 0z" fill="#cfc6ad"/><ellipse cx="35" cy="53" rx="10.5" ry="11.5" fill="%s"/><ellipse cx="65" cy="53" rx="10.5" ry="11.5" fill="%s"/><circle cx="38" cy="50" r="3.6" fill="#f3efe4"/><circle cx="68" cy="50" r="3.6" fill="#f3efe4"/>'
         '<path d="M50 64c-3 0-5 3-4 6 1 1 3 1 4-1 1 2 3 2 4 1 1-3-1-6-4-6z" fill="%s"/>'
         '<path d="M33 76h34v7c0 3-2 5-5 5H38c-3 0-5-2-5-5z" fill="#fffdf5" stroke="%s" stroke-width="3.2"/><path d="M41.5 76v12M50 76v12M58.5 76v12" stroke="%s" stroke-width="2.6" fill="none"/>') % ((o,) * 6)
    if not hat: g += '<path d="M63 16l-4 9 6 5-4 8" fill="none" stroke="%s" stroke-width="2.6"/>' % o
    g += '</g>'
    if hat:
        g += ('<g transform="rotate(%s 50 34)" stroke-linejoin="round" stroke-linecap="round"><path d="M19 33C19 12 33 3 50 3s31 9 31 30z" fill="#f28a1d" stroke="#6b2d00" stroke-width="4"/>'
              '<path d="M26 29C26 17 35 10 46 8" fill="none" stroke="#ffc27a" stroke-width="4"/><rect x="44" y="1" width="12" height="25" rx="3" fill="#d9700f" stroke="#6b2d00" stroke-width="3"/>'
              '<rect x="13" y="31" width="74" height="8" rx="4" fill="#d9700f" stroke="#6b2d00" stroke-width="4"/></g>') % tilt
    return g
def _skel_svg(cls="", bg=False, label=""):
    b = ('<defs><linearGradient id="skbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a627c"/><stop offset="1" stop-color="#2a3b4d"/></linearGradient></defs><rect width="100" height="100" rx="18" fill="url(#skbg)"/><g transform="translate(9 11) scale(.82)">') if bg else "<g>"
    a = ('role="img" aria-label="%s"' % label) if label else 'aria-hidden="true"'
    return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" class="%s" %s>%s%s</g></svg>' % (cls, a, b, _skel_inner())
LOGO = _skel_svg("lgo").replace(' xmlns="http://www.w3.org/2000/svg"', "")
MASCOT = _skel_svg("skm", label="Skelby the skeleton mascot").replace(' xmlns="http://www.w3.org/2000/svg"', "")
BIGMASCOT = _skel_svg("skbig", label="Skelby the skeleton mascot").replace(' xmlns="http://www.w3.org/2000/svg"', "")
FAV = "data:image/svg+xml," + __import__("urllib.parse").parse.quote(_skel_svg(bg=True), safe="/:=' ")
open(os.path.join(ROOT, "static", "logo.svg"), "w").write(_skel_svg(bg=True))
_BADGE = {"/game-tutorials/": "GD", "/guides/": "HG", "/niche-tools/": "Σ", "/study/": "ABC", "/editors/": "Ed", "/game-tests/": "ms", "/unicode/": "U+", "/gta-6-tools/": "VI", "/converters/": "⇄", "/cooking/": "tsp", "/currency-converter/": "$€", "/image-tools/": "PNG", "/pdf-tools/": "PDF",
          "/qr-tools/": "QR", "/gaming-tools/": "GG", "/game-dev-tools/": "{}", "/music-tools/": "♪", "/art-tools/": "Ar", "/text-tools/": "</>", "/calculators/": "123", "/time-difference/": "UTC", "/timezone-converters/": "EST", "/monitor-sizes/": "px",
          "/us-tax-reference/": "Tax", "/distance-between-cities/": "km", "/reference/": "Ref"}
def _bdg(c):
    k = list(_BADGE).index(c[2]) % 5 if c[2] in _BADGE else 0; t = _BADGE.get(c[2], c[1][:2])
    return '<span class="bdg b%d%s" aria-hidden="true">%s</span>' % (k, " s" if len(t) > 2 else "", esc(t))
HEADER = ('<a class="skip" href="#main">Skip to content</a><header class="hd"><div class="hdw"><a class="logo" href="%(p)s/">%(logo)s<span class="nm">%(site)s</span><span class="tg">%(tag)s</span></a>'
          '<details class="menu"><summary>☰ Browse tools</summary><nav class="mega" aria-label="Tool categories">%(mega)s</nav></details>'
          '<form class="sf" role="search" action="%(p)s/search/" method="get"><input type="search" name="q" placeholder="Search tools… (press / )" aria-label="Search all tools" autocomplete="off"><button type="submit">Search</button></form>'
          '<button class="shbtn" type="button" aria-label="Share this site">⤴ <span>Share</span></button></div></header>') % dict(
    p=PREFIX, logo=LOGO, site=esc(SITE), tag=esc(TAGLINE), mega="".join('<a href="%s%s">%s<span><b>%s</b><small>%s</small></span></a>' % (PREFIX, c[2], _bdg(c), esc(c[1]), esc(c[3])) for c in CARDS))
def _footer():
    cols = [("Make & convert", ["/converters/", "/cooking/", "/currency-converter/", "/image-tools/", "/pdf-tools/", "/qr-tools/"]),
            ("Create & play", ["/game-tutorials/", "/music-tools/", "/art-tools/", "/gaming-tools/", "/game-dev-tools/", "/text-tools/", "/calculators/"]),
            ("Look up", ["/time-difference/", "/timezone-converters/", "/monitor-sizes/", "/us-tax-reference/", "/distance-between-cities/", "/reference/"])]
    nm = {c[2]: (c[0], c[1]) for c in CARDS}
    g = "".join("<div><h3>%s</h3>%s</div>" % (t, "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(nm[p][1])) for p in ps if p in nm)) for t, ps in cols)
    g += '<div><h3>%s</h3><a href="%s/all-tools/">All tools</a><a href="%s/methodology/">Methodology</a><a href="%s/about/">About</a><a href="%s/privacy/">Privacy</a><a href="%s/sitemap.xml">Sitemap</a></div>' % (esc(SITE), PREFIX, PREFIX, PREFIX, PREFIX, PREFIX)
    return '<footer class="ft"><div class="ftw"><div class="ftg">%s</div><div class="ftb">© %s %s · Free tools that run in your browser. Results are for general information; verify anything critical.<br>Works offline once you have opened a tool · On iPhone: Share → Add to Home Screen · <button id="installbtn" type="button" hidden>📲 Install app</button></div></div></footer>' % (g, datetime.date.today().year, esc(SITE))
FOOTER = _footer()
OGIMG = BASE + "/assets/og.png"
FAMILY_SUFFIX = {}
def _num(m):
    v = float(m.group(0))
    if 1e-9 <= abs(v) < 1e-5: return ("%.10f" % v).rstrip("0")
    mant, exp = ("%.4e" % v).split("e"); sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return "%s×10%s" % (mant.rstrip("0").rstrip("."), str(int(exp)).translate(sup))
_SMALL = {"to", "per", "of", "and", "in"}
def _tc(s): return " ".join(w if w in _SMALL or w[:1].isupper() else w[:1].upper() + w[1:] for w in s.split(" "))
def _is_tool(h): return bool(_r.search(r'data-f|id=.(?:ied|ved|rec|iu|lvl)\W|id="sw"|type="file"|<canvas|<textarea|id="go"|id="tp"|id="kb"|id="bt"', h))
def _trim(s, n):
    if len(s) <= n: return s
    s = s[:n - 1]; return s[:s.rfind(" ")].rstrip(" ,;:–-") + "…"
def new_title(t, d, tool):
    m = _r.match(r"^(.*?) (?:\((.*?)\) )?Converter & Chart$", t)
    if m and d.startswith("Convert "):
        ab, sym = _tc(m.group(1)), m.group(2)
        for c in ((("%s (%s) Converter – Free & Instant" % (ab, sym)) if sym else None), "%s Converter – Free & Instant" % ab, "%s Converter – Free" % ab):
            if c and len(c) <= 60: return c
        return "%s Converter – Free" % ab
    m = _r.match(r"^Distance from (.*?) to (.*?) – km, Miles & Flight Time$", t)
    if m:
        a, b = m.group(1), m.group(2)
        for c in (t, "Distance from %s to %s (km & Miles)" % (a, b), "%s to %s Distance – km & Miles" % (a, b)):
            if len(c) <= 60: return c
        return "%s to %s Distance" % (a, b)
    m = _r.match(r"^(.*?) to (.*?) Time Difference – Current Time & Best Meeting Hours$", t)
    if m:
        a, b = m.group(1), m.group(2)
        for c in (t, "%s to %s Time Difference & Meeting Hours" % (a, b), "%s to %s Time Difference" % (a, b)):
            if len(c) <= 60: return c
    m = _r.match(r"^(\S+) Resolution \((.*?)\): Aspect Ratio, Megapixels & PPI$", t)
    if m:
        for c in (("%s Resolution (%s): Aspect Ratio & PPI" % (m.group(1), m.group(2))) if "(" not in m.group(2) else None, "%s Resolution – Aspect Ratio, Megapixels & PPI" % m.group(1), "%s Resolution: Aspect Ratio & PPI" % m.group(1)):
            if c and len(c) <= 60: return c
    if tool and "free" not in t.lower() and len(t) + 19 <= 60: return t + " (Free, No Sign-up)"
    return t
def new_desc(t, d, tool, conv):
    d = _r.sub(r"\d\.\d+e[+-]\d+|\b\d+e[+-]\d+", _num, d)
    if conv: d = d.replace("Free calculator, formula and conversion table.", "Free, no sign-up, works in your browser. Includes the formula and a conversion table.")
    elif len(d) < 110:
        d = d.rstrip(" ") + ("" if d.endswith((".", "!", "?")) else ".")
        d += " Free, no sign-up – runs in your browser and nothing is uploaded." if tool else " Free reference with clear tables and explanations on %s." % SITE
    return _trim(d, 155)
_SEEN_IDX = []
def polish_file(fp):
    h = open(fp, encoding="utf-8").read()
    if 'data-polished' in h: return
    path = "/" + os.path.relpath(os.path.dirname(fp), OUT).replace("\\", "/") + "/" if fp.endswith("index.html") else "/" + os.path.basename(fp)
    if path == "/./": path = "/"
    _lm = _r.match(r"^/(ar|de|fr|es|pt|ja|zh|hi|fi)/", path)
    tm = _r.search(r"<title>(.*?)</title>", h, _r.S); dm = _r.search(r'<meta name="description" content="(.*?)">', h, _r.S); h1m = _r.search(r"<h1>(.*?)</h1>", h, _r.S)
    if not tm or not dm: return
    t0, d0 = html.unescape(tm.group(1)), html.unescape(dm.group(1)); h1 = html.unescape(_r.sub("<.*?>", "", h1m.group(1))) if h1m else t0
    tool = _is_tool(h) and path != "/"; conv = d0.startswith("Convert ") and "Converter & Chart" in t0
    if path != "/" and not path.startswith("/search") and path != "/404.html" and not _lm:
        t1, d1 = new_title(t0, d0, tool), new_desc(t0, d0, tool, conv)
    else: t1, d1 = t0, d0
    _im = _r.search(r"</h1><p>(.*?)</p>", h, _r.S)
    if tool and _im and not _lm and not path.startswith("/unicode/"): _TD_EXPORT[path] = html.unescape(_r.sub("<.*?>", "", _im.group(1)))
    _ov = TD.get(path)
    if _ov:
        _ov = {"intro": _ov} if isinstance(_ov, str) else _ov
        if _ov.get("intro") and _im: h = h.replace(_im.group(0), "</h1><p>%s</p>" % esc(_ov["intro"]), 1)
        _mt = _ov.get("meta") or _ov.get("intro")
        if _mt: d1 = _trim(_mt, 155)
    h = h.replace(tm.group(0), "<title>%s</title>" % esc(t1), 1).replace(dm.group(0), '<meta name="description" content="%s">' % esc(d1), 1)
    h = h.replace('<meta property="og:title" content="%s">' % esc(t0), '<meta property="og:title" content="%s">' % esc(t1)).replace('<meta property="og:description" content="%s">' % esc(d0), '<meta property="og:description" content="%s">' % esc(d1))
    url = BASE + path
    ld = ""
    if tool and path not in ("/",):
        ld += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebApplication", "name": h1, "description": d1, "url": url, "applicationCategory": "UtilitiesApplication",
                                                                    "operatingSystem": "Any (web browser)", "browserRequirements": "Requires JavaScript", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}}, ensure_ascii=False) + "</script>"
    if path == "/":
        ld += '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "WebSite", "name": SITE, "alternateName": SEO.get("alternate_names") or sorted({x for x in (_r.sub(r"(?<=[a-z])(?=[A-Z])", " ", SITE), _r.sub(r"(?<=[a-z])(?=[A-Z])", "-", SITE)) if x != SITE}), "url": BASE + "/", "potentialAction": {"@type": "SearchAction", "target": {"@type": "EntryPoint", "urlTemplate": BASE + "/search/?q={search_term_string}"}, "query-input": "required name=search_term_string"}}) + "</script>" + '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": SITE, "url": BASE + "/", "logo": BASE + "/assets/icon-512.png"}) + "</script>"
    noidx = '<meta name="robots" content="noindex,follow">' if path.startswith("/search") or path == "/404.html" else '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">'
    head = ('<script>if(/[?&]embed=1/.test(location.search))document.documentElement.className+=" emb"</script><link rel="manifest" href="%s/manifest.webmanifest"><link rel="apple-touch-icon" href="%s/assets/icon-192.png"><link rel="icon" href="%s/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="192x192" href="%s/assets/icon-192.png"><link rel="icon" type="image/svg+xml" href="%s/assets/logo.svg"><meta name="application-name" content="%s"><link rel="stylesheet" href="%s/assets/ui.css"><script defer src="%s/assets/ui.js"></script><script defer src="%s/assets/features.js"></script><script defer src="%s/assets/shot.js"></script>%s'
            '<meta property="og:url" content="%s"><meta property="og:site_name" content="%s"><meta property="og:image" content="%s"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s">%s') % (
            PREFIX, PREFIX, PREFIX, PREFIX, PREFIX, esc(SITE), PREFIX, PREFIX, PREFIX, PREFIX, noidx, esc(url), esc(SITE), OGIMG, esc(t1), esc(d1), OGIMG, ld)
    _vf = "".join('<meta name="%s" content="%s">' % (n, esc(cfg[k])) for k, n in (("google_site_verification", "google-site-verification"), ("bing_site_verification", "msvalidate.01")) if cfg.get(k)) if path == "/" else ""
    if path == "/": _vf += '<meta name="keywords" content="%s">' % esc(", ".join(SEO.get("keywords") or ["free online tools", "unit converter", "currency converter", "calculator", "PDF tools", "merge PDF", "photo editor", "video editor", "QR code generator", "password generator", "time zone converter", "no login", "no paywall", "no watermark"]))
    h = h.replace("</head>", head + _vf + "</head>", 1)
    _lg = _lm.group(1) if _lm else "en"
    h = h.replace('<html lang="en">', '<html lang="%s"%s data-b="%s" data-s="%s">' % (_lg, ' dir="rtl"' if _lg == "ar" else "", PREFIX, esc(SITE)), 1)
    _al = globals().get("STUDY_ALTS", {}).get(path)
    if _al: h = h.replace("</head>", "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (a, BASE, b) for a, b in _al) + '<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, _al[0][1]) + "</head>", 1)
    h = _r.sub(r"<header>.*?</header>", lambda m: HEADER + tabs_html(path), h, count=1, flags=_r.S)
    h = _r.sub(r"<footer>.*?</footer>", lambda m: FOOTER, h, count=1, flags=_r.S)
    h = h.replace('<main class="w">', '<main class="w" id="main"%s>' % (" data-tool" if tool else ""), 1)
    if path not in ("/", "/404.html") and not path.startswith("/search"):
        own = HUB_OF.get(path, ""); pool = [c for c in CARDS if c[2] != own and c[2] != path]
        k = int(_hl.md5(path.encode()).hexdigest(), 16) % len(pool); pick = (pool[k:] + pool[:k])[:6]
        enc = lambda s: s.replace(":", "%3A").replace("/", "%2F").replace("?", "%3F").replace("&", "%26")
        import urllib.parse as _up
        u, tt = _up.quote(url, safe=""), _up.quote(h1 + " – " + SITE, safe="")
        share = ('<section class="share" id="share" aria-label="Share"><strong>Found this useful? Share it</strong><div class="row">'
                 '<button type="button" data-nativeshare hidden>Share…</button><button type="button" data-copylink>🔗 Copy link</button><button type="button" data-shotcopy>📸 Copy as image</button><button type="button" data-shotsave>⬇ Save as PNG</button>'
                 '<a href="https://wa.me/?text=%s%%20%s" target="_blank" rel="noopener">WhatsApp</a><a href="https://twitter.com/intent/tweet?text=%s&url=%s" target="_blank" rel="noopener">X</a>'
                 '<a href="https://www.facebook.com/sharer/sharer.php?u=%s" target="_blank" rel="noopener">Facebook</a><a href="https://www.reddit.com/submit?url=%s&title=%s" target="_blank" rel="noopener">Reddit</a>'
                 '<a href="https://t.me/share/url?url=%s&text=%s" target="_blank" rel="noopener">Telegram</a><a href="mailto:?subject=%s&body=%s">Email</a></div></section>') % (tt, u, tt, u, u, u, tt, u, tt, tt, u)
        if tool: share = share.replace("</div></section>", '<button type="button" data-embed>&lt;/&gt; Embed</button></div><div class="embedbox" hidden><p>Free to embed on your site or blog. The tool includes a small link back to %s.</p><textarea readonly rows="5" aria-label="Embed code"></textarea><button type="button" data-copyembed>Copy code</button></div></section>' % esc(SITE), 1)
        more = '<section class="more"><h2>Explore more free tools</h2><div class="cards">%s</div><p><a href="%s/all-tools/">Browse all tools →</a></p></section>' % ("".join(_card(c) for c in pick), PREFIX)
        h = h.replace("</main>", more + share + "</main>", 1)
    _jk = joke_for(path, "home" if path == "/" else "404" if path == "/404.html" else "tool") if (tool or path in ("/", "/404.html")) and not path.startswith("/search") and not _lm else ""
    if _jk:
        _bx = skelby_box(_jk, _jattr(path, "404" if path == "/404.html" else "tool"))
        if path == "/": pass
        elif path == "/404.html": h = h.replace("</h1>", "</h1>" + _bx, 1)
        else:
            _m2 = _r.search(r"</h1>(<p>.*?</p>)?", h, _r.S)
            if _m2: h = h.replace(_m2.group(0), _m2.group(0) + _bx, 1)
    h = h.replace("<body>", '<body data-polished>', 1)
    open(fp, "w", encoding="utf-8").write(h)
    if path not in ("/404.html",) and not path.startswith("/search"):
        _SEEN_IDX.append([h1, path])

# ---------------- assets
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
for _f in ("favicon-48.png", "ui.css", "ui.js", "features.js", "shot.js", "html-to-image.js", "LICENSE-html-to-image.txt", "image-editor.js", "video-editor.js", "recorder.js", "level-editor.js", "image-utils.js", "og.png", "logo.svg", "icon-192.png", "icon-512.png"):
    _src = os.path.join(ROOT, "static", _f)
    if os.path.exists(_src): shutil.copy(_src, os.path.join(OUT, "assets", _f))

if os.path.exists(os.path.join(ROOT, "static", "favicon.ico")): shutil.copy(os.path.join(ROOT, "static", "favicon.ico"), os.path.join(OUT, "favicon.ico"))
_PUB = os.path.join(ROOT, "public")
if os.path.isdir(_PUB):
    for _f in os.listdir(_PUB):
        if not _f.startswith((".", "_")) and os.path.isfile(os.path.join(_PUB, _f)): shutil.copy(os.path.join(_PUB, _f), os.path.join(OUT, _f))
_ALIAS = {"lbs": "pound", "lb": "pound", "ft": "foot", "feet": "foot", "'": "foot", "in": "inch", "inches": "inch", '"': "inch", "kph": "kilometer per hour", "kmh": "kilometer per hour", "kmph": "kilometer per hour",
          "c": "degree Celsius", "°c": "degree Celsius", "celsius": "degree Celsius", "centigrade": "degree Celsius", "f": "degree Fahrenheit", "°f": "degree Fahrenheit", "fahrenheit": "degree Fahrenheit", "k": "kelvin",
          "kilometre": "kilometer", "kilometres": "kilometer", "metre": "meter", "metres": "meter", "centimetre": "centimeter", "centimetres": "centimeter", "millimetre": "millimeter", "millimetres": "millimeter",
          "litre": "liter", "litres": "liter", "millilitre": "milliliter", "millilitres": "milliliter", "sq ft": "square foot", "sqft": "square foot", "sq m": "square meter", "sqm": "square meter", "sq km": "square kilometer",
          "sq mi": "square mile", "mins": "minute", "min": "minute", "hr": "hour", "hrs": "hour", "sec": "second", "secs": "second", "floz": "US fluid ounce", "fl oz": "US fluid ounce", "gal": "US gallon", "deg": "degree",
          "mpg": "mile per US gallon", "kmpl": "kilometer per liter", "cc": "milliliter", "tsp": "teaspoon", "tbsp": "tablespoon", "oz": "ounce", "kilo": "kilogram", "kilos": "kilogram", "pounds": "pound", "ounces": "ounce"}
_units = {"c": [v[0] for v in CATS.values()], "u": [], "al": _ALIAS, "x": [c for c, _, _ in _G.get("CUR", [])]}
for _ci, (_ck, (_cn, _us)) in enumerate(CATS.items()):
    for _u in _us: _units["u"].append([_ci, _u[0], _u[1], _u[2], _u[3], _u[4], sl(_u)])
open(os.path.join(OUT, "assets", "units.json"), "w", encoding="utf-8").write(json.dumps(_units, ensure_ascii=False, separators=(",", ":")))
_BUILD = datetime.datetime.now().strftime("%Y%m%d%H%M")
open(os.path.join(OUT, "sw.js"), "w", encoding="utf-8").write(open(os.path.join(ROOT, "static", "sw.js"), encoding="utf-8").read().replace("__BUILD__", _BUILD).replace("__PREFIX__", PREFIX))
open(os.path.join(OUT, "manifest.webmanifest"), "w", encoding="utf-8").write(json.dumps({"name": SITE + " – Free Online Tools", "short_name": SITE, "description": "Free converters, calculators and tools that run in your browser and work offline.",
    "start_url": PREFIX + "/", "scope": PREFIX + "/", "display": "standalone", "background_color": "#ffffff", "theme_color": "#2f4256",
    "icons": [{"src": PREFIX + "/assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any maskable"}, {"src": PREFIX + "/assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any maskable"}],
    "shortcuts": [{"name": "Search tools", "url": PREFIX + "/search/"}, {"name": "All tools", "url": PREFIX + "/all-tools/"}]}, ensure_ascii=False))
# ---------------- homepage
_pop_c = ["/miles-to-kilometers/", "/fahrenheit-to-celsius/", "/celsius-to-fahrenheit/", "/pounds-to-kilograms/", "/inches-to-centimeters/", "/merge-pdf/", "/compress-pdf/", "/qr-code-generator/", "/json-formatter/",
          "/password-generator/", "/word-counter/", "/mortgage-calculator/", "/age-calculator/", "/percentage-calculator/", "/time-zone-converter/", "/metronome/", "/color-palette-generator/", "/mouse-sensitivity-converter/",
          "/est-to-pst-converter/", "/png-to-jpg/", "/compress-image/", "/federal-income-tax-calculator-2026/", "/drop-rate-calculator/", "/virtual-piano/"]
_pop = []
for _p in _pop_c:
    if _has(_p):
        _fp = os.path.join(OUT, _p.strip("/"), "index.html"); _hh = open(_fp, encoding="utf-8").read(); _m = _r.search(r"<h1>(.*?)</h1>", _hh); _pop.append((html.unescape(_m.group(1)) if _m else _p, _p))
_home_title = SEO.get("home_title") or ("%s: Free Online Converters, Calculators & PDF Tools" % SITE)
_home_desc = SEO.get("home_description") or "Free online unit converters, calculators, PDF tools, photo and video editor, QR codes and more. No login, no paywall, no watermark. Runs in your browser."
_PS = ["/inches-to-centimeters/", "/centimeters-to-inches/", "/pounds-to-kilograms/", "/kilograms-to-pounds/", "/fahrenheit-to-celsius/", "/celsius-to-fahrenheit/", "/miles-to-kilometers/", "/kilometers-to-miles/", "/feet-to-meters/", "/ounces-to-grams/", "/cups-to-milliliters/", "/gallons-to-liters/", "/merge-pdf/", "/split-pdf/", "/compress-pdf/", "/jpg-to-pdf/", "/qr-code-generator/", "/password-generator/", "/word-counter/", "/bmi-calculator/", "/age-calculator/", "/mortgage-calculator/", "/photo-editor/", "/video-editor/", "/time-zone-converter/", "/mouse-sensitivity-converter/", "/json-formatter/", "/unix-timestamp-converter/"]
_popsearch = []
for _p in _PS:
    if _has(_p):
        _fp = os.path.join(OUT, _p.strip("/"), "index.html"); _hh = open(_fp, encoding="utf-8").read(); _m = _r.search(r"<h1>(.*?)</h1>", _hh); _popsearch.append((html.unescape(_r.sub("<.*?>", "", _m.group(1))) if _m else _p, _p))
_FEAT = SC.get("featured") if isinstance(SC.get("featured"), list) and SC.get("featured") else ["/level-editor/", "/game-tutorials/", "/photo-editor/", "/video-editor/", "/screen-recorder/", "/merge-pdf/", "/qr-code-generator/", "/meme-maker/", "/password-generator/"]
_feat = []
for _p in _FEAT:
    if isinstance(_p, str) and _has(_p):
        _hh = open(os.path.join(OUT, _p.strip("/"), "index.html"), encoding="utf-8").read(); _m = _r.search(r"<h1>(.*?)</h1>", _hh); _d = _r.search(r'<meta name="description" content="([^"]*)"', _hh)
        _feat.append((html.unescape(_r.sub("<.*?>", "", _m.group(1))) if _m else _p, html.unescape(_d.group(1)) if _d else "", _p))
def _fshort(t, n=110): return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + "…"
_feat_html = ""
if _feat:
    _sp = _feat[0]
    _feat_html = ('<section class="feat" aria-label="Start here"><div class="spot" id="spot" data-list=\'%s\'><span class="spot-k">Pick of the day</span><a class="spot-a" href="%s%s"><b>%s</b><small>%s</small><em>Open it →</em></a></div>'
        '<div class="flag">%s</div><p class="surp"><button type="button" class="ed-btn pri" id="surp" data-list=\'%s\'>🎲 Surprise me</button> <span class="note">Jumps to a random tool.</span></p></section>') % (
        esc(json.dumps([[a, _fshort(b), PREFIX + c] for a, b, c in _feat])), PREFIX, _sp[2], esc(_sp[0]), esc(_fshort(_sp[1])),
        "".join('<a class="fc" href="%s%s"><b>%s</b><small>%s</small></a>' % (PREFIX, c, esc(a), esc(_fshort(b, 80))) for a, b, c in _feat[:6]),
        esc(json.dumps([PREFIX + c for _, _, c in _feat] + [PREFIX + p for _, p in _pop])))
_n = len(urls)
_hero = ('<section class="hero"><div class="herotx"><h1>Free online tools that just work</h1><p class="lead">Convert, calculate, create and check, right in your browser. No sign-up, nothing to install, nothing uploaded.</p>'
         '<form class="sf big" role="search" action="%s/search/" method="get"><input type="search" name="q" placeholder="Search, e.g. “cups to grams”" aria-label="Search all tools" autocomplete="off"><button type="submit">Search</button></form>'
         '<ul class="chips"><li>100%% free</li><li>No sign-up</li><li>Runs in your browser</li><li>%s+ pages</li></ul></div>%s</section>') % (PREFIX, format(_n // 100 * 100, ","), ('<div class="heroart">%s%s</div>' % ((('<p class="bub"%s>%s</p>' % (_jattr("/", "home"), esc(joke_for("/", "home")))) if joke_for("/", "home") else ""), BIGMASCOT)))
_home = (_hero + _feat_html + '<section class="recent" id="recent" hidden><h2>Pick up where you left off</h2><div class="links"></div></section>' +
         "<h2>Browse by category</h2><div class='cards'>%s</div>" % "".join(_card(c) for c in CARDS) +
         "<h2>Popular right now</h2><div class='links'>%s</div>" % "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(n)) for n, p in _pop) +
         "<h2>Quick length converter</h2>" + converter_box(CATS["length"][1], 1, 6) + ad() + converter_js(CATS["length"][1], 1, 6) +
         "<h2>What you can do on %s</h2><p>%s</p>" % (esc(SITE), esc(SEO.get("home_text") or "Convert units (length, weight, temperature, volume, speed), convert currencies, calculate loans, BMI, age and dates, merge, split and compress PDFs, edit photos and videos without a watermark, make QR codes, check your mouse, keyboard and screen, translate time zones, and look up Unicode symbols and study guides for schools around the world. Everything is free, needs no login or paywall, and runs in your browser.")) +
         "<h2>Popular searches</h2><div class='links'>%s</div>" % "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(n)) for n, p in _popsearch) +
         "<h2>Why people use %s</h2><ul><li><b>Private by design:</b> tools run in your browser, so your files and text are not uploaded.</li><li><b>Fast:</b> results appear as you type.</li><li><b>Honest numbers:</b> standard conversion factors, official sources where we cite them.</li></ul>" % esc(SITE))
write("/", page(_home_title, _home_desc, "/", _home))
write("/search/", page("Search %s" % SITE, "Search every tool and reference page.", "/search/",
      "<h1>Search tools</h1><form class='sf big' data-page role='search' onsubmit='return false'><input type='search' name='q' placeholder='Search all tools…' aria-label='Search all tools' autofocus autocomplete='off'></form><div id='sp' style='margin-top:14px' aria-live='polite'></div>"))
# ---------------- polish every page
for _fp in sorted(_glob.glob(os.path.join(OUT, "**", "index.html"), recursive=True)): polish_file(_fp)
_idx = []; _s = set()
for t_, p_ in _SEEN_IDX:
    if p_ not in _s: _s.add(p_); _idx.append([t_, p_])
open(os.path.join(OUT, "search-index.json"), "w", encoding="utf-8").write(json.dumps(_idx, ensure_ascii=False, separators=(",", ":")))
open(os.path.join(ROOT, "tool_descriptions.default.json"), "w", encoding="utf-8").write(json.dumps({"_help": "Auto-generated every build. Do not edit. Copy entries into tool_descriptions.json to override them.", **_TD_EXPORT}, ensure_ascii=False, indent=1))
print("polished", len(_idx), "pages; search index", len(_idx))
