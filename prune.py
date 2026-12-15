# Remove thin, low-demand programmatic pages. Runs inside generate.py before breadcrumbs, search index and sitemaps,
# so pruned pages vanish from the output, the sitemap, the search box and every internal link.
# To protect pages that already get impressions, list their paths (one per line, like /meters-to-miles/) in keep_urls.txt.
import re as _pr, shutil as _psh
_TOP_CITIES = {"new-york", "london", "tokyo", "paris", "los-angeles", "dubai", "singapore", "sydney", "hong-kong", "toronto", "berlin", "mumbai"}
_CUR = {"usd","eur","gbp","inr","jpy","cny","try","zar","sar","qar","pkr","ngn","mxn","kwd","egp","aud","cad","chf","brl","aed","sgd","krw","php","idr","thb","vnd","bdt","myr"}
_CUR_KEEP = {"usd", "eur", "gbp", "inr"}
_OBSCURE = {"arcminutes","arcseconds","gradians","turns","dynes","slug","kilograms-force","pounds-force","kilonewtons","btu-per-hour","btus","mebibytes","kibibytes","gibibytes",
            "revolutions-per-minute","micrometers","us-tons","metric-horsepower","mmhg","megawatts","watt-hours","kilograms-force","gigabytes-per-second","kilobytes-per-second","megabytes-per-second"}
_keep = set()
_kp = os.path.join(ROOT, "keep_urls.txt")
if os.path.exists(_kp):
    for _l in open(_kp, encoding="utf-8"):
        _l = _l.split("#")[0].strip()
        if _l.startswith("http"): _l = _pr.sub(r"^https?://[^/]+", "", _l)
        if _l: _keep.add(_l if _l.endswith("/") else _l + "/")
def _drop(p):
    if p in _keep: return False
    m = _pr.fullmatch(r"/distance-(.+)-to-(.+)/", p)
    if m: return not (m.group(1) in _TOP_CITIES and m.group(2) in _TOP_CITIES)
    m = _pr.fullmatch(r"/(.+)-to-(.+)-time-difference/", p)
    if m: return not (m.group(1) in _TOP_CITIES and m.group(2) in _TOP_CITIES)
    m = _pr.fullmatch(r"/([a-z]{3})-to-([a-z]{3})/", p)
    if m and m.group(1) in _CUR and m.group(2) in _CUR: return not (m.group(1) in _CUR_KEEP or m.group(2) in _CUR_KEEP)
    m = _pr.fullmatch(r"/([a-z0-9-]+)-to-([a-z0-9-]+)/", p)
    if m and (m.group(1) in _OBSCURE or m.group(2) in _OBSCURE): return True
    return False
_gone = {p for p in urls if _drop(p)}
if _gone:
    for _p in _gone:
        _psh.rmtree(os.path.join(OUT, _p.strip("/")), ignore_errors=True)
    urls[:] = [u for u in urls if u not in _gone]
    _anc = _pr.compile(r'<a\b([^>]*?)href="([^"]+)"([^>]*)>(.*?)</a>', _pr.S)
    def _strip(m):
        h = m.group(2)
        if PREFIX and h.startswith(PREFIX): h = h[len(PREFIX):]
        return "" if h in _gone else m.group(0)
    _n = 0
    for _dp, _dn, _fn in os.walk(OUT):
        for _f in _fn:
            if not _f.endswith(".html"): continue
            _fp = os.path.join(_dp, _f); _h = open(_fp, encoding="utf-8").read()
            if "-to-" not in _h: continue
            _h2 = _anc.sub(_strip, _h)
            if _h2 != _h: open(_fp, "w", encoding="utf-8").write(_h2); _n += 1
    print("pruned", len(_gone), "thin pages; cleaned links in", _n, "files")
