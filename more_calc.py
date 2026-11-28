# Calculators, timers and time zone tools. Loaded by generate.py. Client-side.
CALC_NAMES = [
 ("percentage-calculator", "Percentage Calculator"), ("percentage-change-calculator", "Percentage Change Calculator"), ("percentage-difference-calculator", "Percentage Difference Calculator"),
 ("age-calculator", "Age Calculator"), ("date-difference-calculator", "Days Between Dates Calculator"), ("loan-payment-calculator", "Loan Payment Calculator"),
 ("mortgage-calculator", "Mortgage Calculator"), ("car-loan-calculator", "Car Loan Calculator"), ("compound-interest-calculator", "Compound Interest Calculator"),
 ("simple-interest-calculator", "Simple Interest Calculator"), ("roi-calculator", "ROI Calculator"), ("bmi-calculator", "BMI Calculator"), ("tip-calculator", "Tip Calculator"),
 ("discount-calculator", "Discount Calculator"), ("sales-tax-calculator", "Sales Tax & VAT Calculator"), ("salary-to-hourly-calculator", "Salary to Hourly Calculator"),
 ("hourly-to-salary-calculator", "Hourly to Salary Calculator"), ("average-calculator", "Average, Median & Mode Calculator"), ("profit-margin-calculator", "Profit Margin Calculator"),
 ("fuel-cost-calculator", "Fuel Cost Calculator"), ("time-zone-converter", "Time Zone Converter"), ("stopwatch", "Online Stopwatch"), ("countdown-timer", "Countdown Timer"), ("pomodoro-timer", "Pomodoro Timer")]
CALC_LINKS = [(n, "/%s/" % s) for s, n in CALC_NAMES]
CALC_REL = _rel(CALC_LINKS)
FIN_NOTE = "<p>Estimates for information only, not financial advice. Real offers may include fees, insurance or different compounding rules.</p>"

def C(slug_, h1, intro, fields, compute, extra="", faq=None, title=None, extra_js=""):
    calc_page(slug_, title or (h1 + " – Free Online Calculator"), h1, intro, fields, compute, extra_js=extra_js, extra=extra, faq=faq, rel=CALC_REL)

C("percentage-calculator", "Percentage Calculator", "Three calculators in one: percent of a number, what percent one number is of another, and percentage change.",
  [fld("x", "What is (%)", "number", 15), fld("y", "of", "number", 200), fld("p", "Value", "number", 30), fld("q", "is what % of", "number", 200), fld("m", "% change: from", "number", 50), fld("n", "to", "number", 75)],
  "return '<p>'+f(v.x)+'% of '+f(v.y)+' = <b>'+f(v.x/100*v.y)+'</b></p><p>'+f(v.p)+' is <b>'+f(v.p/v.q*100)+'%</b> of '+f(v.q)+'</p><p>From '+f(v.m)+' to '+f(v.n)+': <b>'+f(Math.abs((v.n-v.m)/v.m*100))+'%</b> '+(v.n>=v.m?'increase':'decrease')+'</p>'",
  extra="<h2>Formulas</h2><ul><li>X% of Y = X ÷ 100 × Y</li><li>A is what % of B = A ÷ B × 100</li><li>Change % = (new − old) ÷ old × 100</li></ul>")
C("percentage-change-calculator", "Percentage Change Calculator", "Find the percentage increase or decrease between an old and a new value.",
  [fld("a", "Old value", "number", 80), fld("b", "New value", "number", 100)],
  "var c=(v.b-v.a)/Math.abs(v.a)*100;return '<div class=\"res\">'+f(Math.abs(c))+'% '+(c>=0?'increase':'decrease')+'</div><p>Change: '+f(v.b-v.a)+'</p>'",
  extra="<p>Formula: (new − old) ÷ |old| × 100. Percentage change is not symmetric: going from 80 to 100 is +25%, but 100 back to 80 is −20%.</p>")
C("percentage-difference-calculator", "Percentage Difference Calculator", "Compare two values symmetrically, relative to their average.",
  [fld("a", "Value 1", "number", 80), fld("b", "Value 2", "number", 100)],
  "var d=Math.abs(v.a-v.b)/((v.a+v.b)/2)*100;return '<div class=\"res\">'+f(d)+'%</div><p>Absolute difference: '+f(Math.abs(v.a-v.b))+'</p>'",
  extra="<p>Percentage difference = |A − B| ÷ ((A + B) ÷ 2) × 100. Use it when neither value is the 'original'.</p>")
C("age-calculator", "Age Calculator", "Calculate exact age in years, months and days, plus days until your next birthday.",
  [fld("birth", "Date of birth", "date", "1995-06-15"), fld("asof", "Age at date (optional, default today)", "date", "")],
  r"""var b=new Date(v.birth+'T00:00:00'),n=new Date(),t=v.asof?new Date(v.asof+'T00:00:00'):new Date(n.getFullYear(),n.getMonth(),n.getDate());
if(isNaN(b)||isNaN(t)||b>t)return '<p>Enter a birth date on or before the "age at" date.</p>';
var y=t.getFullYear()-b.getFullYear(),m=t.getMonth()-b.getMonth(),d=t.getDate()-b.getDate();if(d<0){m--;d+=new Date(t.getFullYear(),t.getMonth(),0).getDate()}if(m<0){y--;m+=12}
var days=Math.round((t-b)/864e5),nx=new Date(t.getFullYear(),b.getMonth(),b.getDate());if(nx<t)nx=new Date(t.getFullYear()+1,b.getMonth(),b.getDate());var left=Math.round((nx-t)/864e5);
return '<div class="res">'+y+' years, '+m+' months, '+d+' days</div><p>'+f(days)+' days · '+f(Math.floor(days/7))+' weeks · '+f(y*12+m)+' months old</p><p>Next birthday in <b>'+left+'</b> day'+(left===1?'':'s')+(left===0?' (today!)':'')+'</p>'""")
C("date-difference-calculator", "Days Between Dates Calculator", "Count the days, weeks, months and weekdays between two dates.",
  [fld("d1", "Start date", "date", "2026-01-01"), fld("d2", "End date", "date", "2026-12-31")],
  r"""var a=new Date(v.d1+'T00:00:00'),b=new Date(v.d2+'T00:00:00');if(isNaN(a)||isNaN(b))return '<p>Pick two dates.</p>';var s=a<=b?a:b,e=a<=b?b:a,days=Math.round((e-s)/864e5),wk=0,c=new Date(s);
for(var i=0;i<days&&i<200000;i++){var dw=c.getDay();if(dw!==0&&dw!==6)wk++;c.setDate(c.getDate()+1)}
var y=e.getFullYear()-s.getFullYear(),m=e.getMonth()-s.getMonth(),d=e.getDate()-s.getDate();if(d<0){m--;d+=new Date(e.getFullYear(),e.getMonth(),0).getDate()}if(m<0){y--;m+=12}
return '<div class="res">'+f(days)+' days</div><p>'+y+' years, '+m+' months, '+d+' days</p><p>'+f(Math.floor(days/7))+' weeks and '+(days%7)+' days · <b>'+f(wk)+'</b> weekdays (Mon–Fri)</p>'""",
  extra="<p>The end date is not counted. To include both start and end days, add 1.</p>")
C("loan-payment-calculator", "Loan Payment Calculator", "Work out the monthly payment, total interest and total cost of a loan.",
  [fld("p", "Loan amount", "number", 20000), fld("r", "Interest rate (% per year)", "number", 7.5), fld("y", "Term (years)", "number", 5)],
  "var P=v.p,r=v.r/1200,n=v.y*12,pm=r?P*r/(1-Math.pow(1+r,-n)):P/n;return '<div class=\"res\">'+f(pm)+' <small>per month</small></div><p>Total paid: <b>'+f(pm*n)+'</b> · Total interest: <b>'+f(pm*n-P)+'</b></p>'", extra=FIN_NOTE)
C("mortgage-calculator", "Mortgage Calculator", "Estimate your monthly mortgage payment including property tax and insurance.",
  [fld("price", "Home price", "number", 300000), fld("down", "Down payment (%)", "number", 20), fld("r", "Interest rate (% per year)", "number", 6.5), fld("y", "Term (years)", "number", 30), fld("tax", "Property tax (% per year)", "number", 1.2), fld("ins", "Insurance (per year)", "number", 1200)],
  "var P=v.price*(1-v.down/100),r=v.r/1200,n=v.y*12,pi=r?P*r/(1-Math.pow(1+r,-n)):P/n,tx=v.price*v.tax/1200,ins=v.ins/12;return '<div class=\"res\">'+f(pi+tx+ins)+' <small>per month</small></div><p>Principal & interest '+f(pi)+' · tax '+f(tx)+' · insurance '+f(ins)+'</p><p>Loan amount '+f(P)+' · total interest over the term <b>'+f(pi*n-P)+'</b></p>'", extra=FIN_NOTE)
C("car-loan-calculator", "Car Loan Calculator", "Estimate monthly payments and total interest on a car loan.",
  [fld("price", "Vehicle price", "number", 25000), fld("down", "Down payment", "number", 3000), fld("r", "Interest rate (% per year)", "number", 7), fld("m", "Term (months)", "number", 60)],
  "var P=Math.max(0,v.price-v.down),r=v.r/1200,n=v.m,pm=r?P*r/(1-Math.pow(1+r,-n)):P/n;return '<div class=\"res\">'+f(pm)+' <small>per month</small></div><p>Financed '+f(P)+' · total interest <b>'+f(pm*n-P)+'</b> · total cost <b>'+f(pm*n+v.down)+'</b></p>'", extra=FIN_NOTE)
C("compound-interest-calculator", "Compound Interest Calculator", "See how savings or investments grow with compound interest and regular monthly deposits.",
  [fld("p", "Starting amount", "number", 1000), fld("c", "Monthly contribution", "number", 100), fld("r", "Annual interest rate (%)", "number", 6), fld("y", "Years", "number", 10), fld("n", "Compounded", opts=[("1", "Yearly"), ("4", "Quarterly"), ("12", "Monthly"), ("365", "Daily")], default="12")],
  "var rm=Math.pow(1+v.r/100/v.n,v.n/12)-1,b=v.p,M=Math.round(v.y*12);for(var i=0;i<M;i++)b=b*(1+rm)+v.c;var put=v.p+v.c*M;return '<div class=\"res\">'+f(b)+'</div><p>You put in <b>'+f(put)+'</b> and earn <b>'+f(b-put)+'</b> in interest.</p>'",
  extra=FIN_NOTE + "<p>Contributions are added at the end of each month. Returns are not guaranteed.</p>")
C("simple-interest-calculator", "Simple Interest Calculator", "Calculate simple interest and the final amount: I = P × r × t.",
  [fld("p", "Principal", "number", 5000), fld("r", "Rate (% per year)", "number", 4), fld("t", "Years", "number", 3)],
  "var i=v.p*v.r/100*v.t;return '<div class=\"res\">'+f(i)+' <small>interest</small></div><p>Final amount: <b>'+f(v.p+i)+'</b></p>'", extra=FIN_NOTE)
C("roi-calculator", "ROI Calculator – Return on Investment", "Calculate return on investment and annualized return.",
  [fld("a", "Amount invested", "number", 10000), fld("b", "Final value", "number", 13500), fld("y", "Years held (optional)", "number", 3)],
  "var roi=(v.b-v.a)/v.a*100,h='<div class=\"res\">'+f(roi)+'% <small>ROI</small></div><p>Gain/loss: <b>'+f(v.b-v.a)+'</b></p>';if(v.y>0&&v.b>0)h+='<p>Annualized return: <b>'+f((Math.pow(v.b/v.a,1/v.y)-1)*100)+'% per year</b></p>';return h", extra=FIN_NOTE)
C("bmi-calculator", "BMI Calculator", "Calculate your body mass index (BMI) in metric or imperial units.",
  [fld("u", "Units", opts=[("m", "Metric (cm, kg)"), ("i", "Imperial (in, lb)")], default="m"), fld("h", "Height (cm or in)", "number", 175), fld("w", "Weight (kg or lb)", "number", 70)],
  "var b=v.u==='m'?v.w/Math.pow(v.h/100,2):703*v.w/(v.h*v.h);var c=b<18.5?'Underweight':b<25?'Healthy range':b<30?'Overweight':'Obesity range';return '<div class=\"res\">'+f(b)+' <small>'+c+'</small></div><p>WHO adult categories: under 18.5 underweight · 18.5–24.9 healthy · 25–29.9 overweight · 30+ obesity.</p>'",
  extra="<p>BMI is a screening number only. It does not account for muscle mass, age, sex or body composition. For health decisions, talk to a doctor.</p>")
C("tip-calculator", "Tip Calculator", "Split the bill and calculate the tip per person.",
  [fld("b", "Bill amount", "number", 80), fld("t", "Tip (%)", "number", 15), fld("n", "People", "number", 2)],
  "var tip=v.b*v.t/100,tot=v.b+tip,n=Math.max(1,Math.round(v.n));return '<div class=\"res\">'+f(tot/n)+' <small>per person</small></div><p>Tip '+f(tip)+' · total '+f(tot)+'</p>'")
C("discount-calculator", "Discount Calculator", "Find the sale price and how much you save.",
  [fld("p", "Original price", "number", 120), fld("d", "Discount (%)", "number", 25), fld("e", "Extra discount (%) (optional)", "number", 0)],
  "var p1=v.p*(1-v.d/100),p2=p1*(1-(v.e||0)/100);return '<div class=\"res\">'+f(p2)+' <small>final price</small></div><p>You save <b>'+f(v.p-p2)+'</b> ('+f((v.p-p2)/v.p*100)+'% off)</p>'")
C("sales-tax-calculator", "Sales Tax & VAT Calculator", "Add tax to a price or find the price before tax.",
  [fld("p", "Amount", "number", 100), fld("r", "Tax rate (%)", "number", 14), fld("m", "Mode", opts=[("a", "Add tax to price"), ("r", "Price already includes tax")], default="a")],
  "var net,tax,gross;if(v.m==='a'){net=v.p;tax=v.p*v.r/100;gross=net+tax}else{gross=v.p;net=v.p/(1+v.r/100);tax=gross-net}return '<div class=\"res\">'+f(gross)+' <small>total with tax</small></div><p>Before tax '+f(net)+' · tax '+f(tax)+'</p>'",
  extra="<p>Works for sales tax, VAT and GST. Check your local rate before relying on the result.</p>")
C("salary-to-hourly-calculator", "Salary to Hourly Calculator", "Convert an annual salary to an hourly wage.",
  [fld("a", "Annual salary", "number", 60000), fld("h", "Hours per week", "number", 40), fld("w", "Weeks per year", "number", 52)],
  "var hr=v.a/(v.h*v.w);return '<div class=\"res\">'+f(hr)+' <small>per hour</small></div><p>Weekly '+f(v.a/v.w)+' · monthly '+f(v.a/12)+' · daily (5-day week) '+f(v.a/v.w/5)+'</p>'")
C("hourly-to-salary-calculator", "Hourly to Salary Calculator", "Convert an hourly wage to weekly, monthly and annual pay.",
  [fld("r", "Hourly rate", "number", 25), fld("h", "Hours per week", "number", 40), fld("w", "Weeks per year", "number", 52)],
  "var y=v.r*v.h*v.w;return '<div class=\"res\">'+f(y)+' <small>per year</small></div><p>Weekly '+f(v.r*v.h)+' · monthly '+f(y/12)+' · daily (5-day week) '+f(v.r*v.h/5)+'</p>'")
C("average-calculator", "Average, Median & Mode Calculator", "Enter a list of numbers to get the mean, median, mode, range and standard deviation.",
  [fld("l", "Numbers (separated by commas, spaces or new lines)", "textarea", "4, 8, 15, 16, 23, 42")],
  r"""var a=v.l.split(/[\s,;]+/).filter(Boolean).map(Number).filter(function(x){return isFinite(x)});if(!a.length)return '<p>Enter some numbers.</p>';var n=a.length,s=a.reduce(function(x,y){return x+y},0),m=s/n,so=a.slice().sort(function(x,y){return x-y}),md=n%2?so[(n-1)/2]:(so[n/2-1]+so[n/2])/2,cnt={},mx=0;a.forEach(function(x){cnt[x]=(cnt[x]||0)+1;if(cnt[x]>mx)mx=cnt[x]});
var mode=mx===1?'none (all values unique)':Object.keys(cnt).filter(function(k){return cnt[k]===mx}).join(', '),ss=a.reduce(function(x,y){return x+(y-m)*(y-m)},0);
return '<div class="res">Mean '+f(m)+'</div><p>Median <b>'+f(md)+'</b> · Mode <b>'+mode+'</b> · Count '+n+' · Sum '+f(s)+'</p><p>Min '+f(so[0])+' · Max '+f(so[n-1])+' · Range '+f(so[n-1]-so[0])+'</p><p>Std. deviation (population) '+f(Math.sqrt(ss/n))+(n>1?' · (sample) '+f(Math.sqrt(ss/(n-1))):'')+'</p>'""")
C("profit-margin-calculator", "Profit Margin Calculator", "Calculate profit, margin and markup from cost and selling price.",
  [fld("c", "Cost", "number", 40), fld("p", "Selling price", "number", 60)],
  "var pr=v.p-v.c;return '<div class=\"res\">'+f(pr/v.p*100)+'% <small>margin</small></div><p>Profit '+f(pr)+' · markup <b>'+f(pr/v.c*100)+'%</b></p>'",
  extra="<p>Margin = profit ÷ price. Markup = profit ÷ cost. A 50% markup equals a 33.3% margin.</p>")
C("fuel-cost-calculator", "Fuel Cost Calculator – Trip Cost", "Estimate the fuel needed and cost for a trip.",
  [fld("m", "Efficiency unit", opts=[("m", "L/100 km (distance in km, price per liter)"), ("g", "mpg (distance in miles, price per gallon)")], default="m"), fld("d", "Distance", "number", 300), fld("e", "Fuel efficiency", "number", 7.5), fld("p", "Fuel price per liter/gallon", "number", 1.5)],
  "var used=v.m==='m'?v.d*v.e/100:v.d/v.e;return '<div class=\"res\">'+f(used*v.p)+' <small>fuel cost</small></div><p>Fuel needed: <b>'+f(used)+' '+(v.m==='m'?'liters':'gallons')+'</b></p>'")

# ---- time zone converter
TZ = ["UTC", "America/New_York", "America/Chicago", "America/Denver", "America/Los_Angeles", "America/Anchorage", "Pacific/Honolulu", "America/Toronto", "America/Mexico_City", "America/Sao_Paulo", "America/Argentina/Buenos_Aires",
      "Europe/London", "Europe/Dublin", "Europe/Paris", "Europe/Berlin", "Europe/Madrid", "Europe/Rome", "Europe/Athens", "Europe/Istanbul", "Europe/Moscow", "Africa/Cairo", "Africa/Lagos", "Africa/Johannesburg", "Africa/Nairobi",
      "Asia/Dubai", "Asia/Riyadh", "Asia/Karachi", "Asia/Kolkata", "Asia/Dhaka", "Asia/Bangkok", "Asia/Singapore", "Asia/Shanghai", "Asia/Hong_Kong", "Asia/Tokyo", "Asia/Seoul", "Australia/Sydney", "Pacific/Auckland"]
jtool("time-zone-converter", "Time Zone Converter – Convert Time Between Cities", "Time Zone Converter", "Pick a date, time and time zone and see the local time in cities around the world.",
      bx('<div class="row">' + fld("dt", "Date & time", "datetime-local", "").replace("data-f", "") + fld("z", "In time zone", opts=[(z, z.replace("_", " ")) for z in TZ], default="UTC").replace("data-f", "") + '</div><div id="o" style="margin-top:12px"></div>'),
      COPY_JS + "var TZ=" + json.dumps(TZ) + r""";
function off(ms,tz){ms=Math.floor(ms/1000)*1000;var f=new Intl.DateTimeFormat('en-US',{timeZone:tz,hourCycle:'h23',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit'}),p={};f.formatToParts(new Date(ms)).forEach(function(x){p[x.type]=x.value});return Date.UTC(p.year,p.month-1,p.day,p.hour%24,p.minute,p.second)-ms}
function inst(str,tz){var m=str.match(/(\d+)-(\d+)-(\d+)T(\d+):(\d+)/);if(!m)return null;var g=Date.UTC(+m[1],m[2]-1,+m[3],+m[4],+m[5]),t=g-off(g,tz);return g-off(t,tz)}
function fm(ms,tz){return new Intl.DateTimeFormat('en-US',{timeZone:tz,weekday:'short',month:'short',day:'numeric',hour:'numeric',minute:'2-digit',timeZoneName:'short'}).format(new Date(ms))}
var loc='UTC';try{loc=Intl.DateTimeFormat().resolvedOptions().timeZone||'UTC'}catch(e){}if(TZ.indexOf(loc)<0){var op=document.createElement('option');op.value=loc;op.textContent=loc.replace(/_/g,' ');$('z').insertBefore(op,$('z').firstChild);TZ.unshift(loc)}$('z').value=loc;
var n=new Date();$('dt').value=new Date(n.getTime()-n.getTimezoneOffset()*60000).toISOString().slice(0,16);
function go(){var ms=inst($('dt').value,$('z').value);if(ms===null||isNaN(ms)){$('o').textContent='';return}$('o').innerHTML='<table>'+TZ.map(function(z){return'<tr><td>'+esc(z.replace(/_/g,' '))+'</td><td><b>'+esc(fm(ms,z))+'</b></td></tr>'}).join('')+'</table>'}
$('dt').addEventListener('input',go);$('z').addEventListener('change',go);go();""" , extra="<p>Daylight saving time is applied automatically for the chosen date.</p>", faq=[("Does it handle daylight saving time?", "Yes. Your browser's built-in time zone database applies the correct offset for the date you pick.")], rel=CALC_REL)

# ---- timers
BEEP = r"""function beep(){try{var a=new (window.AudioContext||window.webkitAudioContext)(),o=a.createOscillator(),g=a.createGain();o.connect(g);g.connect(a.destination);o.frequency.value=880;g.gain.value=.2;o.start();setTimeout(function(){o.stop();a.close()},800)}catch(e){}}
function pad(n){return('0'+n).slice(-2)}"""
jtool("stopwatch", "Online Stopwatch – Free with Lap Timer", "Online Stopwatch", "A simple stopwatch with lap times. Works in any browser.",
      bx('<div class="res" id="d" style="font-size:48px;font-family:ui-monospace,monospace;text-align:center">00:00.00</div><p style="text-align:center">' + btn("st", "Start") + " " + btn("lp", "Lap") + " " + btn("rs", "Reset") + '</p><ol id="laps"></ol>'),
      BEEP + r"""var run=false,t0=0,acc=0,raf=0,laps=[];function ms(){return acc+(run?performance.now()-t0:0)}function fm(x){return pad(Math.floor(x/60000))+':'+pad(Math.floor(x%60000/1000))+'.'+pad(Math.floor(x%1000/10))}
function tick(){$('d').textContent=fm(ms());raf=requestAnimationFrame(tick)}
$('st').onclick=function(){if(run){acc+=performance.now()-t0;run=false;cancelAnimationFrame(raf);this.textContent='Start';$('d').textContent=fm(acc)}else{t0=performance.now();run=true;this.textContent='Stop';tick()}};
$('lp').onclick=function(){if(!run&&!acc)return;var t=ms();laps.unshift(t);var prev=laps[1]||0;$('laps').innerHTML=laps.map(function(x,i){return'<li>'+fm(x)+' <span style="color:var(--mut)">(+'+fm(x-(laps[i+1]||0))+')</span></li>'}).join('');$('laps').setAttribute('reversed','')};
$('rs').onclick=function(){run=false;cancelAnimationFrame(raf);acc=0;laps=[];$('st').textContent='Start';$('d').textContent='00:00.00';$('laps').innerHTML=''};""", rel=CALC_REL)
jtool("countdown-timer", "Online Countdown Timer – with Alarm Sound", "Countdown Timer", "Set minutes and seconds, press start, and hear an alarm when time is up.",
      bx('<div class="row">' + fld("mi", "Minutes", "number", 5).replace("data-f", "") + fld("se", "Seconds", "number", 0).replace("data-f", "") + '</div><div class="res" id="d" style="font-size:56px;font-family:ui-monospace,monospace;text-align:center;margin:16px 0">05:00</div><p style="text-align:center">' + btn("st", "Start") + " " + btn("rs", "Reset") + '</p>'),
      BEEP + r"""var left=0,run=false,end=0,iv=0;function set(){left=Math.max(0,(parseInt($('mi').value,10)||0)*60+(parseInt($('se').value,10)||0));show(left*1000)}function show(ms){var s=Math.ceil(ms/1000);$('d').textContent=pad(Math.floor(s/60))+':'+pad(s%60);document.title=run?$('d').textContent+' – Timer':'Countdown Timer'}
function stop(){run=false;clearInterval(iv);$('st').textContent='Start'}
$('st').onclick=function(){if(run){left=Math.max(0,end-Date.now())/1000;stop();return}if(!left)set();if(!left)return;run=true;end=Date.now()+left*1000;this.textContent='Pause';iv=setInterval(function(){var r=end-Date.now();if(r<=0){stop();left=0;show(0);beep();setTimeout(beep,1000);setTimeout(beep,2000);return}show(r)},200)};
$('rs').onclick=function(){stop();set()};['mi','se'].forEach(function(i){$(i).addEventListener('input',function(){if(!run)set()})});set();""", rel=CALC_REL)
jtool("pomodoro-timer", "Pomodoro Timer – 25/5 Focus Timer", "Pomodoro Timer", "Work in focused 25-minute sessions with short breaks. A bell rings when each session ends.",
      bx('<p style="text-align:center">' + btn("m25", "Focus 25") + " " + btn("m5", "Short break 5") + " " + btn("m15", "Long break 15") + '</p><div class="res" id="d" style="font-size:64px;font-family:ui-monospace,monospace;text-align:center;margin:16px 0">25:00</div><p style="text-align:center">' + btn("st", "Start") + " " + btn("rs", "Reset") + '</p><p id="n" style="text-align:center;color:var(--mut)">Completed focus sessions: 0</p>'),
      BEEP + r"""var mins=25,left=1500,run=false,end=0,iv=0,done=0;function show(s){s=Math.ceil(s);$('d').textContent=pad(Math.floor(s/60))+':'+pad(s%60);document.title=run?$('d').textContent+' – Pomodoro':'Pomodoro Timer'}
function stop(){run=false;clearInterval(iv);$('st').textContent='Start'}function mode(m){stop();mins=m;left=m*60;show(left)}
$('m25').onclick=function(){mode(25)};$('m5').onclick=function(){mode(5)};$('m15').onclick=function(){mode(15)};
$('st').onclick=function(){if(run){left=(end-Date.now())/1000;stop();return}run=true;end=Date.now()+left*1000;this.textContent='Pause';iv=setInterval(function(){var r=(end-Date.now())/1000;if(r<=0){stop();beep();setTimeout(beep,900);if(mins===25){done++;$('n').textContent='Completed focus sessions: '+done;mode(done%4===0?15:5)}else mode(25);return}show(r)},250)};
$('rs').onclick=function(){mode(mins)};""", extra="<p>The Pomodoro Technique: work 25 minutes, rest 5, and take a longer 15-minute break after four sessions.</p>", rel=CALC_REL)

write("/calculators/", page("Free Online Calculators & Timers", "Percentage, loan, mortgage, age, BMI, tip, time zone calculators and timers. Free and private.", "/calculators/",
      "<h1>Calculators & Timers</h1><p>Free, fast and private. Nothing is stored.</p>" + ad() + '<div class="links">%s</div>' % CALC_REL)); urls.append("/calculators/")
for t_, p_ in CALC_LINKS[:12]: popular.append((t_, p_))
CATS_EXTRA += '<a href="%s/calculators/">Calculators</a>' % PREFIX
