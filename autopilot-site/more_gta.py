# More unofficial GTA 6 tools. Executed from more_tests.py (shares namespace). Only user-input maths plus sourced launch facts.
_FORT = "https://fortune.com/2026/11/25/gta6-gtavi-video-games-take-two-interactive-investors-mark-zuckerberg-elon-musk-meta-priscilla-chan/"
_SALES_NOTE = "<div class='box'><b>Sources:</b> Day-one worldwide retail sales of $3.79 billion are a Rockstar/Take-Two estimate, and GTA V's roughly $800 million first day (2013), as reported by <a href='%s' rel='noopener nofollow'>Fortune (25 Nov 2026)</a>. Retail sales are consumer spending, not Take-Two's revenue. Unofficial fan tool, last checked 27 November 2026.</div>" % _FORT
_N = [("GTA 6 Storage Planner – How Many Games Fit on Your SSD", "gta-6-storage-planner", "GTA 6 Storage Planner",
       "Find out whether GTA 6 fits on your console or SSD next to your other games, and how much space is left over.",
       [fld("t", "Total drive space (GB)", "number", 1000), fld("u", "Space already used (GB)", "number", 600), fld("g", "GTA 6 size (GB)", "number", GTA["size_gb"]), fld("e", "Extra room for patches (GB)", "number", 20)],
       "var free=v.t-v.u,need=v.g+v.e,left=free-need;return '<div class=\"res\">'+(left>=0?'It fits':'Not enough space')+'</div><p>Free: '+f(free)+' GB · Needed: '+f(need)+' GB · '+(left>=0?'Left over: '+f(left)+' GB':'Short by '+f(-left)+' GB')+'</p>'+(left<0?'<p>Free up '+f(-left)+' GB or add an external SSD.</p>':'')",
       [("How much space does GTA 6 need?", "It was reported at 212 GB on console. Add room for patches; the calculator includes a buffer you can change.")]),
      ("GTA 6 Data Cap Calculator – Will the Download Use Your Monthly Data?", "gta-6-data-cap-calculator", "GTA 6 Data Cap Calculator",
       "Check how much of your monthly internet allowance the GTA 6 download uses, and how many such downloads your cap allows.",
       [fld("c", "Monthly data cap (GB)", "number", 1000), fld("u", "Already used this month (GB)", "number", 300), fld("g", "GTA 6 download size (GB)", "number", GTA["size_gb"])],
       "var left=v.c-v.u,pct=v.c>0?v.g/v.c*100:0;return '<div class=\"res\">'+f(pct)+'% <small>of your monthly cap</small></div><p>'+(left>=v.g?'You have '+f(left)+' GB left, so it fits with '+f(left-v.g)+' GB to spare.':'You have '+f(Math.max(left,0))+' GB left. The download would exceed it by '+f(v.g-Math.max(left,0))+' GB.')+'</p>'",
       [("Does GTA 6 count against my data cap?", "Yes, a digital download counts like any other download. Some providers do not count off-peak or console-store traffic, so check your plan.")]),
      ("GTA 6 Mobile Hotspot Data Cost Calculator", "gta-6-mobile-data-cost-calculator", "GTA 6 Mobile Data Cost Calculator",
       "Work out what the GTA 6 download would cost over mobile data, using your own price per GB.",
       [fld("g", "Download size (GB)", "number", GTA["size_gb"]), fld("p", "Price per GB (your currency)", "number", 1)],
       "return '<div class=\"res\">'+f(v.g*v.p)+'</div><p>'+f(v.g)+' GB at '+f(v.p)+' per GB.</p><p>For a download this size a home connection is almost always cheaper.</p>'",
       [("Can I download GTA 6 over mobile data?", "Technically yes with tethering, but the size makes it expensive and slow on most plans.")]),
      ("GTA 6 Finish Date Calculator – When Will You Complete It?", "gta-6-finish-date-calculator", "GTA 6 Finish Date Calculator",
       "Pick how many hours you expect to play and how many you play per day to see your finish date. Enter your own hour estimate.",
       [fld("h", "Hours you expect to play in total", "number", 60), fld("d", "Hours per day", "number", 2), fld("s", "Start date", "date", "")],
       "var d=v.d>0?Math.ceil(v.h/v.d):0,st=v.s?new Date(v.s+'T12:00:00'):new Date();st.setDate(st.getDate()+Math.max(d-1,0));return '<div class=\"res\">'+st.toDateString()+'</div><p>'+d+' days of play at '+f(v.d)+' h/day.</p>'",
       [("How long is GTA 6?", "This page assumes no length. Use your own estimate or a figure from a review you trust.")]),
      ("GTA 6 Sales Calculator – Units × Price = Revenue", "gta-6-sales-calculator", "GTA 6 Sales Calculator",
       "Multiply units sold by a price to see revenue, and compare it with the reported day-one sales of $3.79 billion.",
       [fld("n", "Copies sold (millions)", "number", 32.5), fld("p", "Average price ($)", "number", 80)],
       "var r=v.n*v.p,d=r/3790;return '<div class=\"res\">$'+f(r)+' million</div><p>That is '+f(d*100)+'% of the reported $3,790 million day-one retail sales.</p>'",
       [("How much did GTA 6 make on day one?", "Take-Two and Rockstar estimated $3.79 billion in worldwide retail sales on launch day, per Fortune (25 Nov 2026).")])]
for _t, _s, _h, _i, _fl, _c, _fq in _N:
    calc_page(_s, _t, _h, _i, _fl, _c, rel=GTA_REL, extra=GTA_NOTE, faq=_fq)
    GTA_LINKS.append((_h, "/%s/" % _s))
# days since launch (live), and sales vs GTA V
tool_shell("/gta-6-days-since-launch/", "GTA 6 Days Since Launch – Release Day Counter", "GTA 6 Days Since Launch", "A live counter of time since GTA 6 launched on 19 November 2026.",
           "<div class='box'><div class='res' id='o' aria-live='off'></div></div>" + GTA_NOTE,
           "<script>(function(){var t=Date.UTC(2026,10,19,0,0,0);function u(){var s=Math.max(0,Math.floor((Date.now()-t)/1000)),d=Math.floor(s/86400),h=Math.floor(s%86400/3600),m=Math.floor(s%3600/60);document.getElementById('o').textContent=d+' days '+h+' h '+m+' min since launch (19 Nov 2026, UTC midnight)'}u();setInterval(u,30000)})()</script>",
           rel=GTA_REL, faq=[("When did GTA 6 launch?", "GTA 6 launched on 19 November 2026, according to Fortune's 25 November 2026 report.")])
GTA_LINKS.append(("GTA 6 Days Since Launch", "/gta-6-days-since-launch/"))
tool_shell("/gta-6-vs-gta-5-sales/", "GTA 6 vs GTA 5 Day-One Sales Comparison", "GTA 6 vs GTA 5: Day-One Sales", "How GTA 6's reported launch-day sales compare with GTA V's first day.",
           "<div class='box'><div class='res'>$3.79B vs ~$0.8B</div><p>GTA 6's reported day-one worldwide retail sales are more than <b>4×</b> the roughly $800 million GTA V made on its first day in 2013.</p></div><div class='box'><table><tr><th>Game</th><th>First-day retail sales</th></tr><tr><td>GTA 6 (19 Nov 2026)</td><td>$3.79 billion (Rockstar/Take-Two estimate)</td></tr><tr><td>GTA V (2013)</td><td>about $800 million</td></tr></table></div>" + _SALES_NOTE,
           "", rel=GTA_REL, faq=[("Are these Take-Two's revenue?", "No. Retail sales measure consumer spending, not the share Take-Two keeps after platform and retailer cuts.")])
GTA_LINKS.append(("GTA 6 vs GTA 5 Sales", "/gta-6-vs-gta-5-sales/"))
GTA_REL = _rel([l for l in GTA_LINKS if not l[1].startswith('/gta-6-price-in-')][:6] + [("GTA 6 price in other currencies", "/gta-6-price-converter/")])
