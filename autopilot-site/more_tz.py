# Loaded by generate.py. Time-zone abbreviation converters (EST to PST, UTC to IST ...).
# Offsets are the fixed UTC offsets that each abbreviation means; they do not change with the date.
ABB = [("UTC", "Coordinated Universal Time", 0, "The global time standard. It has no daylight saving changes."),
       ("GMT", "Greenwich Mean Time", 0, "The UK's winter time, and year-round time in places such as Iceland and Ghana. The UK switches to BST in summer."),
       ("EST", "Eastern Standard Time", -5, "Eastern US and Canada in winter (early November to mid March). In summer these places use EDT."),
       ("EDT", "Eastern Daylight Time", -4, "Eastern US and Canada in summer, from the second Sunday of March to the first Sunday of November."),
       ("CST", "Central Standard Time", -6, "Central US, Canada and Mexico in winter. In summer the US and Canada use CDT. (China Standard Time is also abbreviated CST but is UTC+8.)"),
       ("CDT", "Central Daylight Time", -5, "Central US and Canada in summer."),
       ("PST", "Pacific Standard Time", -8, "US and Canadian Pacific coast in winter. In summer these places use PDT."),
       ("PDT", "Pacific Daylight Time", -7, "US and Canadian Pacific coast in summer."),
       ("BST", "British Summer Time", 1, "The UK's summer time, from the last Sunday of March to the last Sunday of October."),
       ("CET", "Central European Time", 1, "Much of continental Europe in winter. In summer these places use CEST."),
       ("CEST", "Central European Summer Time", 2, "Much of continental Europe in summer, from the last Sunday of March to the last Sunday of October."),
       ("EET", "Eastern European Time", 2, "Greece, Finland, Romania and others in winter; many of them use EEST (UTC+3) in summer. Egypt's rules have changed in recent years, so check current rules."),
       ("IST", "India Standard Time", 5.5, "India year-round, with no daylight saving. (IST can also mean Irish Standard Time or Israel Standard Time, which differ.)"),
       ("JST", "Japan Standard Time", 9, "Japan year-round, with no daylight saving."),
       ("AEST", "Australian Eastern Standard Time", 10, "New South Wales, Victoria, Queensland and Tasmania in winter. Some of these states use AEDT (UTC+11) in summer.")]
def _uo(x):
    if x == 0: return "UTC±0"
    return "UTC%+d" % x if x == int(x) else "UTC%+d:%02d" % (int(x), round(abs(x - int(x)) * 60))
def _h12(h):
    h = h % 24; m = round((h - int(h)) * 60); hh = int(h); ap = "AM" if hh < 12 else "PM"; return "%d:%02d %s" % (hh % 12 or 12, m, ap)
TZ_LINKS = []
for _a in ABB:
    for _b in ABB:
        if _a[0] != _b[0]: TZ_LINKS.append(("%s to %s Converter" % (_a[0], _b[0]), "/%s-to-%s-converter/" % (_a[0].lower(), _b[0].lower())))
TZ_REL = _rel([("Time Zone Converter", "/time-zone-converter/"), ("Time Difference Between Cities", "/time-difference/"), ("All time zone converters", "/timezone-converters/")])
for _a in ABB:
    for _b in ABB:
        if _a[0] == _b[0]: continue
        an, af, ao, anote = _a; bn, bf, bo, bnote = _b; d = bo - ao
        rel_txt = "the same time as %s" % an if d == 0 else "%s %s %s" % (Hh(abs(d)), "ahead of" if d > 0 else "behind", an)
        rows = []
        for t in (0, 3, 6, 9, 12, 15, 18, 21):
            r = t + d; day = " (next day)" if r >= 24 else " (previous day)" if r < 0 else ""
            rows.append((_h12(t), _h12(r) + day))
        js = ("var p=(v.tm||'00:00').split(':'),m=(+p[0])*60+(+p[1])+(%s)*60,day=m>=1440?' (next day)':m<0?' (previous day)':'';m=((m%%1440)+1440)%%1440;var h=Math.floor(m/60),mi=Math.round(m%%60),ap=h<12?'AM':'PM';"
              "return '<div class=\"res\">'+('0'+h).slice(-2)+':'+('0'+mi).slice(-2)+' %s <small>('+(h%%12||12)+':'+('0'+mi).slice(-2)+' '+ap+')'+day+'</small></div><p>%s to %s: add %s.</p>'") % (
              repr(d), bn, an, bn, ("%g hours" % d) if d >= 0 else ("−%g hours" % abs(d)))
        extra = ("<h2>%s to %s conversion table</h2>" % (an, bn) + tbl(["%s" % an, "%s" % bn], rows) +
                 "<h2>About these time zones</h2><p><b>%s</b> (%s, %s): %s</p><p><b>%s</b> (%s, %s): %s</p>" % (an, af, _uo(ao), esc(anote), bn, bf, _uo(bo), esc(bnote)) +
                 "<p>The offsets above are fixed for each abbreviation. Whether a particular place uses the standard or daylight abbreviation depends on the date, so confirm the abbreviation a city is using on the day. For a city-based answer use the <a href='%s/time-zone-converter/'>time zone converter</a>.</p>" % PREFIX +
                 "<p><a href='%s/%s-to-%s-converter/'>%s to %s →</a></p>" % (PREFIX, bn.lower(), an.lower(), bn, an))
        calc_page("%s-to-%s-converter" % (an.lower(), bn.lower()), "%s to %s Converter – Time Difference & Table" % (an, bn), "%s to %s Time Converter" % (an, bn),
                  "%s (%s) is %s %s. Enter a time in %s to see it in %s." % (an, _uo(ao), Hh(abs(d)) if d else "0 hours", "ahead of %s" % bn if d < 0 else "behind %s" % bn if d > 0 else "the same as %s" % bn, an, bn),
                  [fld("tm", "Time in %s" % an, "time", "09:00")], js, rel=TZ_REL, extra=extra,
                  faq=[("What is the time difference between %s and %s?" % (an, bn), ("%s is %s." % (bn, rel_txt)) if d else "%s and %s are at the same time." % (an, bn)),
                       ("What is 12:00 %s in %s?" % (an, bn), "12:00 %s is %s in %s." % (an, _h12(12 + d) + (" the next day" if 12 + d >= 24 else " the previous day" if 12 + d < 0 else ""), bn))])
_tzh = "".join("<h2>From %s (%s)</h2><div class='links'>%s</div>" % (a[0], _uo(a[2]), "".join('<a href="%s/%s-to-%s-converter/">%s → %s</a>' % (PREFIX, a[0].lower(), b[0].lower(), a[0], b[0]) for b in ABB if b[0] != a[0])) for a in ABB)
dpage("/timezone-converters/", "Time Zone Abbreviation Converters – EST, PST, UTC, GMT, IST & More", "Time Zone Abbreviation Converters", "Convert between 15 common time zone abbreviations, with fixed offsets and conversion tables.",
      tbl(["Abbreviation", "Name", "UTC offset"], [(a[0], a[1], _uo(a[2])) for a in ABB]) + ad() + _tzh +
      "<p>US daylight saving runs from the second Sunday of March to the first Sunday of November; the EU and UK change on the last Sundays of March and October. Offsets for each abbreviation never change; only which abbreviation a place uses does.</p>", rel=TZ_REL)
popular.extend(TZ_LINKS[:0])
