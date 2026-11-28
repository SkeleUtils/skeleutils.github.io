# Niche calculators and small tools (client-side). Loaded by generate.py.
NICHE_LINKS = []; NICHE_G = {}
NJS = r"""function R(a){return '<div class="row">'+a.map(function(r){return '<div class="box" style="flex:1 1 150px;margin:0"><div style="color:var(--mut);font-size:13px">'+r[0]+'</div><div class="res" style="margin:0">'+r[1]+'</div></div>'}).join('')+'</div>'}
function ok(){for(var i=0;i<arguments.length;i++)if(!(arguments[i]>0))return false;return true}
function p2(n){return (n<10?'0':'')+n}
function T(h,m,s){return (h?h+':'+p2(m)+':':m+':')+p2(Math.round(s))}
function TB(h,rows){return '<table style="margin-top:12px"><tr>'+h.map(function(x){return '<th>'+x+'</th>'}).join('')+'</tr>'+rows.map(function(r){return '<tr>'+r.map(function(x){return '<td>'+x+'</td>'}).join('')+'</tr>'}).join('')+'</table>'}
"""
_NOTE_EST = "<p><small>Results are estimates from the standard formula shown above. Check them against your own measurements, packaging or local rules before you buy or build.</small></p>"
def N(grp, slug_, h1, intro, fields, compute, how="", faq=None, js="", title=None):
    NICHE_LINKS.append((h1, "/%s/" % slug_)); NICHE_G.setdefault(grp, []).append((h1, "/%s/" % slug_))
    calc_page(slug_, title or (h1 + " – Free Online Calculator"), h1, intro, fields, compute, extra_js=NJS + js, extra=how + _NOTE_EST, faq=faq, rel=_rel(NICHE_LINKS[-1:] and [] ) if False else "")
F = fld
NOTES_JS = "var NN=['C','C#','D','Eb','E','F','F#','G','Ab','A','Bb','B'];"
NOTE_OPTS = [(i, n) for i, n in enumerate(['C', 'C#', 'D', 'Eb', 'E', 'F', 'F#', 'G', 'Ab', 'A', 'Bb', 'B'])]

# ---- Kitchen & drinks
N("Kitchen & drinks", "sourdough-hydration-calculator", "Sourdough Hydration Calculator", "Work out the true hydration of your dough once the starter's own flour and water are counted, plus baker's percentages.",
  [F("f", "Flour (g)", "number", 500), F("w", "Water (g)", "number", 350), F("s", "Starter (g)", "number", 100), F("h", "Starter hydration (%)", "number", 100), F("t", "Salt (g)", "number", 10)],
  "if(!ok(v.f,v.s+1e-9)&&!ok(v.f))return'';var h=v.h/100,sf=v.s/(1+h),sw=v.s-sf,tf=v.f+sf,tw=v.w+sw;return R([['Total flour',f(tf)+' g'],['Total water',f(tw)+' g'],['True hydration',f(tw/tf*100)+'%'],['Starter as % of flour',f(sf/tf*100)+'%'],['Salt (baker\\'s %)',f(v.t/tf*100)+'%']])",
  "<h2>How it works</h2><p>A starter at 100% hydration is half flour and half water by weight. Split the starter into its flour and water, add them to the flour and water in the recipe, and divide total water by total flour. Baker's percentages express every ingredient as a percentage of total flour.</p>",
  [("What hydration should sourdough be?", "Many home loaves sit around 65 to 78% hydration. Higher hydration gives a more open, stickier dough that is harder to handle.")])
N("Kitchen & drinks", "pizza-dough-calculator", "Pizza Dough Calculator", "Get flour, water, salt and yeast weights for any number of dough balls, from hydration and ball weight.",
  [F("n", "Dough balls", "number", 4), F("w", "Weight per ball (g)", "number", 250), F("h", "Hydration (%)", "number", 62), F("s", "Salt (% of flour)", "number", 2.5), F("y", "Instant yeast (% of flour)", "number", 0.3)],
  "if(!ok(v.n,v.w))return'';var tot=v.n*v.w,fl=tot/(1+v.h/100+v.s/100+v.y/100);return R([['Total dough',f(tot)+' g'],['Flour',f(fl)+' g'],['Water',f(fl*v.h/100)+' g'],['Salt',f(fl*v.s/100)+' g'],['Instant yeast',f(fl*v.y/100)+' g']])",
  "<h2>How it works</h2><p>Every ingredient is a percentage of the flour weight (baker's percentage). Total dough weight equals flour times (1 + water% + salt% + yeast%), so flour is the total divided by that factor.</p>",
  [("Can I use fresh or active dry yeast?", "Roughly, use about 3 times as much fresh yeast and about 1.25 to 1.5 times as much active dry yeast as instant yeast. Packaging advice takes priority.")])
N("Kitchen & drinks", "coffee-brew-ratio-calculator", "Coffee Brew Ratio Calculator", "Find how much water or coffee you need for your preferred ratio, for pour over, French press or drip.",
  [F("r", "Ratio (ml water per 1 g coffee)", "number", 16), F("c", "Coffee (g)", "number", 20), F("w", "Water (ml)", "number", 320)],
  "if(!ok(v.r))return'';return R([['Water for that coffee',ok(v.c)?f(v.c*v.r)+' ml':'—'],['Coffee for that water',ok(v.w)?f(v.w/v.r)+' g':'—'],['Ratio',ok(v.c,v.w)?'1:'+f(v.w/v.c):'—']])",
  "<h2>How it works</h2><p>Brew ratio is water divided by coffee. A ratio of 1:16 means 16 ml (about 16 g) of water for each gram of coffee. Many people use somewhere between 1:15 and 1:17 for filter coffee and tighter ratios for espresso.</p>")
N("Kitchen & drinks", "homebrew-abv-calculator", "Homebrew ABV Calculator", "Estimate alcohol by volume and apparent attenuation from original and final gravity.",
  [F("og", "Original gravity (OG)", "number", 1.05), F("fg", "Final gravity (FG)", "number", 1.01)],
  "if(!(v.og>1&&v.fg>=0.98&&v.og>=v.fg))return'';return R([['ABV',f((v.og-v.fg)*131.25)+'%'],['Apparent attenuation',f((v.og-v.fg)/(v.og-1)*100)+'%']])",
  "<h2>How it works</h2><p>The common approximation is ABV = (OG - FG) x 131.25. It works well for typical beer gravities and is less accurate for very strong brews.</p>")

# ---- Home & garden
N("Home & garden", "paint-calculator", "Paint Calculator", "Estimate how many litres of paint a room needs from its size, doors, windows and coats.",
  [F("l", "Room length (m)", "number", 4), F("w", "Room width (m)", "number", 3.5), F("h", "Wall height (m)", "number", 2.5), F("d", "Doors", "number", 1), F("n", "Windows", "number", 1), F("k", "Coats", "number", 2), F("cv", "Coverage (m² per litre)", "number", 10),
   F("c", "Paint the ceiling?", "select", "0", opts=[("0", "No"), ("1", "Yes")])],
  "if(!ok(v.l,v.w,v.h,v.cv))return'';var a=2*(v.l+v.w)*v.h-v.d*1.9-v.n*1.4;if(v.c==='1')a+=v.l*v.w;a=Math.max(a,0);var L=a*v.k/v.cv;return R([['Area to paint',f(a)+' m²'],['Paint needed',f(L)+' L'],['In US gallons',f(L/3.785411784)+' gal']])",
  "<h2>How it works</h2><p>Wall area is the room perimeter times height, minus 1.9 m² per door and 1.4 m² per window (typical sizes). Litres = area x coats / coverage. Check the coverage printed on the tin; it varies by paint and surface.</p>")
N("Home & garden", "concrete-slab-calculator", "Concrete Slab Calculator", "Work out the cubic metres or cubic yards of concrete for a slab, with an allowance for waste.",
  [F("l", "Length (m)", "number", 4), F("w", "Width (m)", "number", 3), F("t", "Thickness (cm)", "number", 10), F("x", "Extra for waste (%)", "number", 10)],
  "if(!ok(v.l,v.w,v.t))return'';var m=v.l*v.w*v.t/100*(1+(v.x||0)/100);return R([['Volume',f(m)+' m³'],['Cubic yards',f(m*1.307950619)+' yd³'],['Approx. weight',f(m*2400)+' kg']])",
  "<h2>How it works</h2><p>Volume = length x width x thickness, plus a waste allowance. Weight assumes about 2,400 kg per cubic metre for normal concrete.</p>")
N("Home & garden", "mulch-and-gravel-calculator", "Mulch and Gravel Calculator", "Find the volume of mulch, soil or gravel for a bed and how many bags to buy.",
  [F("a", "Area (m²)", "number", 10), F("d", "Depth (cm)", "number", 5), F("b", "Bag size (litres)", "number", 50)],
  "if(!ok(v.a,v.d))return'';var L=v.a*v.d*10;return R([['Volume',f(L)+' L'],['In m³',f(L/1000)+' m³'],['Bags',ok(v.b)?Math.ceil(L/v.b)+' bags':'—']])",
  "<h2>How it works</h2><p>1 m² at 1 cm deep is 10 litres, so litres = area x depth in cm x 10. Bags are rounded up.</p>")
N("Home & garden", "tile-calculator", "Tile Calculator", "Calculate how many tiles a floor or wall needs, including a waste allowance.",
  [F("l", "Area length (m)", "number", 4), F("w", "Area width (m)", "number", 3), F("tl", "Tile length (cm)", "number", 30), F("tw", "Tile width (cm)", "number", 30), F("x", "Waste (%)", "number", 10), F("pb", "Tiles per box (optional)", "number", "")],
  "if(!ok(v.l,v.w,v.tl,v.tw))return'';var a=v.l*v.w,n=Math.ceil(a/(v.tl*v.tw/10000)*(1+(v.x||0)/100));return R([['Area',f(a)+' m²'],['Tiles to buy',n],['Boxes',ok(v.pb)?Math.ceil(n/v.pb):'—']])",
  "<h2>How it works</h2><p>Tiles = area / tile area, plus waste for cuts and breakages (10% is common for straight layouts, more for diagonal or patterned ones). Grout joints are ignored.</p>")
N("Home & garden", "fence-post-calculator", "Fence Post Calculator", "Count the posts and panels for a straight fence run from its length and spacing.",
  [F("l", "Fence length (m)", "number", 20), F("s", "Post spacing (m)", "number", 2.4)],
  "if(!ok(v.l,v.s))return'';var p=Math.ceil(v.l/v.s);return R([['Panels / spans',p],['Posts (straight run)',p+1],['Actual spacing',f(v.l/p)+' m']])",
  "<h2>How it works</h2><p>Spans = length / spacing, rounded up. A straight run needs one more post than spans. Corners and gates change the count.</p>")
N("Home & garden", "stair-calculator", "Stair Calculator", "Split a total rise into equal steps and get the riser height, tread depth and total run.",
  [F("h", "Total rise (cm)", "number", 270), F("r", "Target riser height (cm)", "number", 17.5)],
  "if(!ok(v.h,v.r))return'';var n=Math.max(1,Math.round(v.h/v.r)),R1=v.h/n,T1=63-2*R1;return R([['Number of risers',n],['Riser height',f(R1)+' cm'],['Tread depth',T1>0?f(T1)+' cm':'—'],['Total run',T1>0?f((n-1)*T1)+' cm':'—']])",
  "<h2>How it works</h2><p>The rise is divided into equal risers. Tread depth uses the common comfort rule of thumb 2 x riser + tread = about 63 cm. Building codes set limits on riser and tread sizes that differ by country, so check yours before building.</p>")
N("Home & garden", "pool-volume-calculator", "Pool Volume Calculator", "Estimate the water volume of a rectangular or round pool with a sloping floor.",
  [F("sh", "Shape", "select", "r", opts=[("r", "Rectangular"), ("c", "Round")]), F("l", "Length or diameter (m)", "number", 8), F("w", "Width (m, rectangular only)", "number", 4), F("d1", "Shallow depth (m)", "number", 1), F("d2", "Deep depth (m)", "number", 1.8)],
  "if(!ok(v.l,v.d1,v.d2))return'';var d=(v.d1+v.d2)/2,m;if(v.sh==='c'){m=Math.PI*Math.pow(v.l/2,2)*d}else{if(!ok(v.w))return'';m=v.l*v.w*d}return R([['Volume',f(m)+' m³'],['Litres',f(m*1000)],['US gallons',f(m*264.172052)]])",
  "<h2>How it works</h2><p>Volume = surface area x average depth. For a floor that slopes evenly, the average depth is the mean of the shallow and deep ends.</p>")
N("Home & garden", "aquarium-volume-calculator", "Aquarium Volume Calculator", "Convert tank dimensions into litres, US gallons, UK gallons and water weight.",
  [F("l", "Length (cm)", "number", 60), F("w", "Width (cm)", "number", 30), F("h", "Height (cm)", "number", 36), F("p", "Filled to (%)", "number", 90)],
  "if(!ok(v.l,v.w,v.h))return'';var L=v.l*v.w*v.h/1000,A=L*(v.p||100)/100;return R([['Tank volume',f(L)+' L'],['Water at fill level',f(A)+' L'],['US gallons',f(A/3.785411784)],['UK gallons',f(A/4.54609)],['Water weight',f(A)+' kg']])",
  "<h2>How it works</h2><p>Litres = length x width x height in cm / 1,000. Decor and substrate displace water, so real capacity is a bit lower than this estimate. Water weighs about 1 kg per litre; the glass and stand add more.</p>")

# ---- Sport & outdoors
N("Sport & outdoors", "running-pace-calculator", "Running Pace Calculator", "Turn a distance and finishing time into pace per km, pace per mile and speed.",
  [F("d", "Distance", "number", 10), F("u", "Unit", "select", "km", opts=[("km", "km"), ("mi", "miles")]), F("h", "Hours", "number", 0), F("m", "Minutes", "number", 50), F("s", "Seconds", "number", 0)],
  "var t=(v.h||0)*3600+(v.m||0)*60+(v.s||0),km=v.u==='mi'?v.d*1.609344:v.d;if(!ok(km,t))return'';var pk=t/km,pm=pk*1.609344;function pp(x){return Math.floor(x/60)+':'+p2(Math.round(x%60)===60?0:Math.round(x%60))}return R([['Pace per km',pp(pk)],['Pace per mile',pp(pm)],['Speed',f(km/(t/3600))+' km/h'],['Speed',f(km/1.609344/(t/3600))+' mph']])",
  "<h2>How it works</h2><p>Pace is time divided by distance. One mile is 1.609344 km.</p>")
N("Sport & outdoors", "race-time-predictor", "Race Time Predictor", "Predict your time for other race distances from one recent result using the Riegel formula.",
  [F("d", "Known distance", "select", "10", opts=[("1.609344", "1 mile"), ("5", "5K"), ("10", "10K"), ("21.0975", "Half marathon"), ("42.195", "Marathon")]), F("h", "Hours", "number", 0), F("m", "Minutes", "number", 50), F("s", "Seconds", "number", 0)],
  "var t=(v.h||0)*3600+(v.m||0)*60+(v.s||0),d=parseFloat(v.d);if(!ok(t,d))return'';var D=[['1 mile',1.609344],['5K',5],['10K',10],['Half marathon',21.0975],['Marathon',42.195]];return TB(['Distance','Predicted time','Pace per km'],D.map(function(x){var T2=t*Math.pow(x[1]/d,1.06);return [x[0],T(Math.floor(T2/3600),Math.floor(T2%3600/60),T2%60),Math.floor(T2/x[1]/60)+':'+p2(Math.round(T2/x[1]%60))]}))",
  "<h2>How it works</h2><p>Riegel's formula is T2 = T1 x (D2 / D1)^1.06. It works best for distances not far apart (5K to half marathon) and for runners with training suited to the longer distance. A marathon prediction from a 5K is usually optimistic.</p>")
N("Sport & outdoors", "bike-gear-speed-calculator", "Bike Gear Speed Calculator", "See your speed for any chainring, cog and cadence, plus the gear ratio.",
  [F("cr", "Chainring teeth", "number", 50), F("cg", "Cog teeth", "number", 17), F("cd", "Cadence (rpm)", "number", 90), F("wc", "Wheel circumference (mm)", "number", 2105)],
  "if(!ok(v.cr,v.cg,v.cd,v.wc))return'';var gr=v.cr/v.cg,kmh=gr*v.cd*v.wc/1000*60/1000;return R([['Gear ratio',f(gr)],['Speed',f(kmh)+' km/h'],['Speed',f(kmh/1.609344)+' mph'],['Distance per pedal turn',f(gr*v.wc/1000)+' m']])",
  "<h2>How it works</h2><p>Gear ratio = chainring teeth / cog teeth. Speed = ratio x cadence x wheel circumference. Typical circumferences are roughly 2,100 mm for 700x25c, 2,136 mm for 700x28c and 2,290 mm for 29x2.1; measure your own wheel for best accuracy.</p>")
N("Sport & outdoors", "tire-size-comparison-calculator", "Tire Size Comparison Calculator", "Compare two tire sizes and see the speedometer error when you switch.",
  [F("w1", "Current width (mm)", "number", 205), F("a1", "Current aspect (%)", "number", 55), F("r1", "Current rim (in)", "number", 16), F("w2", "New width (mm)", "number", 225), F("a2", "New aspect (%)", "number", 45), F("r2", "New rim (in)", "number", 17)],
  "if(!ok(v.w1,v.a1,v.r1,v.w2,v.a2,v.r2))return'';var d1=v.r1*25.4+2*v.w1*v.a1/100,d2=v.r2*25.4+2*v.w2*v.a2/100,r=d2/d1;return R([['Current diameter',f(d1)+' mm'],['New diameter',f(d2)+' mm'],['Difference',f((r-1)*100)+'%'],['Speedo shows 100 km/h, actual',f(100*r)+' km/h'],['Speedo shows 60 mph, actual',f(60*r)+' mph']])",
  "<h2>How it works</h2><p>Diameter = rim diameter + 2 x sidewall, where sidewall = width x aspect ratio / 100. A larger new diameter means you travel faster than the speedometer shows. Also check load rating and clearance for any new size.</p>")
N("Sport & outdoors", "knitting-gauge-calculator", "Knitting Gauge Calculator", "Convert your gauge into stitches to cast on and rows to knit for a target size.",
  [F("sg", "Stitches per 10 cm", "number", 20), F("rg", "Rows per 10 cm", "number", 28), F("w", "Target width (cm)", "number", 50), F("l", "Target length (cm)", "number", 60)],
  "if(!ok(v.sg,v.w))return'';return R([['Stitches to cast on',Math.round(v.w*v.sg/10)],['Rows for length',ok(v.rg,v.l)?Math.round(v.l*v.rg/10):'—']])",
  "<h2>How it works</h2><p>Stitches = target width x stitches per cm. Knit and measure a gauge swatch first, and round the cast-on to match your stitch pattern repeat.</p>")

# ---- Electronics & science
N("Electronics & science", "ohms-law-calculator", "Ohm's Law Calculator", "Fill in any two of voltage, current, resistance and power and get the other two.",
  [F("V", "Voltage (V)", "number", ""), F("I", "Current (A)", "number", ""), F("Rr", "Resistance (Ω)", "number", ""), F("P", "Power (W)", "number", "")],
  "var V=v.V,I=v.I,Rr=v.Rr,P=v.P,n=[V,I,Rr,P].filter(function(x){return isFinite(x)}).length;if(n<2)return'<p>Enter any two values.</p>';if(isFinite(V)&&isFinite(I)){Rr=V/I;P=V*I}else if(isFinite(V)&&isFinite(Rr)){I=V/Rr;P=V*V/Rr}else if(isFinite(V)&&isFinite(P)){I=P/V;Rr=V*V/P}else if(isFinite(I)&&isFinite(Rr)){V=I*Rr;P=I*I*Rr}else if(isFinite(I)&&isFinite(P)){V=P/I;Rr=P/(I*I)}else{V=Math.sqrt(P*Rr);I=Math.sqrt(P/Rr)}return R([['Voltage',f(V)+' V'],['Current',f(I)+' A'],['Resistance',f(Rr)+' Ω'],['Power',f(P)+' W']])",
  "<h2>The formulas</h2><p>V = I x R, P = V x I. Combining them gives P = I² x R and P = V² / R.</p>")
N("Electronics & science", "led-resistor-calculator", "LED Resistor Calculator", "Find the series resistor for an LED and the nearest standard E12 value.",
  [F("vs", "Supply voltage (V)", "number", 5), F("vf", "LED forward voltage (V)", "number", 2), F("i", "LED current (mA)", "number", 20)],
  "if(!ok(v.vs,v.vf,v.i)||v.vs<=v.vf)return'<p>Supply voltage must be higher than the LED forward voltage.</p>';var r=(v.vs-v.vf)/(v.i/1000),E=[10,12,15,18,22,27,33,39,47,56,68,82],best=null;for(var d=1;d<=1e6&&!best;d*=10)for(var k=0;k<E.length;k++){var x=E[k]*d/10;if(x>=r){best=x;break}}var pw=Math.pow(v.i/1000,2)*(best||r)*1000;return R([['Exact resistor',f(r)+' Ω'],['Next E12 value up',best?f(best)+' Ω':'—'],['Power in resistor',f(pw)+' mW']])",
  "<h2>How it works</h2><p>R = (supply voltage - LED forward voltage) / current. Rounding up to the next standard value keeps current at or below the target. Use a resistor rated for at least twice the power shown.</p>")
N("Electronics & science", "resistor-color-code-calculator", "Resistor Color Code Calculator", "Read the value and tolerance of a 4-band or 5-band resistor from its colors.",
  [F("n", "Bands", "select", "4", opts=[("4", "4 bands"), ("5", "5 bands")]), F("a", "Band 1", "select", "1", opts=[(i, c) for i, c in enumerate(["Black", "Brown", "Red", "Orange", "Yellow", "Green", "Blue", "Violet", "Grey", "White"])]),
   F("b", "Band 2", "select", "0", opts=[(i, c) for i, c in enumerate(["Black", "Brown", "Red", "Orange", "Yellow", "Green", "Blue", "Violet", "Grey", "White"])]),
   F("c", "Band 3 (5-band only)", "select", "0", opts=[(i, c) for i, c in enumerate(["Black", "Brown", "Red", "Orange", "Yellow", "Green", "Blue", "Violet", "Grey", "White"])]),
   F("m", "Multiplier", "select", "2", opts=[("0", "Black ×1"), ("1", "Brown ×10"), ("2", "Red ×100"), ("3", "Orange ×1k"), ("4", "Yellow ×10k"), ("5", "Green ×100k"), ("6", "Blue ×1M"), ("7", "Violet ×10M"), ("-1", "Gold ×0.1"), ("-2", "Silver ×0.01")]),
   F("t", "Tolerance", "select", "5", opts=[("1", "Brown ±1%"), ("2", "Red ±2%"), ("0.5", "Green ±0.5%"), ("0.25", "Blue ±0.25%"), ("0.1", "Violet ±0.1%"), ("5", "Gold ±5%"), ("10", "Silver ±10%")])],
  "var d=v.n==='5'?(+v.a)*100+(+v.b)*10+(+v.c):(+v.a)*10+(+v.b),val=d*Math.pow(10,+v.m),s=val>=1e6?f(val/1e6)+' MΩ':val>=1e3?f(val/1e3)+' kΩ':f(val)+' Ω';return R([['Resistance',s],['Tolerance','±'+v.t+'%'],['Range',f(val*(1-v.t/100))+' to '+f(val*(1+v.t/100))+' Ω']])",
  "<h2>How it works</h2><p>The first two (or three) bands are digits, the next is the multiplier power of ten and the last is tolerance. Black 0, brown 1, red 2, orange 3, yellow 4, green 5, blue 6, violet 7, grey 8, white 9.</p>")
N("Electronics & science", "battery-runtime-calculator", "Battery Runtime Calculator", "Estimate how long a battery lasts for a given load, including efficiency losses.",
  [F("c", "Capacity", "number", 10000), F("cu", "Capacity unit", "select", "mah", opts=[("mah", "mAh"), ("ah", "Ah"), ("wh", "Wh")]), F("vv", "Battery voltage (V)", "number", 3.7), F("p", "Load (W)", "number", 5), F("e", "Usable (efficiency × depth) %", "number", 80)],
  "if(!ok(v.c,v.p,v.e))return'';var wh=v.cu==='wh'?v.c:v.cu==='ah'?v.c*v.vv:v.c*v.vv/1000;if(!ok(wh))return'';var h=wh*v.e/100/v.p;return R([['Battery energy',f(wh)+' Wh'],['Runtime',f(h)+' hours'],['In hours and minutes',Math.floor(h)+' h '+Math.round(h%1*60)+' min']])",
  "<h2>How it works</h2><p>Energy in Wh = Ah x volts (or mAh x volts / 1000). Runtime = usable energy / load. Real runtime drops with age, cold and high loads.</p>")
N("Electronics & science", "decibel-calculator", "Decibel Calculator", "Add two sound levels together and see how a level drops with distance from a point source.",
  [F("a", "Source 1 (dB)", "number", 80), F("b", "Source 2 (dB)", "number", 80), F("l1", "Level at distance 1 (dB)", "number", 90), F("d1", "Distance 1 (m)", "number", 1), F("d2", "Distance 2 (m)", "number", 10)],
  "var s=isFinite(v.a)&&isFinite(v.b)?10*Math.log10(Math.pow(10,v.a/10)+Math.pow(10,v.b/10)):NaN,l2=ok(v.d1,v.d2)?v.l1-20*Math.log10(v.d2/v.d1):NaN;return R([['Two sources combined',isFinite(s)?f(s)+' dB':'—'],['Level at distance 2',isFinite(l2)?f(l2)+' dB':'—']])",
  "<h2>How it works</h2><p>Decibels are logarithmic, so levels are added as powers: 10 x log10(10^(L1/10) + 10^(L2/10)). Two equal sources add about 3 dB. In free space, a point source falls by 20 x log10(d2 / d1), about 6 dB per doubling of distance. Rooms and obstacles change this.</p>")
N("Electronics & science", "half-life-calculator", "Half-Life Calculator", "Find how much of a substance remains after a time, or how long until a given percentage is left.",
  [F("n", "Starting amount", "number", 100), F("h", "Half-life", "number", 5), F("t", "Elapsed time (same unit)", "number", 12), F("x", "Percent remaining to reach", "number", 10)],
  "if(!ok(v.n,v.h))return'';var rem=v.n*Math.pow(0.5,(v.t||0)/v.h);return R([['Remaining',f(rem)],['Fraction left',f(rem/v.n*100)+'%'],['Half-lives elapsed',f((v.t||0)/v.h)],['Time to reach '+(v.x||0)+'%',ok(v.x)&&v.x<=100?f(v.h*Math.log(100/v.x)/Math.log(2)):'—']])",
  "<h2>How it works</h2><p>N = N0 x (1/2)^(t / half-life). Time to reach a fraction p is half-life x log2(1 / p).</p>")
N("Electronics & science", "dew-point-calculator", "Dew Point Calculator", "Calculate the dew point from air temperature and relative humidity.",
  [F("t", "Temperature (°C)", "number", 25), F("h", "Relative humidity (%)", "number", 60)],
  "if(!(v.h>0&&v.h<=100)||!isFinite(v.t))return'';var a=17.62,b=243.12,g=Math.log(v.h/100)+a*v.t/(b+v.t),d=b*g/(a-g);return R([['Dew point',f(d)+' °C'],['Dew point',f(d*9/5+32)+' °F'],['Gap to temperature',f(v.t-d)+' °C']])",
  "<h2>How it works</h2><p>This uses the Magnus formula with a = 17.62 and b = 243.12 (valid roughly from -45 to 60 °C). A dew point close to the air temperature means the air feels humid and condensation is likely.</p>")
N("Electronics & science", "wind-chill-calculator", "Wind Chill Calculator", "Find the wind chill temperature from air temperature and wind speed (US National Weather Service formula).",
  [F("t", "Temperature (°C)", "number", -5), F("w", "Wind speed (km/h)", "number", 25)],
  "var F1=v.t*9/5+32,mph=v.w/1.609344;if(!isFinite(F1)||!(mph>0))return'';if(F1>50||mph<=3)return'<p>Wind chill is only defined for temperatures at or below 10 °C (50 °F) and winds above about 4.8 km/h (3 mph).</p>';var wc=35.74+0.6215*F1-35.75*Math.pow(mph,0.16)+0.4275*F1*Math.pow(mph,0.16);return R([['Wind chill',f((wc-32)*5/9)+' °C'],['Wind chill',f(wc)+' °F'],['Feels colder by',f(v.t-(wc-32)*5/9)+' °C']])",
  "<h2>How it works</h2><p>The NWS formula is WC = 35.74 + 0.6215T - 35.75 V^0.16 + 0.4275 T V^0.16 with T in °F and V in mph. It is defined for T up to 50 °F and wind above 3 mph.</p>")

# ---- Music
N("Music", "note-frequency-calculator", "Note Frequency Calculator", "Get the frequency, MIDI number and wavelength of any note, with an adjustable A4 reference.",
  [F("n", "Note", "select", "9", opts=NOTE_OPTS), F("oc", "Octave", "number", 4), F("a", "A4 reference (Hz)", "number", 440)],
  "if(!ok(v.a)||!isFinite(v.oc))return'';var m=12*(v.oc+1)+(+v.n),hz=v.a*Math.pow(2,(m-69)/12);return R([['Frequency',f(hz)+' Hz'],['MIDI note',m],['Period',f(1000/hz)+' ms'],['Wavelength in air',f(343/hz)+' m']])",
  "<h2>How it works</h2><p>In equal temperament, f = A4 x 2^((n - 69) / 12) where n is the MIDI note number (A4 = 69). Wavelength uses 343 m/s for the speed of sound at about 20 °C.</p>", js=NOTES_JS)
N("Music", "capo-calculator", "Capo Calculator", "Find the key you sound in when you play a chord shape with a capo, and the chord shapes needed for a target key.",
  [F("s", "Chord shape key", "select", "7", opts=NOTE_OPTS), F("c", "Capo fret", "number", 3), F("k", "Song key you want", "select", "10", opts=NOTE_OPTS)],
  "if(!isFinite(v.c))return'';var s=+v.s,c=Math.round(v.c),I=[0,5,7],snd=(s+c)%12,sh=((+v.k-c)%12+12)%12;return R([['Sounding key',NN[snd]]])+TB(['Degree','Shape you play','Sounds as'],[['I',NN[s],NN[snd]],['IV',NN[(s+5)%12],NN[(snd+5)%12]],['V',NN[(s+7)%12],NN[(snd+7)%12]]])+'<p>To sound in <b>'+NN[+v.k]+'</b> with a capo on fret '+c+', play shapes in <b>'+NN[sh]+'</b>.</p>'",
  "<h2>How it works</h2><p>Each capo fret raises every open chord by one semitone. The sounding key is the shape key plus the capo fret, counted in semitones. Flats are used for black-key names.</p>", js=NOTES_JS)
N("Music", "guitar-fret-spacing-calculator", "Guitar Fret Spacing Calculator", "Calculate fret positions from a scale length for building or checking a fretboard.",
  [F("l", "Scale length (mm)", "number", 648), F("n", "Number of frets", "number", 22)],
  "if(!ok(v.l,v.n))return'';var r=[],n=Math.min(Math.round(v.n),36);for(var i=1;i<=n;i++){var d=v.l-v.l/Math.pow(2,i/12);r.push([i,f(d),f(d/25.4)])}return TB(['Fret','Distance from nut (mm)','Distance from nut (in)'],r)",
  "<h2>How it works</h2><p>The distance from the nut to fret n is L - L / 2^(n/12), where L is the scale length. The 12th fret is at exactly half of L. Luthiers often add a small compensation at the saddle for intonation, which is not included here.</p>")

# ---- Everyday
N("Everyday", "book-reading-time-calculator", "Book Reading Time Calculator", "Estimate how long a book takes to read and how many days it will take at your daily reading time.",
  [F("p", "Pages", "number", 320), F("wp", "Words per page", "number", 300), F("w", "Reading speed (words/min)", "number", 240), F("m", "Minutes you read per day", "number", 30)],
  "if(!ok(v.p,v.wp,v.w))return'';var mins=v.p*v.wp/v.w;return R([['Total reading time',Math.floor(mins/60)+' h '+Math.round(mins%60)+' min'],['Words',f(v.p*v.wp)],['Days to finish',ok(v.m)?Math.ceil(mins/v.m)+' days':'—']])",
  "<h2>How it works</h2><p>Time = total words / words per minute. Typical adult silent reading speeds are often quoted around 200 to 260 words per minute for non-fiction and vary a lot by person and text. A paperback page holds roughly 250 to 350 words.</p>")
N("Everyday", "screen-time-life-calculator", "Screen Time Life Calculator", "See how much of a year, and of your remaining life, your daily screen time adds up to.",
  [F("h", "Screen hours per day", "number", 5), F("a", "Your age", "number", 30), F("e", "Age to plan to", "number", 80), F("wk", "Waking hours per day", "number", 16)],
  "if(!ok(v.h,v.wk)||!(v.e>v.a))return'';var yrs=v.e-v.a,hy=v.h*365,tot=hy*yrs;return R([['Hours per year',f(hy)+' h'],['Full days per year',f(hy/24)],['Over the next '+f(yrs)+' years',f(tot/24/365)+' years non-stop'],['Share of waking time',f(v.h/v.wk*100)+'%']])",
  "<h2>How it works</h2><p>Hours per year = daily hours x 365. Years of non-stop screen time = total hours / 8,760 (hours in a year). This is a simple multiplication meant to give perspective, not a judgment.</p>")
N("Everyday", "sleep-cycle-calculator", "Sleep Cycle Calculator", "Find bedtimes or wake-up times that line up with 90-minute sleep cycles.",
  [F("w", "I want to wake at", "time", "07:00"), F("b", "Or I go to bed at", "time", "23:00"), F("f", "Minutes to fall asleep", "number", 15)],
  "function parse(s){var m=/^(\\d+):(\\d+)/.exec(s||'');return m?(+m[1])*60+(+m[2]):NaN}function fmt(x){x=((x%1440)+1440)%1440;return p2(Math.floor(x/60))+':'+p2(Math.round(x%60))}var fa=v.f||0,w=parse(v.w),b=parse(v.b),h='';if(isFinite(w)){h+='<h3>Go to sleep at</h3>'+R([6,5,4].map(function(c){return [c+' cycles ('+f(c*1.5)+' h)',fmt(w-fa-c*90)]}))}if(isFinite(b)){h+='<h3>Wake up at</h3>'+R([4,5,6].map(function(c){return [c+' cycles ('+f(c*1.5)+' h)',fmt(b+fa+c*90)]}))}return h",
  "<h2>How it works</h2><p>Sleep moves through stages in cycles that average roughly 90 minutes, but cycle length varies between people and through the night. Treat the times as a starting point, not medical advice. If you are persistently tired, speak to a health professional.</p>")
N("Everyday", "dnd-dice-probability-calculator", "Dice Probability Calculator", "Chance of reaching a target total with any dice roll, including advantage and disadvantage (D&D style).",
  [F("n", "Number of dice", "number", 1), F("s", "Sides per die", "number", 20), F("m", "Modifier", "number", 5), F("t", "Target total (at least)", "number", 15)],
  "var n=Math.round(v.n),s=Math.round(v.s);if(!ok(n,s)||n>50||s>1000||!isFinite(v.t))return'';var d=[1];for(var i=0;i<n;i++){var nd=new Array(d.length+s).fill(0);for(var a=0;a<d.length;a++)for(var k=1;k<=s;k++)nd[a+k]+=d[a]/s;d=nd}var need=v.t-(v.m||0),p=0;for(var x=0;x<d.length;x++)if(x>=need)p+=d[x];p=Math.min(1,Math.max(0,p));return R([['Normal roll',f(p*100)+'%'],['With advantage',f((1-(1-p)*(1-p))*100)+'%'],['With disadvantage',f(p*p*100)+'%'],['Average total',f(n*(s+1)/2+(v.m||0))]])",
  "<h2>How it works</h2><p>The tool convolves the distribution of each die to get the exact probability of every total. Advantage rolls the whole expression twice and keeps the higher result: P = 1 - (1 - p)². Disadvantage keeps the lower: P = p².</p>")
N("Everyday", "words-per-minute-calculator", "Words Per Minute Calculator", "Work out your typing speed in words per minute from the words typed, time taken and errors.",
  [F("w", "Words typed", "number", 250), F("m", "Minutes", "number", 5), F("s", "Extra seconds", "number", 0), F("e", "Uncorrected errors", "number", 5)],
  "var t=(v.m||0)+(v.s||0)/60;if(!ok(v.w,t))return'';var g=v.w/t,n=Math.max(0,(v.w-(v.e||0))/t);return R([['Gross WPM',f(g)],['Net WPM',f(n)],['Accuracy',f(Math.max(0,(v.w-(v.e||0))/v.w*100))+'%']])",
  "<h2>How it works</h2><p>Gross WPM = words / minutes. Net WPM subtracts uncorrected errors. A word is typically counted as 5 characters when typing tests measure speed.</p>")
N("Everyday", "nato-phonetic-alphabet-converter", "NATO Phonetic Alphabet Converter", "Spell any text out in the NATO phonetic alphabet (Alfa, Bravo, Charlie…) for calls and radios.",
  [F("t", "Text", "textarea", "Hello 42")],
  "var M={a:'Alfa',b:'Bravo',c:'Charlie',d:'Delta',e:'Echo',f:'Foxtrot',g:'Golf',h:'Hotel',i:'India',j:'Juliett',k:'Kilo',l:'Lima',m:'Mike',n:'November',o:'Oscar',p:'Papa',q:'Quebec',r:'Romeo',s:'Sierra',t:'Tango',u:'Uniform',v:'Victor',w:'Whiskey',x:'X-ray',y:'Yankee',z:'Zulu','0':'Zero','1':'One','2':'Two','3':'Three','4':'Four','5':'Five','6':'Six','7':'Seven','8':'Eight','9':'Niner'};var o=[],s=String(v.t||'');for(var i=0;i<s.length;i++){var c=s[i].toLowerCase();if(M[c])o.push(M[c]);else if(c===' ')o.push('/')}return '<div class=\"res\" style=\"font-size:20px;line-height:1.6\">'+o.join(' ').replace(/</g,'&lt;')+'</div>'",
  "<h2>The alphabet</h2><p>The NATO (ICAO) spelling alphabet uses Alfa, Bravo, Charlie, Delta, Echo, Foxtrot, Golf, Hotel, India, Juliett, Kilo, Lima, Mike, November, Oscar, Papa, Quebec, Romeo, Sierra, Tango, Uniform, Victor, Whiskey, X-ray, Yankee and Zulu. Spaces are shown as a slash.</p>")

_GROUPS = ["Kitchen & drinks", "Home & garden", "Sport & outdoors", "Electronics & science", "Music", "Everyday"]
NICHE_REL = _rel([NICHE_LINKS[i] for i in (0, 4, 11, 13, 17, 23, 26, 28)])
dpage("/niche-tools/", "Niche Calculators & Hobby Tools – Sourdough, Pace, Ohm's Law & More", "Niche tools", "Calculators for the things people actually search for: baking, brewing, home projects, running, electronics, music and everyday life. Free and private.",
      "".join("<h2>%s</h2><div class='links'>%s</div>" % (esc(g), "".join("<a href='%s%s'>%s</a>" % (PREFIX, p, esc(t)) for t, p in NICHE_G[g])) for g in _GROUPS if g in NICHE_G) + ad(), rel=NICHE_REL)
