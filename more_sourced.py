# Loaded by generate.py. Sourced US tax/payroll pages + computed travel distance pages.
# Every figure below was read from the cited official page on RETRIEVED date. Nothing is estimated unless labelled.
RETRIEVED = "26 November 2026"
SRC_IRS = ("IRS: Tax inflation adjustments for tax year 2026 (incl. One, Big, Beautiful Bill amendments)", "https://www.irs.gov/newsroom/irs-releases-tax-inflation-adjustments-for-tax-year-2026-including-amendments-from-the-one-big-beautiful-bill")
SRC_SSA = ("SSA: Contribution and benefit base", "https://www.ssa.gov/oact/cola/cbb.html")
def srcbox(*srcs, note=""):
    li = "".join('<li><a href="%s" rel="noopener nofollow">%s</a></li>' % (u, esc(t)) for t, u in srcs)
    return ("<div class='box'><h2 style='margin-top:0'>Sources</h2><ul>%s</ul><p>Figures retrieved %s. %s</p>"
            "<p>General information, not tax, legal or financial advice. Rules change and individual situations differ; confirm with the IRS or a qualified professional.</p></div>") % (li, RETRIEVED, note)

BR = {"single": [(0, .10), (12400, .12), (50400, .22), (105700, .24), (201775, .32), (256225, .35), (640600, .37)],
      "mfj": [(0, .10), (24800, .12), (100800, .22), (211400, .24), (403550, .32), (512450, .35), (768700, .37)]}
STD = {"single": 16100, "mfj": 32200, "hoh": 24150}
import json as _json
FIN_LINKS = [("2026 Federal Tax Brackets", "/tax-brackets-2026/"), ("2026 Federal Income Tax Calculator", "/federal-income-tax-calculator-2026/"),
             ("2026 Standard Deduction", "/standard-deduction-2026/"), ("Social Security Wage Base (2024–2026)", "/social-security-wage-base/")]
FIN_REL = _rel(FIN_LINKS)

def _bk(s):
    rows = []
    for i, (lo, r) in enumerate(BR[s]):
        hi = BR[s][i + 1][0] if i + 1 < len(BR[s]) else None
        rows.append(("%d%%" % round(r * 100), "$" + format(lo, ","), ("$" + format(hi, ",")) if hi else "and above"))
    return rows
inner = ("<p>These are the 2026 federal marginal rates (for income earned in 2026, filed in 2027). Each rate applies only to the slice of <b>taxable income</b> inside its range, after the standard or itemized deduction.</p>" + ad() +
         "<h2>Single filers</h2>" + tbl(["Rate", "Taxable income over", "Up to"], _bk("single")) +
         "<h2>Married filing jointly</h2>" + tbl(["Rate", "Taxable income over", "Up to"], _bk("mfj")) +
         "<p>Head of household brackets are not shown because they were not on the source page used. See the IRS release for them.</p>"
         "<p><a href='%s/federal-income-tax-calculator-2026/'>Estimate your tax →</a></p>" % PREFIX + srcbox(SRC_IRS))
dpage("/tax-brackets-2026/", "2026 Federal Income Tax Brackets (Single & Married Filing Jointly)", "2026 Federal Income Tax Brackets", "Official IRS 2026 marginal tax rates and income thresholds, with sources.", inner, rel=FIN_REL,
      faq=[("What is the top federal tax rate in 2026?", "37%, applying to taxable income over $640,600 for single filers and over $768,700 for married couples filing jointly (IRS)."),
           ("Is the whole income taxed at the bracket rate?", "No. Each rate applies only to the part of taxable income inside that bracket.")])
inner = ("<p>The standard deduction reduces taxable income if you do not itemize.</p>" + ad() +
         tbl(["Filing status", "2026 standard deduction"], [("Single or married filing separately", "$16,100"), ("Married filing jointly or surviving spouse", "$32,200"), ("Head of household", "$24,150")]) +
         "<p>Estate tax basic exclusion for decedents dying in 2026 is $15,000,000 per the same release.</p>" + srcbox(SRC_IRS))
dpage("/standard-deduction-2026/", "2026 Standard Deduction Amounts by Filing Status", "2026 Standard Deduction", "IRS standard deduction for tax year 2026 by filing status.", inner, rel=FIN_REL,
      faq=[("What is the 2026 standard deduction for a single filer?", "$16,100 (IRS).")])
inner = ("<p>Social Security tax applies only up to a yearly earnings cap, the contribution and benefit base.</p>" + ad() +
         tbl(["Year", "Contribution and benefit base"], [("2024", "$168,600"), ("2025", "$176,100"), ("2026", "$184,500")]) +
         "<p>Earnings above the base are not subject to the Social Security portion of payroll tax.</p>" + srcbox(SRC_SSA))
dpage("/social-security-wage-base/", "Social Security Wage Base 2024, 2025 and 2026", "Social Security Wage Base (2024–2026)", "The maximum earnings subject to Social Security tax, from the SSA.", inner, rel=FIN_REL,
      faq=[("What is the Social Security wage base for 2026?", "$184,500 (SSA).")])

_js = ("var B=%s,S=%s;var st=v.st,gross=Math.max(0,v.inc-(v.itm>0?v.itm:S[st]));"
       "if(!B[st])return '<p>Head of household brackets are not included on this page.</p>';"
       "var t=0,m=0,b=B[st];for(var i=0;i<b.length;i++){var lo=b[i][0],hi=i+1<b.length?b[i+1][0]:1e15;if(gross>lo){t+=(Math.min(gross,hi)-lo)*b[i][1];m=b[i][1]}}"
       "return '<div class=\"res\">'+f(t)+' <small>estimated federal income tax</small></div><p>Taxable income: <b>'+f(gross)+'</b> · marginal rate <b>'+Math.round(m*100)+'%%</b> · effective rate on gross <b>'+(v.inc>0?f(t/v.inc*100):0)+'%%</b></p>'") % (_json.dumps(BR), _json.dumps(STD))
calc_page("federal-income-tax-calculator-2026", "2026 Federal Income Tax Calculator (Brackets & Standard Deduction)", "2026 Federal Income Tax Calculator",
          "Estimate 2026 federal income tax from income and filing status using the official IRS brackets. Excludes credits, other taxes and state tax.",
          [fld("inc", "Gross income ($)", "number", 75000), fld("st", "Filing status", opts=[("single", "Single"), ("mfj", "Married filing jointly"), ("hoh", "Head of household (not supported)")], default="single"),
           fld("itm", "Itemized deductions ($, 0 = standard)", "number", 0)], _js, rel=FIN_REL,
          extra="<h2>How it works</h2><p>Taxable income = income − deduction. Each bracket rate applies to the slice of income in that bracket. This is a simplified estimate: no credits, no capital gains rates, no payroll tax, no state tax.</p>" + srcbox(SRC_IRS))

# ---------------- Travel: computed great-circle distances (no opinions, no invented facts)
TC = [("London", "United Kingdom", 51.5074, -0.1278), ("Paris", "France", 48.8566, 2.3522), ("Berlin", "Germany", 52.52, 13.405), ("Madrid", "Spain", 40.4168, -3.7038), ("Rome", "Italy", 41.9028, 12.4964),
      ("Amsterdam", "Netherlands", 52.3676, 4.9041), ("Istanbul", "Turkey", 41.0082, 28.9784), ("Dubai", "United Arab Emirates", 25.2048, 55.2708), ("Cairo", "Egypt", 30.0444, 31.2357),
      ("Mumbai", "India", 19.076, 72.8777), ("Bangkok", "Thailand", 13.7563, 100.5018), ("Singapore", "Singapore", 1.3521, 103.8198), ("Hong Kong", "China", 22.3193, 114.1694),
      ("Tokyo", "Japan", 35.6762, 139.6503), ("Seoul", "South Korea", 37.5665, 126.978), ("Sydney", "Australia", -33.8688, 151.2093), ("Auckland", "New Zealand", -36.8485, 174.7633),
      ("New York", "United States", 40.7128, -74.006), ("Los Angeles", "United States", 34.0522, -118.2437), ("Chicago", "United States", 41.8781, -87.6298), ("Toronto", "Canada", 43.6532, -79.3832),
      ("Mexico City", "Mexico", 19.4326, -99.1332), ("São Paulo", "Brazil", -23.5505, -46.6333), ("Buenos Aires", "Argentina", -34.6037, -58.3816), ("Johannesburg", "South Africa", -26.2041, 28.0473)]
def _ds(n): return n.lower().replace(" ", "-").replace("ã", "a")
def dslug(a, b): return "distance-%s-to-%s" % (_ds(a), _ds(b))
def gc(la1, lo1, la2, lo2):
    p1, p2 = math.radians(la1), math.radians(la2); dl = math.radians(lo2 - lo1)
    c = math.acos(max(-1, min(1, math.sin(p1) * math.sin(p2) + math.cos(p1) * math.cos(p2) * math.cos(dl))))
    return 6371.0088 * c
TRAVEL_LINKS = []
for an, ac, la, lo in TC:
    for bn, bc, lb, lob in TC:
        if an != bn: TRAVEL_LINKS.append(("Distance %s to %s" % (an, bn), "/%s/" % dslug(an, bn)))
for an, ac, la, lo in TC:
    for bn, bc, lb, lob in TC:
        if an == bn: continue
        km = gc(la, lo, lb, lob); mi = km / 1.609344; hrs = km / 850 + 0.5
        td = ("<p><a href='%s/%s/'>%s to %s time difference →</a></p>" % (PREFIX, tdslug(an, bn), esc(an), esc(bn))) if any(c[0] == an for c in CITIES) and any(c[0] == bn for c in CITIES) else ""
        inner = ("<div class='res'>%s km · %s miles</div><p>The straight-line (great-circle) distance between %s, %s and %s, %s.</p>" % (fmt(km), fmt(mi), esc(an), esc(ac), esc(bn), esc(bc)) + ad() +
                 tbl(["Measure", "Value"], [("Great-circle distance", "%s km / %s mi / %s nautical mi" % (fmt(km), fmt(mi), fmt(km / 1.852))), ("Rough flight time*", "about %s h %02d min" % (int(hrs), round((hrs - int(hrs)) * 60)))]) +
                 "<p>*Rough estimate only: distance ÷ 850 km/h cruising speed plus 30 minutes for taxi, climb and descent. Real flights follow air routes, wind and airline schedules, so actual time and distance flown differ. Check the airline for exact times.</p>"
                 "<p>Distances are computed from city-centre coordinates with the haversine formula on a spherical Earth (mean radius 6,371 km); road distance will be longer.</p>" + td +
                 "<p><a href='%s/%s/'>%s to %s →</a> · <a href='%s/distance-between-cities/'>All city distances →</a></p>" % (PREFIX, dslug(bn, an), esc(bn), esc(an), PREFIX))
        dpage("/%s/" % dslug(an, bn), "Distance from %s to %s – km, Miles & Flight Time" % (an, bn), "Distance from %s to %s" % (an, bn),
              "%s km (%s miles) in a straight line, with a rough flight time estimate." % (fmt(km), fmt(mi)), inner,
              faq=[("How far is %s from %s?" % (bn, an), "About %s km (%s miles) in a straight line." % (fmt(km), fmt(mi)))], rel="")
_h = "".join("<h2>From %s</h2><div class='links'>%s</div>" % (esc(an), "".join('<a href="%s/%s/">%s → %s</a>' % (PREFIX, dslug(an, bn), esc(an), esc(bn)) for bn, _, _, _ in TC if bn != an)) for an, _, _, _ in TC)
dpage("/distance-between-cities/", "Distance Between Major Cities – km, Miles & Flight Time", "Distance Between Major Cities", "Great-circle distances between 25 major world cities.", _h + ad())
FIN_HUB = "".join("<div class='box'><h2 style='margin-top:0'><a href='%s%s'>%s</a></h2></div>" % (PREFIX, p, esc(t)) for t, p in FIN_LINKS)
dpage("/us-tax-reference/", "US Tax Reference 2026 – Brackets, Deductions, Wage Base", "US Tax Reference 2026", "Sourced US federal tax and payroll figures for 2026.", FIN_HUB + ad())
popular.extend(FIN_LINKS[:2] + TRAVEL_LINKS[:2])
