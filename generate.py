#!/usr/bin/env python3
"""Generates a static site of ~1000+ unit-converter pages. No dependencies."""
import json, os, shutil, math, datetime, html
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "dist")
cfg = json.load(open(os.path.join(ROOT, "config.json")))
from urllib.parse import urlparse
_u = urlparse(cfg["domain"].strip().rstrip("/"))
BASE = "%s://%s%s" % (_u.scheme.lower(), _u.netloc.lower(), _u.path.rstrip("/"))  # host names are case-insensitive; keep canonical URLs lowercase
# path prefix for links (works on github pages subpaths)
from urllib.parse import urlparse
PREFIX = urlparse(BASE).path.rstrip("/")

# (name, plural, symbol, a, b): base = v*a + b
def L(n, p, s, a, b=0): return (n, p, s, a, b)
CATS = {
 "length": ("Length", [
  L("meter","meters","m",1), L("kilometer","kilometers","km",1000), L("centimeter","centimeters","cm",0.01),
  L("millimeter","millimeters","mm",0.001), L("mile","miles","mi",1609.344), L("yard","yards","yd",0.9144),
  L("foot","feet","ft",0.3048), L("inch","inches","in",0.0254), L("nautical mile","nautical miles","nmi",1852),
  L("micrometer","micrometers","µm",1e-6)]),
 "weight": ("Weight & Mass", [
  L("kilogram","kilograms","kg",1), L("gram","grams","g",0.001), L("milligram","milligrams","mg",1e-6),
  L("pound","pounds","lb",0.45359237), L("ounce","ounces","oz",0.028349523125), L("stone","stone","st",6.35029318),
  L("metric ton","metric tons","t",1000), L("US ton","US tons","ton",907.18474)]),
 "temperature": ("Temperature", [
  L("degree Celsius","degrees Celsius","°C",1,0), L("degree Fahrenheit","degrees Fahrenheit","°F",5/9,-160/9),
  L("kelvin","kelvin","K",1,-273.15)]),
 "volume": ("Volume", [
  L("liter","liters","L",1), L("milliliter","milliliters","mL",0.001), L("US gallon","US gallons","gal",3.785411784),
  L("imperial gallon","imperial gallons","imp gal",4.54609), L("US quart","US quarts","qt",0.946352946),
  L("US pint","US pints","pt",0.473176473), L("US cup","US cups","cup",0.2365882365),
  L("US fluid ounce","US fluid ounces","fl oz",0.0295735295625), L("tablespoon","tablespoons","tbsp",0.01478676478125),
  L("teaspoon","teaspoons","tsp",0.00492892159375), L("cubic meter","cubic meters","m³",1000)]),
 "area": ("Area", [
  L("square meter","square meters","m²",1), L("square kilometer","square kilometers","km²",1e6),
  L("square foot","square feet","ft²",0.09290304), L("square inch","square inches","in²",0.00064516),
  L("square yard","square yards","yd²",0.83612736), L("acre","acres","ac",4046.8564224),
  L("hectare","hectares","ha",10000), L("square mile","square miles","mi²",2589988.110336)]),
 "speed": ("Speed", [
  L("meter per second","meters per second","m/s",1), L("kilometer per hour","kilometers per hour","km/h",1/3.6),
  L("mile per hour","miles per hour","mph",0.44704), L("knot","knots","kn",1852/3600), L("foot per second","feet per second","ft/s",0.3048)]),
 "data": ("Digital Storage", [
  L("byte","bytes","B",1), L("kilobyte","kilobytes","KB",1e3), L("megabyte","megabytes","MB",1e6),
  L("gigabyte","gigabytes","GB",1e9), L("terabyte","terabytes","TB",1e12), L("bit","bits","bit",0.125),
  L("kibibyte","kibibytes","KiB",1024), L("mebibyte","mebibytes","MiB",1048576), L("gibibyte","gibibytes","GiB",1073741824)]),
 "time": ("Time", [
  L("second","seconds","s",1), L("minute","minutes","min",60), L("hour","hours","h",3600), L("day","days","d",86400),
  L("week","weeks","wk",604800), L("year","years","yr",31557600), L("millisecond","milliseconds","ms",0.001)]),
 "energy": ("Energy", [
  L("joule","joules","J",1), L("kilojoule","kilojoules","kJ",1000), L("calorie","calories","cal",4.184),
  L("kilocalorie","kilocalories","kcal",4184), L("watt hour","watt hours","Wh",3600), L("kilowatt hour","kilowatt hours","kWh",3.6e6),
  L("BTU","BTUs","BTU",1055.05585262)]),
 "pressure": ("Pressure", [
  L("pascal","pascals","Pa",1), L("kilopascal","kilopascals","kPa",1000), L("bar","bars","bar",100000),
  L("PSI","PSI","psi",6894.757293168), L("atmosphere","atmospheres","atm",101325), L("mmHg","mmHg","mmHg",133.322387415)]), "angle": ("Angle", [
  L("degree","degrees","°",1), L("radian","radians","rad",57.29577951308232), L("gradian","gradians","grad",0.9), L("arcminute","arcminutes","′",1/60), L("arcsecond","arcseconds","″",1/3600), L("turn","turns","turn",360)]),
 "power": ("Power", [
  L("watt","watts","W",1), L("kilowatt","kilowatts","kW",1000), L("megawatt","megawatts","MW",1e6), L("horsepower","horsepower","hp",745.69987158227), L("metric horsepower","metric horsepower","PS",735.49875), L("BTU per hour","BTU per hour","BTU/h",0.29307107)]),
 "force": ("Force", [
  L("newton","newtons","N",1), L("kilonewton","kilonewtons","kN",1000), L("pound-force","pounds-force","lbf",4.4482216152605), L("kilogram-force","kilograms-force","kgf",9.80665), L("dyne","dynes","dyn",1e-5)]),
 "frequency": ("Frequency", [
  L("hertz","hertz","Hz",1), L("kilohertz","kilohertz","kHz",1e3), L("megahertz","megahertz","MHz",1e6), L("gigahertz","gigahertz","GHz",1e9), L("revolution per minute","revolutions per minute","rpm",1/60)]),
 "fuel": ("Fuel Efficiency", [
  L("kilometer per liter","kilometers per liter","km/L",1), L("mile per US gallon","miles per US gallon","mpg (US)",0.425143707), L("mile per imperial gallon","miles per imperial gallon","mpg (UK)",0.354006189), L("mile per liter","miles per liter","mi/L",1.609344)]),
 "datarate": ("Data Transfer Rate", [
  L("bit per second","bits per second","bps",1), L("kilobit per second","kilobits per second","Kbps",1e3), L("megabit per second","megabits per second","Mbps",1e6), L("gigabit per second","gigabits per second","Gbps",1e9),
  L("kilobyte per second","kilobytes per second","KB/s",8e3), L("megabyte per second","megabytes per second","MB/s",8e6), L("gigabyte per second","gigabytes per second","GB/s",8e9)]),
}

def slug(s): return s.lower().replace(" ", "-")
def fmt(x):
    if x == 0: return "0"
    ax = abs(x)
    if ax < 1e-5 or ax >= 1e15: return f"{x:.4e}"
    digits = max(0, 5 - int(math.floor(math.log10(ax))))
    s = f"{round(x, digits):,.{digits}f}"
    if "." in s: s = s.rstrip("0").rstrip(".")
    return s
def conv(v, f, t): return (v * f[3] + f[4] - t[4]) / t[3]
def esc(s): return html.escape(str(s))

OVR = {"degree Celsius": "celsius", "degree Fahrenheit": "fahrenheit"}
SLUG = {u[0]: OVR.get(u[0], slug(u[1])) for _, (_, us_) in CATS.items() for u in us_}
def sl(u): return SLUG[u[0]]
def cap(x): return x[:1].upper() + x[1:]
assert len(set(SLUG.values())) == len(SLUG), "duplicate slugs"

CSS = """:root{--bg:#fff;--fg:#1a1d23;--mut:#5b6370;--acc:#0b6bcb;--card:#f4f6f9;--bd:#dfe3e9}
@media(prefers-color-scheme:dark){:root{--bg:#12151a;--fg:#e8eaed;--mut:#9aa3af;--acc:#6aaeff;--card:#1b1f27;--bd:#2c323d}}
*{box-sizing:border-box}body{margin:0;font:16px/1.6 system-ui,sans-serif;background:var(--bg);color:var(--fg)}
.w{max-width:860px;margin:0 auto;padding:0 16px}header{border-bottom:1px solid var(--bd);padding:14px 0}
header a{font-weight:700;font-size:20px;color:var(--fg);text-decoration:none}a{color:var(--acc)}
h1{font-size:28px;line-height:1.25;margin:24px 0 8px}h2{font-size:20px;margin:28px 0 8px}
.box{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:18px;margin:16px 0}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
input,select{font:inherit;padding:10px;border:1px solid var(--bd);border-radius:8px;background:var(--bg);color:var(--fg);min-width:0;flex:1 1 140px}
table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid var(--bd);padding:6px 10px;text-align:left}
.res{font-size:24px;font-weight:700;margin-top:12px}.links{display:flex;flex-wrap:wrap;gap:8px}
.links a{background:var(--card);border:1px solid var(--bd);border-radius:20px;padding:4px 12px;text-decoration:none;font-size:14px}
footer{border-top:1px solid var(--bd);margin-top:40px;padding:20px 0;color:var(--mut);font-size:14px}
.aff{display:block;padding:14px;border:1px dashed var(--acc);border-radius:10px;text-align:center;text-decoration:none;font-weight:600}"""

def ad():
    if not cfg["adsense_client"]: return ""
    return (f'<ins class="adsbygoogle" style="display:block" data-ad-client="{esc(cfg["adsense_client"])}" '
            f'data-ad-slot="{esc(cfg["adsense_slot"])}" data-ad-format="auto" data-full-width-responsive="true"></ins>'
            '<script>(adsbygoogle=window.adsbygoogle||[]).push({});</script>')

HUBS = [("All tools", "/all-tools/"), ("Converters", "/converters/"), ("Cooking", "/cooking/"), ("Currency", "/currency-converter/"), ("Image tools", "/image-tools/"), ("PDF tools", "/pdf-tools/"),
        ("QR tools", "/qr-tools/"), ("Gaming", "/gaming-tools/"), ("Text & dev", "/text-tools/"), ("Calculators", "/calculators/"), ("Reference", "/reference/"), ("Time zones", "/time-difference/")]
def page(title, desc, path, body, extra_head="", ld=""):
    HUBLINKS = "".join('<a href="%s%s">%s</a>' % (PREFIX, p_, esc(n_)) for n_, p_ in HUBS)
    head_ads = (f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={esc(cfg["adsense_client"])}" crossorigin="anonymous"></script>'
                if cfg["adsense_client"] else "")
    an = (f'<script defer data-domain="{esc(cfg["analytics_domain"])}" src="https://plausible.io/js/script.js"></script>'
          if cfg["analytics_domain"] else "")
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE}{path}"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="website"><meta name="theme-color" content="#2f4256">
<style>{CSS}</style>{head_ads}{an}{ld}{extra_head}</head><body>
<header><div class="w"><a href="{PREFIX}/">{esc(cfg['site_name'])}</a></div></header><main class="w">{body}</main>
<footer><div class="w"><div class="links" style="margin-bottom:14px">{HUBLINKS}</div><a href="{PREFIX}/about/">About</a> · <a href="{PREFIX}/privacy/">Privacy</a> · © {datetime.date.today().year} {esc(cfg['site_name'])}</div></footer></body></html>"""

written = []
def write(path, content):
    fp = os.path.join(OUT, path.strip("/"), "index.html") if not path.endswith((".xml", ".txt", ".html")) else os.path.join(OUT, path.strip("/"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)

def converter_js(cat_units, fi, ti):
    data = json.dumps([[u[0], u[2], u[3], u[4]] for u in cat_units])
    return f"""<script>(function(){{var U={data};var f=document.getElementById('f'),t=document.getElementById('t'),v=document.getElementById('v'),r=document.getElementById('r');
function fm(x){{if(x===0)return'0';var a=Math.abs(x);if(a<1e-5||a>=1e15)return x.toExponential(4);var d=Math.max(0,5-Math.floor(Math.log10(a)));return Number(x.toFixed(d)).toLocaleString('en-US',{{maximumFractionDigits:d}})}}
function go(){{var n=parseFloat(v.value);if(isNaN(n)){{r.textContent='';return}}var a=U[f.value],b=U[t.value];var o=(n*a[2]+a[3]-b[3])/b[2];r.textContent=fm(n)+' '+a[1]+' = '+fm(o)+' '+b[1]}}
[f,t,v].forEach(function(e){{e.addEventListener('input',go)}});document.getElementById('sw').onclick=function(){{var x=f.value;f.value=t.value;t.value=x;go()}};go()}})();</script>"""

def converter_box(cat_units, fi, ti, default="1"):
    opts = lambda sel: "".join(f'<option value="{i}"{" selected" if i==sel else ""}>{esc(cap(u[1]))} ({esc(u[2])})</option>' for i, u in enumerate(cat_units))
    return (f'<div class="box"><div class="row"><input id="v" type="number" step="any" value="{default}" aria-label="Value">'
            f'<select id="f" aria-label="From">{opts(fi)}</select><button id="sw" type="button" title="Swap" style="padding:10px 14px;border-radius:8px;border:1px solid var(--bd);background:var(--bg);color:var(--fg);cursor:pointer">⇄</button>'
            f'<select id="t" aria-label="To">{opts(ti)}</select></div><div class="res" id="r"></div></div>')

urls = []
shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)
all_pairs = {}
for ck, (cname, us) in CATS.items():
    all_pairs[ck] = []
    for i, f in enumerate(us):
        for j, t in enumerate(us):
            if i != j: all_pairs[ck].append((i, j))

popular = []
for ck, (cname, us) in CATS.items():
    for (i, j) in all_pairs[ck]:
        f, t = us[i], us[j]
        sf, st = sl(f), sl(t)
        path = f"/{sf}-to-{st}/"
        one = conv(1, f, t); inv = conv(1, t, f)
        mult = f[3] / t[3]; off = (f[4] - t[4]) / t[3]
        if off == 0:
            formula = f"To convert {f[1]} to {t[1]}, multiply the value in {f[1]} by {fmt(mult)}."
        else:
            formula = f"Formula: {t[2]} = {f[2]} × {fmt(mult)} {'+' if off>=0 else '−'} {fmt(abs(off))}."
        vals = [0.1, 0.5, 1, 2, 5, 10, 20, 25, 50, 100, 250, 500, 1000]
        rows = "".join(f"<tr><td>{fmt(v)} {esc(f[2])}</td><td>{fmt(conv(v,f,t))} {esc(t[2])}</td></tr>" for v in vals)
        rows2 = "".join(f"<tr><td>{fmt(v)} {esc(t[2])}</td><td>{fmt(conv(v,t,f))} {esc(f[2])}</td></tr>" for v in [1,2,5,10,25,50,100])
        related = "".join(f'<a href="{PREFIX}/{sf}-to-{sl(us[k])}/">{esc(f[1])} to {esc(us[k][1])}</a>' for k in range(len(us)) if k not in (i,) and k != j)[:6000]
        related_in = "".join(f'<a href="{PREFIX}/{sl(us[k])}-to-{st}/">{esc(us[k][1])} to {esc(t[1])}</a>' for k in range(len(us)) if k not in (i, j))
        aff = cfg["affiliate_links"].get(ck, {})
        aff_html = f'<p><a class="aff" rel="sponsored nofollow" href="{esc(aff["url"])}">{esc(aff["text"])}</a></p>' if aff.get("url") else ""
        title = f"{cap(f[1])} to {t[1]} ({f[2]} to {t[2]}) Converter & Chart"
        desc = f"Convert {f[1]} to {t[1]} instantly. 1 {f[2]} = {fmt(one)} {t[2]}. Free calculator, formula and conversion table."
        faq_q = [(f"How many {t[1]} are in one {f[0]}?", f"There are {fmt(one)} {t[1] if one!=1 else t[0]} in one {f[0]}."),
                 (f"How many {f[1]} are in one {t[0]}?", f"There are {fmt(inv)} {f[1] if inv!=1 else f[0]} in one {t[0]}."),
                 (f"How do I convert {f[1]} to {t[1]}?", formula)]
        ld = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
              {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq_q]}) + "</script>"
        faq = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q,a in faq_q)
        body = (f'<h1>{esc(cap(f[1]))} to {esc(t[1])} Converter</h1>'
                f'<p>1 {esc(f[0])} = <strong>{fmt(one)} {esc(t[1] if one!=1 else t[0])}</strong>. Type any value below to convert {esc(f[1])} ({esc(f[2])}) to {esc(t[1])} ({esc(t[2])}).</p>'
                + converter_box(us, i, j) + ad() + aff_html +
                f'<h2>How to convert {esc(f[1])} to {esc(t[1])}</h2><p>{esc(formula)}</p>'
                f'<h2>{esc(f[2])} to {esc(t[2])} conversion chart</h2><table><tr><th>{esc(cap(f[1]))}</th><th>{esc(cap(t[1]))}</th></tr>{rows}</table>'
                f'<h2>{esc(cap(t[1]))} to {esc(f[1])}</h2><table><tr><th>{esc(cap(t[1]))}</th><th>{esc(cap(f[1]))}</th></tr>{rows2}</table>'
                f'<p><a href="{PREFIX}/{st}-to-{sf}/">Convert {esc(t[1])} to {esc(f[1])} instead →</a></p>'
                + ad() + f'<h2>FAQ</h2>{faq}<h2>More {esc(CATS[ck][0].lower())} conversions</h2><div class="links">{related}{related_in}</div>'
                f'<p><a href="{PREFIX}/{ck}/">All {esc(CATS[ck][0].lower())} converters</a></p>' + converter_js(us, i, j))
        write(path, page(title, desc, path, body, ld=ld)); urls.append(path)
        if i < 3 and j < 4: popular.append((f"{cap(f[1])} to {t[1]}", path))
    # category page
    path = f"/{ck}/"
    links = "".join(f'<a href="{PREFIX}/{sl(us[i])}-to-{sl(us[j])}/">{esc(us[i][1])} to {esc(us[j][1])}</a>' for i, j in all_pairs[ck])
    body = f"<h1>{esc(cname)} Converters</h1><p>Free {esc(cname.lower())} unit converters. Pick a conversion:</p>" + converter_box(us, 0, 1) + ad() + f'<div class="links">{links}</div>' + converter_js(us, 0, 1)
    write(path, page(f"{cname} Converters – All Units", f"Free {cname.lower()} unit converters.", path, body)); urls.append(path)


# ---------------- Cooking conversions (high-volume queries) ----------------
ING = [("all-purpose flour",125),("bread flour",127),("whole wheat flour",120),("granulated sugar",200),("brown sugar",213),
 ("powdered sugar",120),("butter",227),("honey",340),("white rice",185),("rolled oats",90),("cocoa powder",85),("milk",245),
 ("water",237),("vegetable oil",218),("olive oil",216),("table salt",288),("baking powder",192),("baking soda",230),
 ("cornstarch",128),("cornmeal",157),("peanut butter",258),("greek yogurt",245),("cream cheese",232),("chocolate chips",170),
 ("shredded cheddar",113),("grated parmesan",100),("almond flour",96),("heavy cream",238),("maple syrup",322),("breadcrumbs",108)]
FR = {0.25:"¼",1/3:"⅓",0.5:"½",2/3:"⅔",0.75:"¾"}
def lab(v):
    for k, t in FR.items():
        if abs(v-k) < 1e-6: return t
    return fmt(v)
COOK = [  # (from word, from sym, to word, to sym, fn(gpc), sample values)
 ("cups","cup","grams","g",lambda g: g,[0.25,1/3,0.5,2/3,0.75,1,1.5,2,3,4]),
 ("tablespoons","tbsp","grams","g",lambda g: g/16,[1,2,3,4,5,6,8,10]),
 ("teaspoons","tsp","grams","g",lambda g: g/48,[0.25,0.5,1,2,3,4]),
 ("grams","g","cups","cup",lambda g: 1/g,[10,25,50,100,125,150,200,250,300,500]),
 ("grams","g","tablespoons","tbsp",lambda g: 16/g,[5,10,15,20,25,30,50,100]),
 ("cups","cup","ounces","oz",lambda g: g/28.349523125,[0.25,0.5,1,1.5,2,3,4]),
]
def islug(n): return n.replace(" ","-")
cook_paths = {}
for name, gpc in ING:
    for fw, fs, tw, ts, fn, vals in COOK:
        k = fn(gpc); path = f"/{fw}-of-{islug(name)}-to-{tw}/"
        cook_paths.setdefault(name, []).append((f"{cap(fw)} of {name} to {tw}", path))
for name, gpc in ING:
    for fw, fs, tw, ts, fn, vals in COOK:
        k = fn(gpc); path = f"/{fw}-of-{islug(name)}-to-{tw}/"
        title = f"{cap(fw)} of {cap(name)} to {cap(tw)} Converter ({fs} to {ts})"
        one = k
        desc = f"Convert {fw} of {name} to {tw}. 1 {fs} of {name} = {fmt(one)} {ts}. Free calculator and chart."
        rows = "".join(f"<tr><td>{lab(v)} {esc(fs)}</td><td>{fmt(v*k)} {esc(ts)}</td></tr>" for v in vals)
        same = "".join(f'<a href="{PREFIX}/{fw}-of-{islug(n)}-to-{tw}/">{esc(n)}</a>' for n, _ in ING if n != name)
        other = "".join(f'<a href="{PREFIX}{p}">{esc(t)}</a>' for t, p in cook_paths[name] if p != path)
        faq_q = [(f"How many {tw} is 1 {fs} of {name}?", f"One {fs} of {name} is about {fmt(one)} {ts} (standard US measuring {fs}, spooned and leveled)."),
                 (f"Why does {name} vary in weight?", "Density depends on how the ingredient is packed, sifted or scooped, so weights are averages. For baking accuracy, weigh ingredients on a kitchen scale.")]
        ld = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq_q]}) + "</script>"
        body = (f"<h1>{esc(cap(fw))} of {esc(name)} to {esc(tw)}</h1><p>1 {esc(fs)} of {esc(name)} ≈ <strong>{fmt(one)} {esc(ts)}</strong>. Enter an amount:</p>"
                f'<div class="box"><div class="row"><input id="v" type="number" step="any" value="1" aria-label="Amount"><span>{esc(fs)} of {esc(name)} =</span></div><div class="res" id="r"></div></div>'
                + ad() + f"<h2>{esc(cap(fw))} of {esc(name)} to {esc(tw)} chart</h2><table><tr><th>{esc(cap(fw))}</th><th>{esc(cap(tw))}</th></tr>{rows}</table>"
                + f"<p>Values are averages for {esc(name)} using US measuring cups. Packing and humidity change real weights, so use a scale for precision baking.</p>"
                + ad() + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q,a in faq_q)
                + f'<h2>Same conversion, other ingredients</h2><div class="links">{same}</div><h2>More for {esc(name)}</h2><div class="links">{other}</div><p><a href="{PREFIX}/cooking/">All cooking conversions</a></p>'
                + f"<script>(function(){{var v=document.getElementById('v'),r=document.getElementById('r'),k={k!r};function go(){{var n=parseFloat(v.value);if(isNaN(n)){{r.textContent='';return}}var o=n*k,d=Math.max(0,5-Math.floor(Math.log10(Math.abs(o)||1)));r.textContent=n+' {fs} = '+Number(o.toFixed(d)).toLocaleString('en-US',{{maximumFractionDigits:d}})+' {ts}'}}v.addEventListener('input',go);go()}})();</script>")
        write(path, page(title, desc, path, body, ld=ld)); urls.append(path)
        if fw == "cups" and tw == "grams": popular.append((f"Cups of {name} to grams", path))
hub = "".join(f"<h2>{esc(cap(n))}</h2><div class='links'>" + "".join(f'<a href="{PREFIX}{p}">{esc(t)}</a>' for t, p in cook_paths[n]) + "</div>" for n, _ in ING)
write("/cooking/", page("Cooking Conversions – Cups, Tablespoons, Grams", "Convert cups, tablespoons and teaspoons of common baking ingredients to grams and ounces.", "/cooking/", "<h1>Cooking & Baking Conversions</h1><p>Pick an ingredient to convert cups, tablespoons and teaspoons to grams, and back.</p>" + ad() + hub)); urls.append("/cooking/")
CATS_EXTRA = '<a href="' + PREFIX + '/cooking/">Cooking</a><a href="' + PREFIX + '/image-tools/">Image tools</a>'

# ---------------- Image tools (100% client-side, canvas based) ----------------
IMGF = {"png":("PNG","image/png",".png,image/png","lossless format that supports transparency; best for graphics, screenshots and logos"),
 "jpg":("JPG","image/jpeg",".jpg,.jpeg,image/jpeg","the most compatible photo format; small files, no transparency"),
 "webp":("WebP","image/webp",".webp,image/webp","a modern format that makes smaller files than PNG or JPG at similar quality"),
 "gif":("GIF","",".gif,image/gif","a 256-color format often used for simple animations (only the first frame is converted)"),
 "bmp":("BMP","",".bmp,image/bmp","an old uncompressed format that creates very large files"),
 "svg":("SVG","",".svg,image/svg+xml","a vector format that scales to any size without losing sharpness"),
 "avif":("AVIF","",".avif,image/avif","a newer high-efficiency format; support depends on your browser")}
TARGETS = ["png","jpg","webp"]
IMG_JS = r"""<script>(function(){var OUT='__MIME__',EXT='__EXT__',FIX=__FIX__;var fi=document.getElementById('fi'),res=document.getElementById('imres'),q=document.getElementById('q'),wd=document.getElementById('wd'),of=document.getElementById('of');
function kb(n){return n>1048576?(n/1048576).toFixed(2)+' MB':Math.round(n/1024)+' KB'}
function conv(file,mime,ext){return new Promise(function(ok,no){var u=URL.createObjectURL(file),im=new Image();im.onload=function(){var w=im.naturalWidth||1024,h=im.naturalHeight||768;var mw=wd?parseInt(wd.value,10):0;if(mw&&mw>0&&(__RESIZE__||w>mw)){h=Math.round(h*mw/w);w=mw}
var c=document.createElement('canvas');c.width=w;c.height=h;var x=c.getContext('2d');if(mime==='image/jpeg'){x.fillStyle='#fff';x.fillRect(0,0,w,h)}x.drawImage(im,0,0,w,h);
c.toBlob(function(b){URL.revokeObjectURL(u);b?ok(b):no()},mime,q?parseFloat(q.value):0.92)};im.onerror=function(){no()};im.src=u})}
function run(files){res.innerHTML='';Array.prototype.forEach.call(files,function(f){var row=document.createElement('div');row.className='box';row.textContent=f.name+' …';res.appendChild(row);
var mime=OUT,ext=EXT;if(of){mime=of.value;ext=of.options[of.selectedIndex].getAttribute('data-ext')}
conv(f,mime,ext).then(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download=f.name.replace(/\.[^.]+$/,'')+'.'+ext;a.textContent='Download '+a.download;row.textContent=f.name+' ('+kb(f.size)+') → '+kb(b.size)+'  ';row.appendChild(a)},function(){row.textContent=f.name+': your browser could not read or convert this file.'})})}
fi.addEventListener('change',function(){run(fi.files)});
['dragover','drop'].forEach(function(e){document.body.addEventListener(e,function(ev){ev.preventDefault();if(e==='drop'&&ev.dataTransfer.files.length)run(ev.dataTransfer.files)})});
if(q){var o=document.getElementById('qv');q.addEventListener('input',function(){o.textContent=Math.round(q.value*100)+'%'})}})();</script>"""
def img_page(path, title, h1, intro, mime, ext, accept, opts_html, resize, extra, faq_q, related):
    js = IMG_JS.replace("__MIME__", mime).replace("__EXT__", ext).replace("__FIX__", "0").replace("__RESIZE__", "true" if resize else "false")
    ld = '<script type="application/ld+json">' + json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq_q]}) + "</script>"
    body = (f"<h1>{esc(h1)}</h1><p>{esc(intro)}</p>"
            f'<div class="box"><p><input id="fi" type="file" accept="{esc(accept)}" multiple aria-label="Choose images"></p>{opts_html}<p style="color:var(--mut);margin:0">Or drop files anywhere on this page. Files never leave your device.</p></div>'
            f'<div id="imres"></div>' + ad() + extra + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq_q)
            + f'<h2>More image tools</h2><div class="links">{related}</div>' + js)
    write(path, page(title, intro, path, body, ld=ld)); urls.append(path)

img_links = []
for sk, (sn, _, sacc, sblurb) in IMGF.items():
    for tk in TARGETS:
        if sk == tk: continue
        tn, tmime, _, tblurb = IMGF[tk]
        img_links.append((f"{sn} to {tn}", f"/{sk}-to-{tk}/"))
img_links += [("Image Compressor", "/image-compressor/"), ("Image Resizer", "/image-resizer/")]
rel = "".join(f'<a href="{PREFIX}{p}">{esc(t)}</a>' for t, p in img_links)
for sk, (sn, _, sacc, sblurb) in IMGF.items():
    for tk in TARGETS:
        if sk == tk: continue
        tn, tmime, _, tblurb = IMGF[tk]
        qopt = (f'<p><label>Quality <input id="q" type="range" min="0.3" max="1" step="0.01" value="0.92"> <span id="qv">92%</span></label></p>' if tk != "png" else "")
        extra = (f"<h2>How to convert {esc(sn)} to {esc(tn)}</h2><ol><li>Click the file picker (or drop your {esc(sn)} files on the page).</li><li>The conversion happens instantly in your browser.</li><li>Click the download link for each {esc(tn)} file.</li></ol>"
                 f"<h2>{esc(sn)} vs {esc(tn)}</h2><p><strong>{esc(sn)}</strong> is {esc(sblurb)}. <strong>{esc(tn)}</strong> is {esc(tblurb)}.</p>")
        faq = [(f"Is this {sn} to {tn} converter free?", "Yes. It is free, has no file limits and needs no sign-up."),
               ("Are my images uploaded anywhere?", "No. The conversion runs entirely inside your browser, so your files never leave your device.")]
        if tk == "jpg": faq.append(("What happens to transparency?", "JPG has no transparency, so transparent areas are filled with white."))
        if sk == "gif": faq.append(("Does it convert animated GIFs?", "Only the first frame is converted; animation is not preserved."))
        img_page(f"/{sk}-to-{tk}/", f"{sn} to {tn} Converter – Free Online, No Upload", f"{sn} to {tn} Converter",
                 f"Convert {sn} images to {tn} online for free. Private: runs in your browser, nothing is uploaded.", tmime, tk if tk != "jpg" else "jpg", sacc, qopt, False, extra, faq, rel)
fmt_sel = '<option value="image/jpeg" data-ext="jpg">JPG</option><option value="image/webp" data-ext="webp">WebP</option><option value="image/png" data-ext="png">PNG</option>'
img_page("/image-compressor/", "Image Compressor – Reduce Photo File Size Free", "Image Compressor",
         "Shrink JPG, PNG and WebP images in your browser. Private and free; nothing is uploaded.", "image/jpeg", "jpg", "image/*",
         f'<p><label>Output <select id="of">{fmt_sel.replace("<option value=\"image/jpeg\"", "<option selected value=\"image/jpeg\"")}</select></label> <label>Quality <input id="q" type="range" min="0.3" max="1" step="0.01" value="0.7"> <span id="qv">70%</span></label> <label>Max width px <input id="wd" type="number" placeholder="optional" min="16"></label></p>',
         False, "<h2>Tips for smaller files</h2><p>Lower the quality to 60–75% and set a max width (for example 1600 px). Choosing WebP usually gives the smallest file. PNG ignores the quality slider.</p>",
         [("Does compression reduce quality?", "Slightly at lower quality settings; 70–80% is usually visually identical for photos."), ("Are my images uploaded?", "No. Everything happens in your browser.")], rel)
img_page("/image-resizer/", "Image Resizer – Change Photo Dimensions Free", "Image Resizer",
         "Resize images to an exact width while keeping the aspect ratio. Private and free; nothing is uploaded.", "image/jpeg", "jpg", "image/*",
         f'<p><label>Width px <input id="wd" type="number" value="1200" min="16"></label> <label>Output <select id="of">{fmt_sel}</select></label> <label>Quality <input id="q" type="range" min="0.3" max="1" step="0.01" value="0.92"> <span id="qv">92%</span></label></p>',
         True, "<h2>Common sizes</h2><p>Instagram post 1080 px, Full HD 1920 px, email/web 1200 px, thumbnails 300 px.</p>",
         [("Is the aspect ratio kept?", "Yes. Height is calculated automatically from the width you enter."), ("Are my images uploaded?", "No. Everything happens in your browser.")], rel)
write("/image-tools/", page("Free Image Converters & Tools – No Upload", "Convert, compress and resize images privately in your browser.", "/image-tools/",
      "<h1>Image Converters & Tools</h1><p>All tools run in your browser. Your files are never uploaded.</p>" + ad() + f'<div class="links">{rel}</div>')); urls.append("/image-tools/")
for t_, p_ in img_links[:12]: popular.append((t_, p_))

import sys as _sys
_MODS = ("extra_tools.py", "more_text.py", "more_calc.py", "more_currency.py", "more_media.py", "more_data.py", "more_content.py", "more_sourced.py", "more_creative.py", "more_gamedev.py", "more_tutorials.py", "more_vn.py", "more_fnf.py", "more_guides.py", "more_tz.py", "more_tests.py", "more_unicode.py", "more_editors.py", "more_study.py", "more_niche.py")
_SKIP = set(x.strip().lower() for x in cfg.get("skip_modules", []) or [])
_args = _sys.argv[1:]
if "--list" in _args or "-h" in _args or "--help" in _args:
    print("Usage: python3 generate.py [--skip name1,name2] [--list]\nModules (name = file without 'more_' and '.py'): " + ", ".join(m[:-3].replace("more_", "") for m in _MODS if m != "extra_tools.py" and m[:-3].replace("more_", "") not in ("text", "data", "creative")) + "\n(extra_tools, text, data and creative are required by other modules and cannot be skipped.) Also settable as \"skip_modules\": [\"unicode\"] in config.json."); raise SystemExit
for _i, _a in enumerate(_args):
    if _a == "--skip" and _i + 1 < len(_args): _SKIP |= set(x.strip().lower() for x in _args[_i + 1].split(",") if x.strip())
    elif _a.startswith("--skip="): _SKIP |= set(x.strip().lower() for x in _a[7:].split(",") if x.strip())
_CORE = ("text", "data", "creative")
_core_hit = [x for x in _SKIP if x in _CORE]
if _core_hit: raise SystemExit("Cannot skip " + ", ".join(_core_hit) + ": other modules depend on it.")
_bad = [x for x in _SKIP if x + ".py" not in [m.replace("more_", "") for m in _MODS] and "more_" + x + ".py" not in _MODS]
if _bad: raise SystemExit("Unknown module(s) to skip: " + ", ".join(_bad) + ". Run: python3 generate.py --list")
if _SKIP: print("Skipping modules:", ", ".join(sorted(_SKIP)))
for _m in [m for m in _MODS if m == "extra_tools.py" or m[:-3].replace("more_", "") not in _SKIP]:
    if os.path.exists(os.path.join(ROOT, _m)):
        exec(compile(open(os.path.join(ROOT, _m), encoding="utf-8").read(), _m, "exec"), globals())

cats_html = "".join(f'<a href="{PREFIX}/{k}/">{esc(v[0])}</a>' for k, v in CATS.items())
pop = "".join(f'<a href="{PREFIX}{p}">{esc(n)}</a>' for n, p in popular[:30] + [x for x in popular if x[0].startswith('Cups of')][:20])
write("/", page(f"{cfg['site_name']} – Free Unit Converter", "Fast, free unit converters for length, weight, temperature, volume and more.", "/",
    f"<h1>Free Unit Converter</h1><p>Fast, accurate conversions. No sign-up.</p>{converter_box(CATS['length'][1],1,6)}{ad()}<h2>Categories</h2><div class='links'>{cats_html}{CATS_EXTRA}</div><h2>Popular conversions</h2><div class='links'>{pop}</div>"
    + converter_js(CATS['length'][1], 1, 6))); urls.append("/")
write("/about/", page("About", "About this site", "/about/", f"<h1>About</h1><p>{esc(cfg['site_name'])} provides free unit converters. Results use standard conversion factors; check critical values independently. Contact: {esc(cfg['contact_email'])}</p>")); urls.append("/about/")
write("/privacy/", page("Privacy Policy", "Privacy policy", "/privacy/", f"<h1>Privacy Policy</h1><p>This site does not collect personal data directly. Third-party vendors, including Google, may use cookies to serve ads based on prior visits to this or other websites. You can opt out of personalized advertising at <a href='https://www.google.com/settings/ads'>Google Ads Settings</a>. Analytics, if enabled, are cookieless. Contact: {esc(cfg['contact_email'])}</p>")); urls.append("/privacy/")


write("/converters/", page("All Unit Converters – Length, Weight, Temperature & More", "Free unit converters for length, weight, temperature, volume, area, speed, data, time, energy, pressure, angle, power and more.", "/converters/",
      "<h1>All Unit Converters</h1><p>Pick a category:</p>" + ad() + "".join("<h2>%s</h2><div class='links'>%s</div>" % (esc(v[0]), "".join('<a href="%s/%s-to-%s/">%s to %s</a>' % (PREFIX, sl(u[i]), sl(u[j]), esc(u[i][1]), esc(u[j][1])) for i, j in all_pairs[k][:24])) + '<p><a href="%s/%s/">All %s converters →</a></p>' % (PREFIX, k, esc(v[0].lower())) for k, v in CATS.items() for u in [v[1]]))); urls.append("/converters/")
_desc = {"/converters/": "Length, weight, temperature, volume, speed, power and more", "/cooking/": "Cups, tablespoons and grams for 30 baking ingredients", "/currency-converter/": "Live exchange rates for 20 currencies",
         "/image-tools/": "Convert, compress and resize images privately", "/pdf-tools/": "Merge, split, rotate, sign and convert PDFs", "/qr-tools/": "QR code generators and scanner",
         "/gaming-tools/": "Sensitivity converters, FPS, PPI, Minecraft and gaming utilities", "/text-tools/": "Word counter, JSON formatter, hashes, passwords and more", "/calculators/": "Percentage, loan, age, BMI, time zones and timers", "/reference/": "Glossary, HTTP status codes, cheat sheets, screen guides and comparisons", "/time-difference/": "Time difference and best meeting hours between 16 major cities"}
write("/all-tools/", page("All Free Online Tools", "Every free tool on the site: converters, calculators, image, PDF, QR, gaming and developer tools.", "/all-tools/",
      "<h1>All Free Tools</h1><p>Everything runs in your browser. No sign-up, nothing uploaded.</p>" + ad() + "".join("<div class='box'><h2 style='margin-top:0'><a href='%s%s'>%s</a></h2><p style='margin:0'>%s</p></div>" % (PREFIX, p_, esc(n_), esc(_desc.get(p_, ""))) for n_, p_ in HUBS[1:]))); urls.append("/all-tools/")


# ---------- breadcrumbs (visible nav + BreadcrumbList JSON-LD) injected into already-written pages
import re as _re
CR = {}
def _reg(links, hub, hubpath, via=None):
    for l in links:
        p = l[-1] if isinstance(l, tuple) and str(l[-1]).startswith("/") else l[1]
        CR.setdefault(p, (via or []) + [(hub, hubpath)])
_G = globals()
for _name, _hub, _hp, _via in (("TEXT_LINKS", "Text & dev tools", "/text-tools/", None), ("CALC_LINKS", "Calculators", "/calculators/", None), ("IMG_ALL", "Image tools", "/image-tools/", None), ("PDF_ALL", "PDF tools", "/pdf-tools/", None),
                               ("QR_LINKS", "QR tools", "/qr-tools/", None), ("GAME_ALL", "Gaming tools", "/gaming-tools/", None), ("MON_LINKS", "Screen size guides", "/monitor-sizes/", [("Reference", "/reference/")]), ("TV_LINKS", "Screen size guides", "/monitor-sizes/", [("Reference", "/reference/")]),
                               ("NICHE_LINKS", "Niche tools", "/niche-tools/", None), ("RES_LINKS", "Screen resolutions", "/screen-resolutions/", [("Reference", "/reference/")]), ("DL_LINKS", "Download time", "/download-time/", [("Reference", "/reference/")]), ("MUSIC_ALLL", "Music tools", "/music-tools/", None), ("ART_ALL", "Art tools", "/art-tools/", None), ("GDEV_LINKS_T", "Game dev tools", "/game-dev-tools/", None), ("TZ_LINKS", "Time zone converters", "/timezone-converters/", None), ("GT_LINKS_T", "Game & hardware tests", "/game-tests/", None), ("GTA_LINKS", "GTA 6 tools", "/gta-6-tools/", None), ("UNI_LINKS", "Unicode symbols", "/unicode/", None), ("UNI_HUBLINKS", "Unicode symbols", "/unicode/", None), ("ED_LINKS", "Editors & recorders", "/editors/", None), ("STUDY_LINKS", "Study guides", "/study/", None), ("FIN_LINKS", "US tax reference", "/us-tax-reference/", None), ("TRAVEL_LINKS", "City distances", "/distance-between-cities/", None), ("TD_LINKS", "Time difference", "/time-difference/", [("Reference", "/reference/")]),
                               ("CS_LINKS", "Cheat sheets", "/cheat-sheets/", [("Reference", "/reference/")]), ("GL_LINKS", "Glossary", "/glossary/", [("Reference", "/reference/")]), ("HT_LINKS", "HTTP status codes", "/http-status-codes/", [("Reference", "/reference/")]),
                               ("VS_LINKS", "Comparisons", "/compare/", [("Reference", "/reference/")]),
                               ("GODOT_LINKS", "Godot tutorials", "/godot-tutorials/", [("Game tutorials", "/game-tutorials/")]), ("UNITY_LINKS", "Unity tutorials", "/unity-tutorials/", [("Game tutorials", "/game-tutorials/")]), ("RENPY_LINKS", "Ren'Py tutorials", "/renpy-tutorials/", [("Game tutorials", "/game-tutorials/")]), ("FNF_LINKS", "FNF modding", "/fnf-modding/", [("Game tutorials", "/game-tutorials/")]), ("CODENAME_LINKS", "Codename Engine", "/codename-engine/", [("Game tutorials", "/game-tutorials/")]), ("HK_LINKS", "Hollow Knight modding", "/hollow-knight-modding/", [("Game tutorials", "/game-tutorials/")]), ("SILK_LINKS", "Silksong modding", "/silksong-modding/", [("Game tutorials", "/game-tutorials/")]), ("MC_LINKS", "Minecraft modding", "/minecraft-modding/", [("Game tutorials", "/game-tutorials/")]), ("GUIDES_LINKS", "How-to guides", "/guides/", [])):
    if _name in _G: _reg(_G[_name], _hub, _hp, _via)
for _f, _t, _p in _G.get("cur_links", []): CR.setdefault(_p, [("Currency converter", "/currency-converter/")])
for _n, _l in _G.get("cook_paths", {}).items():
    for _lab, _p in _l: CR.setdefault(_p, [("Cooking conversions", "/cooking/")])
for _ck, (_cn, _us) in CATS.items():
    for _i, _j in all_pairs[_ck]: CR.setdefault("/%s-to-%s/" % (sl(_us[_i]), sl(_us[_j])), [("Converters", "/converters/"), (_cn, "/%s/" % _ck)])
    CR.setdefault("/%s/" % _ck, [("Converters", "/converters/")])
for _p in ("/glossary/", "/http-status-codes/", "/compare/", "/cheat-sheets/", "/monitor-sizes/", "/screen-resolutions/", "/download-time/", "/time-difference/"): CR.setdefault(_p, [("Reference", "/reference/")])
for _p in ("/godot-tutorials/", "/unity-tutorials/", "/unity-vs-godot/", "/game-mechanics/", "/renpy-tutorials/", "/fnf-modding/", "/codename-engine/", "/hollow-knight-modding/", "/silksong-modding/", "/minecraft-modding/", "/guides/", "/visual-novel-tutorials/", "/visual-novel-script-converter/", "/psych-to-vslice-character-converter/", "/psych-to-vslice-chart-converter/", "/psych-to-vslice-week-converter/"): CR.setdefault(_p, [("Game tutorials", "/game-tutorials/")])
exec(compile(open(os.path.join(ROOT, "prune.py"), encoding="utf-8").read(), "prune.py", "exec"), globals())
for _p in ("/game-tutorials/", "/niche-tools/", "/study/", "/game-tests/", "/gta-6-tools/", "/unicode/", "/editors/", "/timezone-converters/", "/music-tools/", "/art-tools/", "/game-dev-tools/", "/us-tax-reference/", "/distance-between-cities/", "/qr-tools/", "/pdf-tools/", "/image-tools/", "/text-tools/", "/calculators/", "/gaming-tools/", "/cooking/", "/currency-converter/", "/reference/", "/converters/"): CR.setdefault(_p, [("All tools", "/all-tools/")])
_nb = 0
for _p, _trail in CR.items():
    _fp = os.path.join(OUT, _p.strip("/"), "index.html")
    if not os.path.exists(_fp): continue
    _h = open(_fp, encoding="utf-8").read()
    _m = _re.search(r"<h1>(.*?)</h1>", _h, _re.S)
    if not _m or "BreadcrumbList" in _h: continue
    _name = _re.sub(r"<[^>]+>", "", _m.group(1))
    _tr = [("Home", "/")] + _trail + [(html.unescape(_name), _p)]
    _nav = '<nav aria-label="Breadcrumb" style="font-size:14px;color:var(--mut);margin:14px 0 0">' + " › ".join(('<a href="%s%s">%s</a>' % (PREFIX, u, esc(n)) if i < len(_tr) - 1 else esc(n)) for i, (n, u) in enumerate(_tr)) + "</nav>"
    _ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(_tr)]}) + "</script>"
    _h = _h.replace('<main class="w">', '<main class="w">' + _nav, 1).replace("</head>", _ld + "</head>", 1)
    open(_fp, "w", encoding="utf-8").write(_h); _nb += 1
print("breadcrumbs added to", _nb, "pages")

exec(compile(open(os.path.join(ROOT, "polish.py"), encoding="utf-8").read(), "polish.py", "exec"), globals())
today = datetime.date.today().isoformat()
_NS = '<?xml version="1.0" encoding="UTF-8"?>'
_parts = [urls[i:i + 1000] for i in range(0, len(urls), 1000)] or [[]]
for _i, _chunk in enumerate(_parts, 1):
    write("/sitemap-%d.xml" % _i, _NS + '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
          "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{today}</lastmod></url>" for u in _chunk) + "</urlset>")
write("/sitemap.xml", _NS + '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
      "".join(f"<sitemap><loc>{BASE}/sitemap-{i}.xml</loc><lastmod>{today}</lastmod></sitemap>" for i in range(1, len(_parts) + 1)) + "</sitemapindex>")
write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")

if cfg["adsense_client"]:
    write("/ads.txt", f"google.com, {cfg['adsense_client'].replace('ca-','')}, DIRECT, f08c47fec0942fa0\n")
open(os.path.join(OUT, ".nojekyll"), "w").close()
import hashlib
KEY = hashlib.sha256(BASE.encode()).hexdigest()[:32]
open(os.path.join(OUT, KEY + ".txt"), "w").write(KEY)
open(os.path.join(OUT, "indexnow.json"), "w").write(json.dumps({"host": urlparse(BASE).netloc, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": [BASE + u for u in urls]}))
open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(page("Page not found", "Not found", "/404.html", f"<h1>Page not found</h1><p><a href='{PREFIX}/'>Go to the converter home page</a></p>"))
polish_file(os.path.join(OUT, "404.html"))
print(f"Generated {len(urls)} pages in {OUT}")
