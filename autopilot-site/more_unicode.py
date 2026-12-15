# Loaded by generate.py. Unicode symbol reference pages computed from Python's unicodedata (Unicode %s).
import unicodedata as _ud, html as _html, html.entities as _he, re as _re2
UBLOCKS = [("Latin-1 Symbols", "latin-1-symbols", [(0xA1, 0xBF), (0xD7, 0xD7), (0xF7, 0xF7)]), ("General Punctuation", "punctuation", [(0x2010, 0x205E)]), ("Currency Symbols", "currency", [(0x20A0, 0x20C0)]),
           ("Letterlike Symbols", "letterlike", [(0x2100, 0x214F)]), ("Arrows", "arrows", [(0x2190, 0x21FF)]), ("Mathematical Operators", "math", [(0x2200, 0x22FF)]), ("Enclosed Alphanumerics", "enclosed", [(0x2460, 0x24FF)]),
           ("Box Drawing", "box-drawing", [(0x2500, 0x257F)]), ("Geometric Shapes", "shapes", [(0x25A0, 0x25FF)]), ("Miscellaneous Symbols", "misc-symbols", [(0x2600, 0x26FF)]), ("Dingbats", "dingbats", [(0x2700, 0x27BF)]),
           ("Greek Letters", "greek", [(0x391, 0x3C9)]), ("Emoticons (Smileys)", "emoticons", [(0x1F600, 0x1F64F)]), ("Transport & Map Symbols", "transport", [(0x1F680, 0x1F6FF)])]
_CAT = {"Sm": "Math symbol", "Sc": "Currency symbol", "So": "Other symbol", "Sk": "Modifier symbol", "Po": "Other punctuation", "Pd": "Dash punctuation", "Ps": "Opening punctuation", "Pe": "Closing punctuation", "Pi": "Initial quote",
        "Pf": "Final quote", "Pc": "Connector punctuation", "Lu": "Uppercase letter", "Ll": "Lowercase letter", "Lo": "Other letter", "Lm": "Modifier letter", "Nd": "Decimal number", "No": "Other number", "Nl": "Letter number",
        "Zs": "Space separator", "Mn": "Nonspacing mark", "Cf": "Format character"}
_REV = {}
for _k, _v in _he.html5.items():
    if len(_v) == 1 and _k.endswith(";"):
        o = ord(_v)
        if o not in _REV or len(_k) < len(_REV[o]): _REV[o] = _k
def _uslug(n): return _re2.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")
def _tcase(n): return " ".join(w.capitalize() for w in n.split())
UNI = []  # (cp, block_slug, name)
for _bn, _bs, _rs in UBLOCKS:
    for a, b in _rs:
        for cp in range(a, b + 1):
            ch = chr(cp); nm = _ud.name(ch, "")
            if nm and _ud.category(ch) not in ("Cn", "Cc", "Cs", "Co"): UNI.append((cp, _bs, nm))
UNI_PATH = {cp: "/unicode/%04x-%s/" % (cp, _uslug(nm)) for cp, _, nm in UNI}
UNI_BY_BLOCK = {}
for cp, bs, nm in UNI: UNI_BY_BLOCK.setdefault(bs, []).append(cp)
UNI_LINKS = [("%s %s" % (chr(cp), _tcase(nm)), UNI_PATH[cp]) for cp, bs, nm in UNI]
UNI_HUBLINKS = [("%s Symbols" % bn, "/unicode/%s/" % bs) for bn, bs, _ in UBLOCKS]
UNI_REL = _rel(UNI_HUBLINKS[:6] + [("All Unicode symbols", "/unicode/")])
_BN = {bs: bn for bn, bs, _ in UBLOCKS}
_CP = r"""<script>(function(){var b=document.querySelectorAll('[data-copy]');b.forEach(function(x){x.addEventListener('click',function(){var t=x.getAttribute('data-copy');function ok(){x.textContent='Copied ✓';setTimeout(function(){x.textContent=x.getAttribute('data-l')},1500)}if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,function(){fb()});else fb();function fb(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(e){}a.remove()}})})})();</script>"""
for cp, bs, nm in UNI:
    ch = chr(cp); tn = _tcase(nm); hx = "%04X" % cp; cat = _CAT.get(_ud.category(ch), _ud.category(ch))
    ent = _REV.get(cp); u8 = ch.encode("utf-8"); u16 = ch.encode("utf-16-be")
    esc_js = "\\u%s" % hx if cp <= 0xFFFF else "\\u{%X}" % cp
    pyesc = "\\u%s" % hx if cp <= 0xFFFF else "\\U%08X" % cp
    rows = [("Character", esc(ch)), ("Name", esc(tn)), ("Unicode code point", "U+" + hx), ("Block", esc(_BN[bs])), ("Category", esc(cat)), ("HTML (decimal)", "<code>%s</code>" % esc("&#%d;" % cp)), ("HTML (hex)", "<code>%s</code>" % esc("&#x%s;" % hx))]
    if ent: rows.append(("HTML named entity", "<code>%s</code>" % esc("&" + ent)))
    rows += [("CSS", "<code>\\%s</code>" % hx), ("JavaScript / JSON", "<code>%s</code>" % esc(esc_js)), ("Python", "<code>%s</code>" % esc(pyesc)), ("UTF-8 (hex)", " ".join("%02X" % x for x in u8)), ("UTF-16 (hex)", " ".join("%02X%02X" % (u16[i], u16[i + 1]) for i in range(0, len(u16), 2))),
             ("URL encoded", "<code>%s</code>" % "".join("%%%02X" % x for x in u8))]
    ids = UNI_BY_BLOCK[bs]; i = ids.index(cp); nb = ids[max(0, i - 6): i] + ids[i + 1: i + 7]
    nbh = "".join('<a href="%s%s" title="%s" style="font-size:26px;min-width:44px;text-align:center">%s</a>' % (PREFIX, UNI_PATH[c], esc(_tcase(_ud.name(chr(c)))), esc(chr(c))) for c in nb)
    inner = ("<div class='box' style='text-align:center'><div style='font-size:110px;line-height:1.2' aria-label='%s'>%s</div><div class='row' style='justify-content:center'><button type='button' data-copy='%s' data-l='Copy symbol' %s>Copy symbol</button>"
             "<button type='button' data-copy='%s' data-l='Copy HTML code' %s>Copy HTML code</button><button type='button' data-copy='U+%s' data-l='Copy U+%s' %s>Copy U+%s</button></div></div>" % (esc(tn), esc(ch), esc(ch), BTN, esc("&#%d;" % cp), BTN, hx, hx, BTN, hx) +
             ad() + "<h2>Technical details</h2>" + tbl(["Property", "Value"], rows) + "<h2>Nearby symbols in %s</h2><div class='links'>%s</div>" % (esc(_BN[bs]), nbh) +
             "<p><a href='%s/unicode/%s/'>All %s →</a> · <a href='%s/unicode/'>All Unicode symbols →</a></p>" % (PREFIX, bs, esc(_BN[bs]), PREFIX) +
             "<p class='note'>Data computed from the Unicode character database bundled with Python. How a symbol looks depends on the font on your device.</p>")
    faq = [("What is the HTML code for %s?" % ch, "Use &#%d; (decimal) or &#x%s; (hex)%s." % (cp, hx, (" or the named entity &" + ent) if ent else "")), ("What is the Unicode code point of %s?" % ch, "U+%s, named %s." % (hx, tn))]
    tool_shell(UNI_PATH[cp], "%s %s Symbol – Copy & Paste (Unicode U+%s)" % (ch, tn, hx), "%s %s (U+%s)" % (ch, tn, hx), "Copy and paste the %s symbol, with its Unicode code point, HTML entity and escape codes." % tn, inner, _CP, rel=UNI_REL, faq=faq)
for bn, bs, _ in UBLOCKS:
    ids = UNI_BY_BLOCK.get(bs, [])
    grid = "".join('<a href="%s%s" title="%s" style="font-size:28px;min-width:48px;min-height:48px;display:inline-flex;align-items:center;justify-content:center">%s</a>' % (PREFIX, UNI_PATH[c], esc(_tcase(_ud.name(chr(c)))), esc(chr(c))) for c in ids)
    dpage("/unicode/%s/" % bs, "%s – Copy & Paste Symbols List (%d Characters)" % (bn, len(ids)), "%s: Copy & Paste" % bn, "All %d %s symbols with names, Unicode code points and HTML codes. Click a symbol to copy it." % (len(ids), bn.lower()),
          "<p>Click any symbol for its page with a copy button and code values.</p><div class='links'>%s</div>" % grid + ad(), rel=UNI_REL)
dpage("/unicode/", "Unicode Symbols – Copy & Paste Special Characters, Arrows, Math, Currency", "Unicode Symbols: Copy & Paste", "%d symbols with Unicode code points, HTML entities and escape codes." % len(UNI),
      "<p>Find a symbol, copy it, and get its HTML, CSS and JavaScript codes.</p>" + "".join("<div class='box'><h2 style='margin-top:0'><a href='%s/unicode/%s/'>%s</a> <small>(%d)</small></h2><div class='links'>%s</div></div>" % (
          PREFIX, bs, esc(bn), len(UNI_BY_BLOCK.get(bs, [])), "".join('<a href="%s%s" style="font-size:24px;min-width:44px;text-align:center">%s</a>' % (PREFIX, UNI_PATH[c], esc(chr(c))) for c in UNI_BY_BLOCK.get(bs, [])[:12])) for bn, bs, _ in UBLOCKS) + ad(), rel=UNI_REL)
