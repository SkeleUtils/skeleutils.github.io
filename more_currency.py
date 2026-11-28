# Currency converter pages (rates are fetched in the browser from a free public API). Loaded by generate.py.
CUR = [("USD", "US Dollar", "the United States"), ("EUR", "Euro", "the Eurozone"), ("GBP", "British Pound", "the United Kingdom"), ("EGP", "Egyptian Pound", "Egypt"),
       ("SAR", "Saudi Riyal", "Saudi Arabia"), ("AED", "UAE Dirham", "the United Arab Emirates"), ("JPY", "Japanese Yen", "Japan"), ("CAD", "Canadian Dollar", "Canada"),
       ("AUD", "Australian Dollar", "Australia"), ("CHF", "Swiss Franc", "Switzerland"), ("CNY", "Chinese Yuan", "China"), ("INR", "Indian Rupee", "India"),
       ("TRY", "Turkish Lira", "Türkiye"), ("KWD", "Kuwaiti Dinar", "Kuwait"), ("QAR", "Qatari Riyal", "Qatar"), ("PKR", "Pakistani Rupee", "Pakistan"),
       ("MXN", "Mexican Peso", "Mexico"), ("BRL", "Brazilian Real", "Brazil"), ("ZAR", "South African Rand", "South Africa"), ("NGN", "Nigerian Naira", "Nigeria")]
CN = {c: n for c, n, _ in CUR}
FX_JS = r"""var CODES=__CODES__,A=document.getElementById('a'),F=document.getElementById('f'),T=document.getElementById('t'),O=document.getElementById('o'),R=null,UP='';
function fm(x){if(!isFinite(x))return'—';var a=Math.abs(x),d=a>=100?2:a>=1?3:a>=0.01?5:8;return Number(x.toFixed(d)).toLocaleString('en-US',{maximumFractionDigits:d})}
function go(){if(!R){return}var f=F.value,t=T.value,rate=R[t]/R[f],n=parseFloat(A.value);O.innerHTML='<div class="res">'+(isNaN(n)?'':fm(n)+' '+f+' = '+fm(n*rate)+' '+t)+'</div><p>1 '+f+' = <b>'+fm(rate)+' '+t+'</b> · 1 '+t+' = <b>'+fm(1/rate)+' '+f+'</b></p><p style="color:var(--mut);font-size:13px">Mid-market rate'+(UP?', updated '+UP:'')+'. Banks and exchange offices add a margin.</p>'}
function ok(d){R=d.rates;UP=(d.time_last_update_utc||'').replace(/ \+0000$/,' UTC');go()}
try{var c=JSON.parse(localStorage.getItem('fx2')||'null');if(c&&Date.now()-c.t<3600000)ok(c.d)}catch(e){}
if(!R)fetch('https://open.er-api.com/v6/latest/USD').then(function(r){return r.json()}).then(function(d){if(d.result!=='success')throw 0;ok(d);try{localStorage.setItem('fx2',JSON.stringify({t:Date.now(),d:d}))}catch(e){}}).catch(function(){O.textContent='Could not load live exchange rates right now. Please check your connection and try again.'});
[A,F,T].forEach(function(e){e.addEventListener('input',go);e.addEventListener('change',go)});document.getElementById('sw').onclick=function(){var x=F.value;F.value=T.value;T.value=x;go()};"""
def fx_inner(f, t):
    o = lambda sel: "".join('<option value="%s"%s>%s – %s</option>' % (c, " selected" if c == sel else "", c, esc(n)) for c, n, _ in CUR)
    return ('<div class="box"><div class="row"><input id="a" type="number" step="any" value="1" aria-label="Amount"><select id="f" aria-label="From currency">%s</select>'
            '<button id="sw" type="button" title="Swap" style="padding:10px 14px;border-radius:8px;border:1px solid var(--bd);background:var(--bg);color:var(--fg);cursor:pointer">⇄</button>'
            '<select id="t" aria-label="To currency">%s</select></div><div id="o" style="margin-top:12px">Loading live rates…</div></div>' % (o(f), o(t)))
ATTR = '<p style="color:var(--mut);font-size:13px">Exchange rates by <a href="https://www.exchangerate-api.com" rel="noopener nofollow">Exchange Rate API</a>. For information only, not financial advice.</p>'
FXJS = "<script>(function(){" + FX_JS.replace("__CODES__", json.dumps([c for c, _, _ in CUR])) + "})();</script>"
cur_links = []
for f, fn, fc in CUR:
    for t, tn, tc in CUR:
        if f == t: continue
        path = "/%s-to-%s/" % (f.lower(), t.lower()); cur_links.append((f, t, path))
        from_links = "".join('<a href="%s/%s-to-%s/">%s to %s</a>' % (PREFIX, f.lower(), x.lower(), f, x) for x, _, _ in CUR if x not in (f, t))
        to_links = "".join('<a href="%s/%s-to-%s/">%s to %s</a>' % (PREFIX, x.lower(), t.lower(), x, t) for x, _, _ in CUR if x not in (f, t))
        faq = [("What is the %s to %s exchange rate today?" % (f, t), "The live %s to %s rate is shown in the converter at the top of this page. Rates are mid-market and refresh about once a day." % (f, t)),
               ("Why is my bank's rate different?", "Banks, cards and exchange offices add a margin or fee on top of the mid-market rate shown here."),
               ("How do I convert %s to %s?" % (f, t), "Enter the amount in %s above. The page multiplies it by the current %s per %s rate." % (f, t, f))]
        extra = ("<h2>About the %s and the %s</h2><p>The %s (%s) is the currency of %s. The %s (%s) is the currency of %s. "
                 "Exchange rates move with interest rates, trade, inflation and market sentiment, so check the live rate before large transfers.</p>" % (esc(fn), esc(tn), esc(fn), f, esc(fc), esc(tn), t, esc(tc))
                 + ATTR + '<p><a href="%s/%s-to-%s/">Convert %s to %s instead →</a></p><h2>More %s conversions</h2><div class="links">%s</div><h2>Convert to %s</h2><div class="links">%s</div>' % (PREFIX, t.lower(), f.lower(), t, f, f, from_links, t, to_links))
        tool_shell(path, "%s to %s – %s to %s Converter (Live Rate)" % (f, t, fn, tn), "%s to %s Converter" % (f, t),
                   "Convert %s (%s) to %s (%s) with today's live exchange rate." % (fn, f, tn, t), fx_inner(f, t), FXJS, extra=extra, faq=faq)
pairs_html = "".join("<h2>%s</h2><div class='links'>%s</div>" % (esc(n + " (" + c + ")"), "".join('<a href="%s/%s-to-%s/">%s to %s</a>' % (PREFIX, c.lower(), x.lower(), c, x) for x, _, _ in CUR if x != c)) for c, n, _ in CUR)
tool_shell("/currency-converter/", "Currency Converter – Live Exchange Rates", "Currency Converter", "Convert between 20 popular currencies with live exchange rates.", fx_inner("USD", "EGP"), FXJS, extra=ATTR + pairs_html)
for f, t, p_ in cur_links[:0]: pass
for p_, n_ in (("/usd-to-egp/", "USD to EGP"), ("/eur-to-usd/", "EUR to USD"), ("/gbp-to-usd/", "GBP to USD"), ("/usd-to-eur/", "USD to EUR"), ("/sar-to-egp/", "SAR to EGP"), ("/aed-to-egp/", "AED to EGP")): popular.append((n_ + " Converter", p_))
CATS_EXTRA += '<a href="%s/currency-converter/">Currency</a>' % PREFIX
