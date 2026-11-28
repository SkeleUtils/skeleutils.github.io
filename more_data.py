# Data-driven pages: screen sizes, resolutions, download times, time differences, cheat sheets. Loaded by generate.py.
import math
from zoneinfo import ZoneInfo
import datetime as _dt

def fmt(x):
    if x == 0: return "0"
    ax = abs(x)
    if ax >= 1e15 or ax < 1e-6: return "%.3e" % x
    d = max(0, 3 - int(math.floor(math.log10(ax))))
    s = "{:,.{d}f}".format(round(x, d), d=d)
    return s.rstrip("0").rstrip(".") if "." in s else s
def dpage(path, title, h1, intro, inner, faq=None, rel="", script=""):
    tool_shell(path, title, h1, intro, inner, script, faq=faq, rel=rel)
def tbl(head, rows):
    return "<table><tr>%s</tr>%s</table>" % ("".join("<th>%s</th>" % esc(h) for h in head), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows))
def sz(x): return ("%g" % x)
def szs(x): return ("%g" % x).replace(".", "-")
def inch_cm(i): return "%s in (%s cm)" % (fmt(i), fmt(i * 2.54))

# ======================================================= MONITOR / LAPTOP SCREEN PAGES
RESN = {"1080p": ("Full HD (1080p)", 1920, 1080), "1440p": ("QHD (1440p)", 2560, 1440), "4k": ("4K UHD", 3840, 2160), "1200p": ("WUXGA (1920×1200)", 1920, 1200),
        "uw1080": ("UltraWide FHD (2560×1080)", 2560, 1080), "uw1440": ("UltraWide QHD (3440×1440)", 3440, 1440), "uw1600": ("UltraWide (3840×1600)", 3840, 1600), "duhd": ("Dual QHD (5120×1440)", 5120, 1440)}
MON = [(13.3, "1080p"), (13.3, "4k"), (15.6, "1080p"), (15.6, "4k"), (16, "1200p"), (17.3, "1080p"), (21.5, "1080p"), (24, "1080p"), (24, "1440p"), (24, "4k"), (25, "1440p"), (27, "1080p"), (27, "1440p"),
       (27, "4k"), (28, "4k"), (32, "1440p"), (32, "4k"), (34, "uw1440"), (34, "uw1080"), (38, "uw1600"), (43, "4k"), (49, "duhd"), (55, "4k")]
def mon_slug(s, r): return "%s-inch-%s-%s" % (szs(s), r, "laptop-screen" if s <= 17.3 else "monitor")
def mon_stats(s, r):
    nm, w, h = RESN[r]; dg = math.hypot(w, h); ppi = dg / s
    return dict(nm=nm, w=w, h=h, ppi=ppi, wi=s * w / dg, hi=s * h / dg, pitch=25.4 / ppi, mp=w * h / 1e6, rel=w * h / (1920 * 1080), dist=3438 / ppi)
MON_LINKS = [("%s\" %s %s" % (sz(s), RESN[r][0], "laptop" if s <= 17.3 else "monitor"), "/%s/" % mon_slug(s, r)) for s, r in MON]
for s, r in MON:
    st = mon_stats(s, r); lap = s <= 17.3; kind = "laptop screen" if lap else "monitor"; ppi = st["ppi"]
    dens = ("low pixel density: at desk distance you may notice individual pixels and slightly soft text edges" if ppi < 90 else "standard pixel density that suits normal desk use" if ppi < 110
            else "high pixel density with crisp text at typical desk distance" if ppi < 140 else "very high (HiDPI) pixel density where text and icons look smooth and sharp" if ppi < 200 else "retina-class pixel density where individual pixels are practically invisible")
    scale = max(1.0, round(ppi / 96 * 4) / 4); ws, hs = st["w"] / scale, st["h"] / scale
    same_res = "".join('<a href="%s/%s/">%s" %s</a>' % (PREFIX, mon_slug(a, b), sz(a), RESN[b][0]) for a, b in MON if b == r and (a, b) != (s, r))
    same_size = "".join('<a href="%s/%s/">%s" %s</a>' % (PREFIX, mon_slug(a, b), sz(a), RESN[b][0]) for a, b in MON if a == s and (a, b) != (s, r))
    rows = [("Resolution", "%d × %d (%s)" % (st["w"], st["h"], st["nm"])), ("Pixel density", "%s PPI" % fmt(ppi)), ("Dot pitch", "%s mm" % fmt(st["pitch"])), ("Screen width", inch_cm(st["wi"])),
            ("Screen height", inch_cm(st["hi"])), ("Screen area", "%s sq in (%s sq cm)" % (fmt(st["wi"] * st["hi"]), fmt(st["wi"] * st["hi"] * 6.4516))), ("Total pixels", "%s million" % fmt(st["mp"])),
            ("Pixels vs 1080p", "%s×" % fmt(st["rel"])), ("Pixels become invisible beyond", inch_cm(st["dist"])), ("Suggested scaling", "%d%% (workspace ≈ %d × %d)" % (round(scale * 100), round(ws), round(hs)))]
    inner = ("<p>A %s\" %s with a resolution of %d × %d has a pixel density of <strong>%s PPI</strong>. That is %s.</p>" % (sz(s), kind, st["w"], st["h"], fmt(ppi), dens) + tbl(["Spec", "Value"], [(a, b) for a, b in rows]) +
             "<h2>What these numbers mean</h2><p>The screen measures about %s wide by %s tall, based on the %s diagonal and the %s aspect ratio. "
             "By the common one-arcminute rule, individual pixels stop being distinguishable beyond roughly %s, so sitting farther than that gives no extra sharpness benefit. "
             "A %s display pushes %s× the pixels of a 1080p screen, so %s.</p>" % (inch_cm(st["wi"]), inch_cm(st["hi"]), sz(s) + " in", "%d:%d" % ((st["w"] // math.gcd(st["w"], st["h"])), (st["h"] // math.gcd(st["w"], st["h"]))),
              inch_cm(st["dist"]), esc(st["nm"]), fmt(st["rel"]), "it needs a stronger graphics card to hit the same frame rate in games" if st["rel"] > 1.5 else "it is easy for almost any graphics card to drive at high frame rates" if st["rel"] <= 1.05 else "it asks a bit more of your graphics card than 1080p")
             + ad() + "<h2>Same resolution, other sizes</h2><div class='links'>%s</div><h2>Same size, other resolutions</h2><div class='links'>%s</div>" % (same_res or "–", same_size or "–")
             + '<p><a href="%s/ppi-calculator/">Calculate PPI for any screen →</a></p>' % PREFIX)
    faq = [("What is the PPI of a %s-inch %s %s?" % (sz(s), RESN[r][0], kind), "About %s pixels per inch." % fmt(ppi)), ("What are the dimensions of a %s-inch 16:9 screen?" % sz(s) if abs(st["w"] / st["h"] - 16 / 9) < .01 else "How big is a %s-inch %s screen?" % (sz(s), RESN[r][0]), "The visible area is about %s wide and %s tall." % (inch_cm(st["wi"]), inch_cm(st["hi"])))]
    dpage("/%s/" % mon_slug(s, r), "%s-Inch %s %s: PPI, Dimensions & Scaling" % (sz(s), RESN[r][0], cap(kind)), "%s-Inch %s %s: PPI & Dimensions" % (sz(s), RESN[r][0], cap(kind)),
          "%s\" %s at %d×%d: %s PPI, %s × %s screen size, dot pitch and suggested scaling." % (sz(s), kind, st["w"], st["h"], fmt(ppi), inch_cm(st["wi"]), inch_cm(st["hi"])), inner, faq=faq, rel=_rel(MON_LINKS[:0]))
# ======================================================= TV DIMENSION PAGES
TVS = [24, 32, 40, 43, 50, 55, 58, 65, 70, 75, 77, 83, 85, 98, 100]
d16 = math.hypot(16, 9)
def tv_slug(s): return "%d-inch-tv-dimensions" % s
TV_LINKS = [('%d" TV Dimensions' % s, "/%s/" % tv_slug(s)) for s in TVS]
for i, s in enumerate(TVS):
    w, h = s * 16 / d16, s * 9 / d16; area = w * h; thx = 0.5 * w / math.tan(math.radians(20)); smpte = 0.5 * w / math.tan(math.radians(15))
    prev = TVS[i - 1] if i else None; nxt = TVS[i + 1] if i + 1 < len(TVS) else None
    cmp_ = ""
    if prev: pa = (prev * 16 / d16) * (prev * 9 / d16); cmp_ += "<li>%s%% more screen area than a %d\" TV.</li>" % (fmt((area / pa - 1) * 100), prev)
    if nxt: na = (nxt * 16 / d16) * (nxt * 9 / d16); cmp_ += "<li>The next size up, %d\", has %s%% more area.</li>" % (nxt, fmt((na / area - 1) * 100))
    rows = [("Diagonal", inch_cm(s)), ("Width", inch_cm(w)), ("Height", inch_cm(h)), ("Screen area", "%s sq in (%s sq m)" % (fmt(area), fmt(area * 0.00064516))),
            ("Viewing distance (THX, 40° view)", inch_cm(thx)), ("Viewing distance (SMPTE, 30° view)", inch_cm(smpte)),
            ("Pixel density at 1080p", "%s PPI" % fmt(math.hypot(1920, 1080) / s)), ("Pixel density at 4K", "%s PPI" % fmt(math.hypot(3840, 2160) / s)), ("Pixel density at 8K", "%s PPI" % fmt(math.hypot(7680, 4320) / s))]
    sug = ("a small bedroom, kitchen or desk setup" if s <= 32 else "a bedroom or small living room" if s <= 43 else "an average living room" if s <= 55 else "a medium to large living room" if s <= 65 else "a large living room or home cinema" if s <= 77 else "a dedicated media room or home theater")
    near = "".join('<a href="%s/%s/">%d" TV</a>' % (PREFIX, tv_slug(x), x) for x in TVS if x != s)
    inner = ("<p>A %d-inch 16:9 TV measures about <strong>%s wide and %s tall</strong> (screen only, without bezel or stand). It is typically a good fit for %s.</p>" % (s, inch_cm(w), inch_cm(h), sug) + tbl(["Measurement", "Value"], rows) +
             "<h2>How far should you sit?</h2><p>Using the THX guideline (about a 40° field of view), the ideal distance for a %d\" TV is around %s; the more conservative SMPTE guideline (30°) gives about %s. "
             "Sit closer for a more immersive picture if the resolution is high enough, or farther if you prefer to see the whole screen at a glance.</p>" % (s, inch_cm(thx), inch_cm(smpte)) +
             "<h2>Size compared with other TVs</h2><ul>%s</ul><p>Always leave extra room for the TV's bezel, stand and any wall mount. Check the exact width in the manufacturer's spec sheet before buying furniture.</p>" % cmp_ + ad() +
             "<h2>Other TV sizes</h2><div class='links'>%s</div>" % near)
    dpage("/%s/" % tv_slug(s), "%d-Inch TV Dimensions: Width, Height & Viewing Distance" % s, "%d-Inch TV Dimensions" % s, "A %d\" 16:9 TV is %s wide and %s tall. Includes viewing distance and screen area." % (s, inch_cm(w), inch_cm(h)), inner,
          faq=[("How wide is a %d-inch TV?" % s, "About %s for the screen itself." % inch_cm(w)), ("How tall is a %d-inch TV?" % s, "About %s for the screen itself." % inch_cm(h))])
# ======================================================= RESOLUTION PAGES
RESL = [(640, 480, "VGA"), (800, 600, "SVGA"), (1024, 768, "XGA"), (1280, 720, "HD / 720p"), (1280, 800, "WXGA"), (1280, 1024, "SXGA"), (1366, 768, "HD (laptop standard)"), (1440, 900, "WXGA+"), (1600, 900, "HD+"),
        (1600, 1200, "UXGA"), (1680, 1050, "WSXGA+"), (1920, 1080, "Full HD / 1080p"), (1920, 1200, "WUXGA"), (2048, 1080, "DCI 2K"), (2560, 1080, "UltraWide FHD"), (2560, 1440, "QHD / 1440p"), (2560, 1600, "WQXGA"),
        (3440, 1440, "UltraWide QHD"), (3840, 1080, "Dual Full HD"), (3840, 1600, "UltraWide 4K (WQHD+)"), (3840, 2160, "4K UHD / 2160p"), (4096, 2160, "DCI 4K"), (5120, 1440, "Dual QHD"), (5120, 2880, "5K"), (7680, 4320, "8K UHD")]
def res_slug(w, h): return "%dx%d-resolution" % (w, h)
RES_LINKS = [("%d×%d (%s)" % (w, h, n), "/%s/" % res_slug(w, h)) for w, h, n in RESL]
for w, h, n in RESL:
    g = math.gcd(w, h); ar = "%d:%d" % (w // g, h // g); ratio = w / h
    for a, b in ((16, 9), (16, 10), (21, 9), (32, 9), (4, 3), (5, 4), (3, 2)):
        if abs(ratio - a / b) < 0.02: ar_label = "%d:%d" % (a, b); break
    else: ar_label = ar
    mp = w * h / 1e6; frame = w * h * 3 / 1e6; gbps = w * h * 24 * 60 / 1e9
    rows = [("Resolution", "%d × %d pixels" % (w, h)), ("Common name", n), ("Aspect ratio", "%s (exact %s)" % (ar_label, ar) if ar_label != ar else ar), ("Total pixels", "%s million (%s MP)" % (fmt(mp), fmt(mp))),
            ("Pixels vs 1080p", "%s×" % fmt(w * h / (1920 * 1080))), ("Uncompressed 24-bit frame", "%s MB" % fmt(frame)), ("Uncompressed video at 60 fps", "%s Gbps" % fmt(gbps))]
    ppis = [(s, math.hypot(w, h) / s) for s in (13.3, 15.6, 21.5, 24, 27, 32, 43, 55)]
    same_ar = "".join('<a href="%s/%s/">%d×%d</a>' % (PREFIX, res_slug(a, b), a, b) for a, b, _ in RESL if (a, b) != (w, h) and abs(a / b - ratio) < 0.02)
    use = ("an older standard now mostly seen in legacy systems and very small displays" if w * h <= 1024 * 768 else "an entry-level resolution that looks soft on large screens" if w * h < 1920 * 1080 else
           "the mainstream standard for monitors, TVs and streaming" if (w, h) == (1920, 1080) else "a sharper step up from 1080p, popular for gaming and productivity" if w * h <= 2560 * 1600 else
           "a very high resolution that needs a powerful graphics card to run games smoothly" if w * h <= 3840 * 2160 else "a premium, ultra-high resolution mostly for professional use and large screens")
    inner = ("<p>%d × %d (%s) is %s. It has an aspect ratio of %s and contains %s million pixels.</p>" % (w, h, n, use, ar_label, fmt(mp)) + tbl(["Property", "Value"], rows) +
             "<h2>Pixel density at common screen sizes</h2>" + tbl(["Screen size", "Pixels per inch"], [("%s\"" % sz(s), "%s PPI" % fmt(p)) for s, p in ppis]) + ad() +
             "<p>Higher PPI means sharper text and images. As a rough guide, about 100–110 PPI is comfortable on a desktop monitor, and 220 PPI or more is considered retina-class at normal distance.</p>"
             + ("<h2>Other %s resolutions</h2><div class='links'>%s</div>" % (ar_label, same_ar) if same_ar else "") + "<p><a href='%s/aspect-ratio-calculator/'>Aspect ratio calculator →</a> · <a href='%s/ppi-calculator/'>PPI calculator →</a></p>" % (PREFIX, PREFIX))
    dpage("/%s/" % res_slug(w, h), "%d×%d Resolution (%s): Aspect Ratio, Megapixels & PPI" % (w, h, n), "%d×%d Resolution (%s)" % (w, h, n), "%d × %d is a %s resolution with %s million pixels and an aspect ratio of %s." % (w, h, n, fmt(mp), ar_label), inner,
          faq=[("What aspect ratio is %d×%d?" % (w, h), "%s." % ar_label), ("How many pixels is %d×%d?" % (w, h), "%s pixels (%s megapixels)." % (fmt(w * h), fmt(mp)))])
# ======================================================= DOWNLOAD TIME PAGES
DL_S = [1, 5, 10, 25, 50, 100, 150]; DL_V = [10, 25, 50, 100, 300, 1000]
def tm(sec):
    sec = int(round(sec)); d, r = divmod(sec, 86400); h, r = divmod(r, 3600); m, s = divmod(r, 60)
    return " ".join(x for x in ("%d d" % d if d else "", "%d h" % h if h else "", "%d min" % m if m else "", "%d s" % s if (s and not d and not h) or not (d or h or m) else "") if x)
def dl_slug(g, v): return "download-%dgb-at-%dmbps" % (g, v)
DL_LINKS = [("%d GB at %d Mbps" % (g, v), "/%s/" % dl_slug(g, v)) for g in DL_S for v in DL_V]
for g in DL_S:
    for v in DL_V:
        ideal = g * 8000 / v; real = ideal / 0.85
        t_sp = tbl(["Internet speed", "Ideal time", "Realistic (~85%)"], [("%d Mbps (%s MB/s)" % (x, fmt(x / 8)), tm(g * 8000 / x), tm(g * 8000 / x / 0.85)) for x in (10, 25, 50, 100, 200, 500, 1000)])
        t_sz = tbl(["File size", "Ideal time at %d Mbps" % v, "Realistic"], [("%d GB" % x, tm(x * 8000 / v), tm(x * 8000 / v / 0.85)) for x in (1, 5, 10, 25, 50, 100, 150, 200)])
        feel = ("under a minute" if ideal < 60 else "a few minutes" if ideal < 900 else "under an hour" if ideal < 3600 else "around an hour" if ideal < 7200 else "a few hours" if ideal < 21600 else "most of a day" if ideal < 86400 else "more than a day")
        inner = ("<p>Downloading <strong>%d GB</strong> at <strong>%d Mbps</strong> takes about <strong>%s</strong> in ideal conditions, or roughly <strong>%s</strong> in real life. At %d Mbps your connection moves about %s MB per second, so this download takes %s.</p>" % (g, v, tm(ideal), tm(real), v, fmt(v / 8), feel) +
                 "<h2>%d GB at different speeds</h2>%s" % (g, t_sp) + ad() + "<h2>Different file sizes at %d Mbps</h2>%s" % (v, t_sz) +
                 "<h2>Why real downloads are slower</h2><p>Speeds on internet plans are measured in megabits per second, while file sizes are in gigabytes, so one gigabyte is 8,000 megabits (8,000 Mb). Protocol overhead, Wi-Fi quality, server limits and other devices on your network typically cost 10–20%%, so we show a realistic estimate that assumes 85%% of your plan speed.</p>"
                 '<p><a href="%s/game-download-time-calculator/">Use the download time calculator →</a></p>' % PREFIX)
        dpage("/%s/" % dl_slug(g, v), "How Long to Download %d GB at %d Mbps?" % (g, v), "How Long to Download %d GB at %d Mbps?" % (g, v), "%d GB at %d Mbps takes about %s (ideal) or %s (realistic)." % (g, v, tm(ideal), tm(real)), inner,
              faq=[("How long does %d GB take at %d Mbps?" % (g, v), "About %s with a perfect connection and %s in typical conditions." % (tm(ideal), tm(real)))])
# ======================================================= TIME DIFFERENCE PAGES
CITIES = [("Cairo", "Africa/Cairo", "Egypt"), ("Riyadh", "Asia/Riyadh", "Saudi Arabia"), ("Dubai", "Asia/Dubai", "United Arab Emirates"), ("Istanbul", "Europe/Istanbul", "Türkiye"), ("London", "Europe/London", "United Kingdom"),
          ("Paris", "Europe/Paris", "France"), ("Berlin", "Europe/Berlin", "Germany"), ("New York", "America/New_York", "United States"), ("Los Angeles", "America/Los_Angeles", "United States"), ("Toronto", "America/Toronto", "Canada"),
          ("Mumbai", "Asia/Kolkata", "India"), ("Singapore", "Asia/Singapore", "Singapore"), ("Tokyo", "Asia/Tokyo", "Japan"), ("Sydney", "Australia/Sydney", "Australia"), ("Johannesburg", "Africa/Johannesburg", "South Africa"), ("São Paulo", "America/Sao_Paulo", "Brazil")]
def uoff(tz, m): return ZoneInfo(tz).utcoffset if False else _dt.datetime(2026, m, 15, 12, tzinfo=ZoneInfo(tz)).utcoffset().total_seconds() / 3600
def uo(h): return "UTC%+g" % h if h != int(h) else "UTC%+d" % h
def tdslug(a, b): return "%s-to-%s-time-difference" % (a.lower().replace(" ", "-").replace("ã", "a"), b.lower().replace(" ", "-").replace("ã", "a"))
def Hh(x): return "%g hour%s" % (x, "" if x == 1 else "s")
def hh(x):
    x = x % 24; return "%02d:%02d" % (int(x), round((x - int(x)) * 60))
TD_JS = r"""function off(ms,tz){ms=Math.floor(ms/1000)*1000;var f=new Intl.DateTimeFormat('en-US',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit'}),p={};f.formatToParts(new Date(ms)).forEach(function(x){p[x.type]=x.value});return(Date.UTC(p.year,p.month-1,p.day,p.hour%24,p.minute,p.second)-ms)/36e5}
function go(){var n=Date.now(),a=off(n,'__A__'),b=off(n,'__B__'),d=b-a;[['ca','__A__'],['cb','__B__']].forEach(function(z){document.getElementById(z[0]).textContent=new Intl.DateTimeFormat('en-US',{timeZone:z[1],weekday:'short',hour:'numeric',minute:'2-digit',second:'2-digit',hour12:false}).format(new Date(n))});
var ad=Math.abs(d),hrs=Math.floor(ad),mins=Math.round((ad-hrs)*60);document.getElementById('cd').textContent=d===0?'No time difference right now.':'__BN__ is '+hrs+' h'+(mins?' '+mins+' min':'')+(d>0?' ahead of ':' behind ')+'__AN__ right now.'}
go();setInterval(go,1000);"""
TD_LINKS = []
for an, atz, ac in CITIES:
    for bn, btz, bc in CITIES:
        if an != bn: TD_LINKS.append(("%s to %s time difference" % (an, bn), "/%s/" % tdslug(an, bn)))
for an, atz, ac in CITIES:
    for bn, btz, bc in CITIES:
        if an == bn: continue
        aw, as_ = uoff(atz, 1), uoff(atz, 7); bw, bs = uoff(btz, 1), uoff(btz, 7); dw, ds = bw - aw, bs - as_
        adst, bdst = aw != as_, bw != bs
        def ovl(d):  # overlap of 9-17 in A with 9-17 in B, shown in A's local time
            s_, e_ = max(9, 9 - d), min(17, 17 - d)
            return "%s–%s %s time (%s–%s in %s)" % (hh(s_), hh(e_), an, hh(s_ + d), hh(e_ + d), bn) if e_ > s_ else "none: the 9-to-5 working days do not overlap"
        diff_txt = ("%s is %s ahead of %s" if dw >= 0 else "%s is %s behind %s") % (bn, Hh(abs(dw)) if dw else "0 hours", an)
        import collections
        _d = collections.Counter()
        for _i in range(0, 365, 3):
            _t = _dt.datetime(2026, 1, 1, 12) + _dt.timedelta(days=_i)
            _d[round(_t.replace(tzinfo=ZoneInfo(btz)).utcoffset().total_seconds() / 3600 - _t.replace(tzinfo=ZoneInfo(atz)).utcoffset().total_seconds() / 3600, 2)] += 1
        main = _d.most_common(1)[0][0]; others = sorted(abs(k) for k in _d if k != main)
        if len(_d) == 1: vary = "The gap stays at %s all year." % Hh(abs(main))
        elif adst and bdst: vary = "The gap is usually %s, but for a few weeks in spring and autumn it is %s, because the two places change their clocks on different dates." % (Hh(abs(main)), " or ".join(Hh(o) for o in others))
        else: vary = "The gap changes through the year: %s in January and %s in July, because %s observes daylight saving time." % (Hh(abs(dw)), Hh(abs(ds)), an if adst else bn)
        conv = tbl(["%s time" % an, "%s time (January)" % bn, "%s time (July)" % bn], [(hh(t), hh(t + dw) + (" (+1 day)" if t + dw >= 24 else " (−1 day)" if t + dw < 0 else ""), hh(t + ds) + (" (+1 day)" if t + ds >= 24 else " (−1 day)" if t + ds < 0 else "")) for t in (6, 9, 12, 15, 18, 21)])
        inner = ("<p><strong id='cd'>Calculating…</strong></p><div class='row'><div class='box' style='flex:1 1 200px'><div style='color:var(--mut)'>%s</div><div class='res' id='ca' style='margin:0'>--</div></div><div class='box' style='flex:1 1 200px'><div style='color:var(--mut)'>%s</div><div class='res' id='cb' style='margin:0'>--</div></div></div>" % (esc(an), esc(bn)) +
                 "<p>In January, %s (%s) is on %s and %s (%s) on %s, so %s. In July the offsets are %s and %s. %s</p>" % (an, ac, uo(aw), bn, bc, uo(bw), diff_txt, uo(as_), uo(bs), vary) + ad() +
                 "<h2>Best time to call or schedule a meeting</h2><p>With a standard 9:00–17:00 working day in both cities, the overlap in January is <b>%s</b>; in July it is <b>%s</b>.</p>" % (ovl(dw), ovl(ds)) +
                 "<h2>%s to %s time conversion</h2>%s" % (esc(an), esc(bn), conv) +
                 "<p>Daylight saving: %s %s, %s %s. Offsets come from the IANA time zone database at build time; governments sometimes change the rules, so check the live clocks above for today's exact difference.</p>" % (an, "observes it" if adst else "does not observe it", bn, "observes it" if bdst else "does not observe it") +
                 "<p><a href='%s/%s/'>%s to %s →</a> · <a href='%s/time-zone-converter/'>Time zone converter →</a></p>" % (PREFIX, tdslug(bn, an), esc(bn), esc(an), PREFIX))
        scr = "<script>(function(){" + TD_JS.replace("__A__", atz).replace("__B__", btz).replace("__AN__", an).replace("__BN__", bn) + "})();</script>"
        dpage("/%s/" % tdslug(an, bn), "%s to %s Time Difference – Current Time & Best Meeting Hours" % (an, bn), "Time Difference: %s to %s" % (an, bn),
              "%s is %s %s %s. Live clocks, daylight saving changes and overlapping working hours." % (bn, Hh(abs(dw)), "ahead of" if dw >= 0 else "behind", an), inner, script=scr,
              faq=[("What is the time difference between %s and %s?" % (an, bn), "%s %s" % (diff_txt + " in January.", vary))])
# hub
TD_HUB = "".join("<h2>%s</h2><div class='links'>%s</div>" % (esc(an), "".join('<a href="%s/%s/">%s → %s</a>' % (PREFIX, tdslug(an, bn), esc(an), esc(bn)) for bn, _, _ in CITIES if bn != an)) for an, _, _ in CITIES)
dpage("/time-difference/", "Time Difference Between Cities – World Time Zone Comparisons", "Time Difference Between Cities", "Pick two cities to see the time difference, live clocks and the best hours to call.", TD_HUB + ad())
# ======================================================= CHEAT SHEETS
CS_LINKS = [("Oven Temperature Conversion Chart", "/oven-temperature-conversion-chart/"), ("Cooking Measurement Equivalents", "/cooking-measurement-equivalents/"), ("Metric Prefixes Chart", "/metric-prefixes-chart/"),
            ("Roman Numerals Chart (1–100)", "/roman-numerals-chart/"), ("ASCII Table", "/ascii-table/")]
CS_REL = _rel(CS_LINKS)
OV = [("¼", 110, "Very cool"), ("½", 120, "Very cool"), ("1", 140, "Cool"), ("2", 150, "Cool"), ("3", 160, "Very moderate"), ("4", 180, "Moderate"), ("5", 190, "Moderately hot"), ("6", 200, "Hot"), ("7", 220, "Hot"), ("8", 230, "Very hot"), ("9", 240, "Very hot")]
dpage("/oven-temperature-conversion-chart/", "Oven Temperature Conversion Chart – °C, °F, Gas Mark & Fan", "Oven Temperature Conversion Chart", "Convert oven temperatures between Celsius, Fahrenheit, gas mark and fan-oven settings.",
      tbl(["Gas mark", "°C", "Fan °C (approx.)", "°F (exact)", "°F (typical recipe)", "Description"], [(g, c, c - 20, fmt(c * 9 / 5 + 32), {110: 225, 120: 250, 140: 275, 150: 300, 160: 325, 180: 350, 190: 375, 200: 400, 220: 425, 230: 450, 240: 475}[c], d) for g, c, d in OV]) + ad() +
      "<p>Fan (convection) ovens run hotter, so the usual rule is to reduce the conventional temperature by about 20°C (25°F) or follow your oven's manual. Recipe books round Fahrenheit values to the nearest 25°F, which is why the exact and typical columns differ slightly.</p>"
      "<p><a href='%s/celsius-to-fahrenheit/'>Celsius to Fahrenheit converter →</a></p>" % PREFIX, rel=CS_REL)
CUPS = [("1 teaspoon", "1/3 tablespoon", 4.92892), ("1 tablespoon", "3 teaspoons", 14.7868), ("1 fluid ounce", "2 tablespoons", 29.5735), ("¼ cup", "4 tablespoons", 59.1471), ("⅓ cup", "5 tablespoons + 1 teaspoon", 78.8628),
        ("½ cup", "8 tablespoons", 118.294), ("1 cup", "16 tablespoons / 8 fl oz", 236.588), ("1 pint", "2 cups", 473.176), ("1 quart", "2 pints / 4 cups", 946.353), ("1 gallon", "4 quarts / 16 cups", 3785.41)]
dpage("/cooking-measurement-equivalents/", "Cooking Measurement Equivalents – Cups, Tablespoons, Teaspoons, ml", "Cooking Measurement Equivalents", "A quick reference chart for US kitchen measurements and their milliliter equivalents.",
      tbl(["US measure", "Equals", "Milliliters"], [(a, b, "%s ml" % fmt(c)) for a, b, c in CUPS]) + ad() +
      "<p>These are US customary volumes. A UK cup is traditionally 284 ml, an Australian cup 250 ml and a metric cup 250 ml, so check which system a recipe uses. Many recipes round a teaspoon to 5 ml and a tablespoon to 15 ml.</p>"
      "<p>Volume is not weight: a cup of flour and a cup of sugar weigh different amounts. See our <a href='%s/cooking/'>cups to grams conversions</a> for ingredient-specific numbers.</p>" % PREFIX, rel=CS_REL)
MP = [("tera", "T", 12), ("giga", "G", 9), ("mega", "M", 6), ("kilo", "k", 3), ("hecto", "h", 2), ("deca", "da", 1), ("(base unit)", "", 0), ("deci", "d", -1), ("centi", "c", -2), ("milli", "m", -3), ("micro", "µ", -6), ("nano", "n", -9), ("pico", "p", -12)]
dpage("/metric-prefixes-chart/", "Metric Prefixes Chart – kilo, mega, giga, milli, micro, nano", "Metric (SI) Prefixes Chart", "Every common SI prefix with its symbol, power of ten and number.",
      tbl(["Prefix", "Symbol", "Power of 10", "Multiplier"], [(p, s_, "10<sup>%d</sup>" % e, ("{:,}".format(10 ** e) if e >= 0 else ("0." + "0" * (-e - 1) + "1"))) for p, s_, e in MP]) + ad() +
      "<p>To convert between prefixed units, move the decimal point by the difference in exponents: 1 km = 10<sup>3</sup> m, so 2.5 km = 2,500 m. In computing, kilo/mega/giga are sometimes used as powers of 1,024; the unambiguous names are kibi, mebi and gibi.</p>", rel=CS_REL)
def roman(n):
    r = ""
    for v, s_ in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= v: r += s_; n -= v
    return r
dpage("/roman-numerals-chart/", "Roman Numerals Chart 1–100 (and Key Values)", "Roman Numerals Chart 1–100", "Roman numerals from 1 to 100, plus the symbols and rules.",
      "<h2>Symbols</h2>" + tbl(["I", "V", "X", "L", "C", "D", "M"], [(1, 5, 10, 50, 100, 500, 1000)]) + "<h2>1 to 100</h2>" + "<div class='row' style='align-items:flex-start'>" + "".join("<div style='flex:1 1 150px'>" + tbl(["#", "Roman"], [(n, roman(n)) for n in range(a, a + 25)]) + "</div>" for a in (1, 26, 51, 76)) + "</div>" + ad() +
      "<p>Rules: symbols are added from largest to smallest (VI = 6); a smaller symbol placed before a larger one is subtracted (IV = 4, IX = 9, XL = 40, XC = 90, CD = 400, CM = 900). Use our <a href='%s/roman-numeral-converter/'>Roman numeral converter</a> for any number up to 3,999.</p>" % PREFIX, rel=CS_REL)
CTRL = ["NUL (null)", "SOH (start of heading)", "STX (start of text)", "ETX (end of text)", "EOT (end of transmission)", "ENQ (enquiry)", "ACK (acknowledge)", "BEL (bell)", "BS (backspace)", "TAB (horizontal tab)", "LF (line feed)", "VT (vertical tab)", "FF (form feed)", "CR (carriage return)", "SO (shift out)", "SI (shift in)",
        "DLE (data link escape)", "DC1 (device control 1)", "DC2 (device control 2)", "DC3 (device control 3)", "DC4 (device control 4)", "NAK (negative acknowledge)", "SYN (synchronous idle)", "ETB (end of block)", "CAN (cancel)", "EM (end of medium)", "SUB (substitute)", "ESC (escape)", "FS (file separator)", "GS (group separator)", "RS (record separator)", "US (unit separator)"]
def asc(n): return CTRL[n] if n < 32 else ("space" if n == 32 else "DEL (delete)" if n == 127 else esc(chr(n)))
dpage("/ascii-table/", "ASCII Table – Decimal, Hex, Binary & Character Codes (0–127)", "ASCII Table", "All 128 ASCII characters with decimal, hexadecimal, octal and binary codes.",
      tbl(["Dec", "Hex", "Oct", "Binary", "Character"], [(n, "%02X" % n, "%03o" % n, "{:08b}".format(n), asc(n)) for n in range(128)]) + ad() +
      "<p>ASCII defines 128 characters: 33 control codes, the space, digits, letters and punctuation. Uppercase letters start at 65 (A) and lowercase at 97 (a); the two differ by exactly 32, one bit. Modern text uses UTF-8, which keeps ASCII values unchanged. Try the <a href='%s/text-to-binary-converter/'>text to binary converter</a>.</p>" % PREFIX, rel=CS_REL)
dpage("/cheat-sheets/", "Cheat Sheets & Reference Charts", "Cheat Sheets & Reference Charts", "Printable reference charts for cooking, math, computing and units.", "<div class='links'>%s</div>" % CS_REL + ad())
# hubs for data families
def hub(path, title, h1, intro, links):
    dpage(path, title, h1, intro, "<div class='links'>%s</div>" % _rel(links) + ad())
hub("/monitor-sizes/", "Monitor, Laptop & TV Sizes – PPI, Dimensions, Viewing Distance", "Screen Size Guides", "PPI, physical dimensions and viewing distance for popular monitor, laptop and TV sizes.", MON_LINKS + TV_LINKS)
hub("/screen-resolutions/", "Screen Resolutions Reference – Aspect Ratio, Megapixels, PPI", "Screen Resolutions", "Every common display resolution with its aspect ratio, pixel count and density.", RES_LINKS)
hub("/download-time/", "Download Time Calculator Pages – How Long to Download", "How Long Does a Download Take?", "Estimate download times for common file sizes and internet speeds.", DL_LINKS)
for lst in (MON_LINKS[:3], TV_LINKS[:3], RES_LINKS[11:14], DL_LINKS[10:13], CS_LINKS): popular.extend(lst)
