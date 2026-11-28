# Music theory, music, art, game dev and gaming tools. Loaded by generate.py.
LET = "CDEFGAB"; NPC = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
ROOTS = [("C", 0), ("C", 1), ("D", 0), ("E", -1), ("E", 0), ("F", 0), ("F", 1), ("G", 0), ("A", -1), ("A", 0), ("B", -1), ("B", 0)]
def acc(n): return {0: "", 1: "♯", -1: "♭", 2: "𝄪", -2: "𝄫"}[n]
def acc_a(n): return {0: "", 1: "-sharp", -1: "-flat"}[n]
def rname(r): return r[0] + acc(r[1])
def rslug(r): return r[0].lower() + acc_a(r[1])
def spell(root, degs):
    out = []; rpc = (NPC[root[0]] + root[1]) % 12
    for d, semi in degs:
        L = LET[(LET.index(root[0]) + d - 1) % 7]
        a = ((rpc + semi - NPC[L] + 6) % 12) - 6
        if abs(a) > 2: return None
        out.append(L + acc(a))
    return out
SCALES = [("major", "Major", [(1, 0), (2, 2), (3, 4), (4, 5), (5, 7), (6, 9), (7, 11)], "Ionian mode; the familiar do-re-mi scale. Pattern: whole, whole, half, whole, whole, whole, half."),
          ("natural-minor", "Natural Minor", [(1, 0), (2, 2), (3, 3), (4, 5), (5, 7), (6, 8), (7, 10)], "The Aeolian mode and the relative minor of the major scale a minor third above. Pattern: W H W W H W W."),
          ("harmonic-minor", "Harmonic Minor", [(1, 0), (2, 2), (3, 3), (4, 5), (5, 7), (6, 8), (7, 11)], "Natural minor with a raised 7th, giving a leading tone and an augmented second between degrees 6 and 7."),
          ("melodic-minor", "Melodic Minor (ascending)", [(1, 0), (2, 2), (3, 3), (4, 5), (5, 7), (6, 9), (7, 11)], "Minor scale with raised 6th and 7th when ascending. Classical practice descends as natural minor."),
          ("dorian", "Dorian Mode", [(1, 0), (2, 2), (3, 3), (4, 5), (5, 7), (6, 9), (7, 10)], "Minor-sounding mode with a raised 6th. Pattern: W H W W W H W."),
          ("phrygian", "Phrygian Mode", [(1, 0), (2, 1), (3, 3), (4, 5), (5, 7), (6, 8), (7, 10)], "Minor-sounding mode with a lowered 2nd. Pattern: H W W W H W W."),
          ("lydian", "Lydian Mode", [(1, 0), (2, 2), (3, 4), (4, 6), (5, 7), (6, 9), (7, 11)], "Major-sounding mode with a raised 4th. Pattern: W W W H W W H."),
          ("mixolydian", "Mixolydian Mode", [(1, 0), (2, 2), (3, 4), (4, 5), (5, 7), (6, 9), (7, 10)], "Major-sounding mode with a lowered 7th. Pattern: W W H W W H W."),
          ("locrian", "Locrian Mode", [(1, 0), (2, 1), (3, 3), (4, 5), (5, 6), (6, 8), (7, 10)], "Diminished-sounding mode with a lowered 2nd and 5th. Pattern: H W W H W W W."),
          ("major-pentatonic", "Major Pentatonic", [(1, 0), (2, 2), (3, 4), (5, 7), (6, 9)], "Five-note scale: degrees 1, 2, 3, 5, 6 of the major scale. Common in folk, rock and pop melodies."),
          ("minor-pentatonic", "Minor Pentatonic", [(1, 0), (3, 3), (4, 5), (5, 7), (7, 10)], "Five-note scale: degrees 1, ♭3, 4, 5, ♭7. A staple of blues and rock guitar."),
          ("blues", "Blues Scale", [(1, 0), (3, 3), (4, 5), (5, 6), (5, 7), (7, 10)], "Minor pentatonic plus the ♭5 'blue note'.")]
SCALE_LINKS = []; CHORD_LINKS = []
SC_BY = {}
for sk, sn, degs, blurb in SCALES:
    for r in ROOTS:
        n = spell(r, degs) if sk != "blues" else None
        if sk == "blues":
            base = spell(r, [(1, 0), (3, 3), (4, 5), (5, 7), (7, 10)]); fl = spell(r, [(5, 6)])
            n = base[:3] + fl + base[3:] if base and fl else None
        if not n: continue
        SC_BY[(sk, r)] = n
        SCALE_LINKS.append(("%s %s Scale" % (rname(r), sn.replace(" (ascending)", "")), "/%s-%s-scale/" % (rslug(r), sk)))
CHORDS = [("major", "Major", "", [(1, 0), (3, 4), (5, 7)]), ("minor", "Minor", "m", [(1, 0), (3, 3), (5, 7)]), ("diminished", "Diminished", "dim", [(1, 0), (3, 3), (5, 6)]),
          ("augmented", "Augmented", "aug", [(1, 0), (3, 4), (5, 8)]), ("sus2", "Suspended 2nd", "sus2", [(1, 0), (2, 2), (5, 7)]), ("sus4", "Suspended 4th", "sus4", [(1, 0), (4, 5), (5, 7)]),
          ("dominant-7", "Dominant 7th", "7", [(1, 0), (3, 4), (5, 7), (7, 10)]), ("major-7", "Major 7th", "maj7", [(1, 0), (3, 4), (5, 7), (7, 11)]), ("minor-7", "Minor 7th", "m7", [(1, 0), (3, 3), (5, 7), (7, 10)]),
          ("half-diminished", "Half-diminished (m7♭5)", "m7♭5", [(1, 0), (3, 3), (5, 6), (7, 10)]), ("diminished-7", "Diminished 7th", "dim7", [(1, 0), (3, 3), (5, 6), (7, 9)]),
          ("major-6", "Major 6th", "6", [(1, 0), (3, 4), (5, 7), (6, 9)]), ("add9", "Add9", "add9", [(1, 0), (3, 4), (5, 7), (9, 14)])]
def spell_c(root, degs):
    out = []; rpc = (NPC[root[0]] + root[1]) % 12
    for d, semi in degs:
        L = LET[(LET.index(root[0]) + d - 1) % 7]; a = ((rpc + semi - NPC[L] + 6) % 12) - 6
        if abs(a) > 2: return None
        out.append(L + acc(a))
    return out
for ck, cn, sym, degs in CHORDS:
    for r in ROOTS:
        n = spell_c(r, degs)
        if n: CHORD_LINKS.append(("%s%s Chord (%s %s)" % (rname(r), sym, rname(r), cn), "/%s-%s-chord/" % (rslug(r), ck)))
MUSIC_LINKS_T = [("Metronome", "/metronome/"), ("Tap Tempo (BPM Counter)", "/tap-tempo/"), ("BPM to Milliseconds (Delay & Reverb) Calculator", "/bpm-to-ms-calculator/"), ("Online Tone Generator", "/tone-generator/"),
                 ("Virtual Piano", "/virtual-piano/"), ("Note Frequency Calculator", "/note-frequency-calculator/"), ("Chord Transposer", "/chord-transposer/"), ("Circle of Fifths", "/circle-of-fifths/"),
                 ("Song Length Calculator (BPM & Bars)", "/song-length-calculator/")]
ART_LINKS_T = [("Color Palette Generator", "/color-palette-generator/"), ("Contrast Checker (WCAG)", "/contrast-checker/"), ("HEX to RGB & HSL Converter", "/hex-to-rgb-hsl-converter/"),
               ("CSS Gradient Generator", "/css-gradient-generator/"), ("Golden Ratio Calculator", "/golden-ratio-calculator/"), ("Print Size to Pixels Calculator", "/print-size-to-pixels-calculator/"),
               ("Pixel Art Maker", "/pixel-art-maker/")]
GDEV_LINKS_T = [("Damage & DPS Calculator", "/damage-dps-calculator/"), ("XP Level Curve Calculator", "/xp-level-curve-calculator/"), ("Drop Rate Probability Calculator", "/drop-rate-calculator/"),
                ("Sprite Sheet Calculator", "/sprite-sheet-calculator/"), ("Power of Two Texture Size", "/power-of-two-calculator/"), ("Easing Functions Reference", "/easing-functions/"),
                ("Elo Rating Calculator", "/elo-calculator/"), ("Win Rate Calculator", "/win-rate-calculator/"), ("K/D Ratio Calculator", "/kd-ratio-calculator/")]
MUSIC_REL = _rel(MUSIC_LINKS_T); ART_REL = _rel(ART_LINKS_T); GDEV_REL = _rel(GDEV_LINKS_T)
def CC(slug_, h1, intro, fields, compute, rel, extra="", faq=None, title=None, extra_js=""):
    calc_page(slug_, title or (h1 + " – Free Online Tool"), h1, intro, fields, compute, extra_js=extra_js, extra=extra, faq=faq, rel=rel)

# ---------------- computed scale pages
SC_REL = _rel(MUSIC_LINKS_T[:4])
for sk, sn, degs, blurb in SCALES:
    for r in ROOTS:
        n = SC_BY.get((sk, r))
        if not n: continue
        nm = "%s %s" % (rname(r), sn.replace(" (ascending)", ""))
        semis = [s for _, s in degs] if sk != "blues" else [0, 3, 5, 6, 7, 10]
        ints = [(semis[i + 1] - semis[i]) for i in range(len(semis) - 1)] + [12 - semis[-1]]
        steps = " – ".join({1: "H", 2: "W", 3: "W+H"}.get(x, str(x)) for x in ints)
        rel_note = ""
        if sk == "major":
            mn = SC_BY.get(("natural-minor", ROOTS[(ROOTS.index(r) + 9) % 12]))
            rel_note = "<p>Relative minor: <b>%s natural minor</b> (same notes, starting on the 6th degree, %s).</p>" % (esc(n[5]), esc(n[5]))
        rows = [(str(i + 1) if sk in ("major", "natural-minor", "harmonic-minor", "melodic-minor", "dorian", "phrygian", "lydian", "mixolydian", "locrian") else "", esc(x)) for i, x in enumerate(n)]
        inner = ("<div class='res'>%s</div><p>%s</p>" % (" ".join(esc(x) for x in n), esc(blurb)) + ad() +
                 "<h2>Notes</h2>" + tbl(["#", "Note"], rows if rows[0][0] else [("", x) for x in [esc(y) for y in n]]) +
                 "<p>Step pattern (H = half step, W = whole step): <b>%s</b></p>" % steps + rel_note +
                 "<p>Note names follow standard spelling: one letter per degree, with sharps or flats as needed. Enharmonic equivalents (for example C♯ and D♭) sound identical on a piano.</p>"
                 "<p><a href='%s/virtual-piano/'>Play it on the virtual piano →</a> · <a href='%s/circle-of-fifths/'>Circle of fifths →</a></p>" % (PREFIX, PREFIX))
        dpage("/%s-%s-scale/" % (rslug(r), sk), "%s Scale – Notes, Pattern & Theory" % nm, "%s Scale" % nm, "The notes of the %s scale and its step pattern." % nm, inner, rel=SC_REL,
              faq=[("What are the notes of the %s scale?" % nm, " ".join(n) + ".")])
for ck, cn, sym, degs in CHORDS:
    for r in ROOTS:
        n = spell_c(r, degs)
        if not n: continue
        nm = "%s%s" % (rname(r), sym)
        inner = ("<div class='res'>%s</div><p>%s %s chord, written %s.</p>" % (" – ".join(esc(x) for x in n), esc(rname(r)), esc(cn), esc(nm)) + ad() +
                 tbl(["Chord tone", "Note", "Semitones from root"], [("Root" if d == 1 else {2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th", 7: "7th", 9: "9th"}[d], esc(x), str(s)) for (d, s), x in zip(degs, n)]) +
                 "<p>Notes are spelled by standard theory (one letter per chord tone). On guitar or piano, any octave order of these notes forms the same chord; inversions put another note in the bass.</p>"
                 "<p><a href='%s/chord-transposer/'>Transpose chords →</a> · <a href='%s/virtual-piano/'>Virtual piano →</a></p>" % (PREFIX, PREFIX))
        dpage("/%s-%s-chord/" % (rslug(r), ck), "%s Chord – Notes & Theory (%s %s)" % (nm, rname(r), cn), "%s Chord (%s %s)" % (nm, rname(r), cn), "Notes in the %s chord: %s." % (nm, ", ".join(n)), inner, rel=SC_REL,
              faq=[("What notes are in %s?" % nm, " ".join(n) + ".")])
# ---------------- music tools
CC("bpm-to-ms-calculator", "BPM to Milliseconds Calculator", "Delay and reverb times in ms for any tempo: quarter, eighth, dotted and triplet values.", [fld("b", "Tempo (BPM)", "number", 120)],
   "var q=60000/v.b;function r(x){return f(q*x)+' ms'}return '<table><tr><th>Note</th><th>Normal</th><th>Dotted</th><th>Triplet</th></tr>'+[['1/1',4],['1/2',2],['1/4',1],['1/8',.5],['1/16',.25],['1/32',.125]].map(function(a){return '<tr><td>'+a[0]+'</td><td>'+r(a[1])+'</td><td>'+r(a[1]*1.5)+'</td><td>'+r(a[1]*2/3)+'</td></tr>'}).join('')+'</table><p>Quarter note = 60000 ÷ BPM.</p>'", MUSIC_REL,
   faq=[("How do I convert BPM to milliseconds?", "Divide 60,000 by the BPM to get one quarter note in ms. At 120 BPM that is 500 ms.")])
CC("song-length-calculator", "Song Length Calculator", "Work out how long a song is from its tempo, bars and time signature.", [fld("b", "Tempo (BPM)", "number", 120), fld("bars", "Bars", "number", 64), fld("beats", "Beats per bar", "number", 4)],
   "var s=v.bars*v.beats*60/v.b,m=Math.floor(s/60);return '<div class=\"res\">'+m+':'+('0'+Math.round(s%60)).slice(-2)+'</div><p>'+f(s)+' seconds</p>'", MUSIC_REL)
CC("note-frequency-calculator", "Note Frequency Calculator", "Frequency of any note in equal temperament (A4 = 440 Hz by default).", [fld("n", "Note", opts=[(i, x) for i, x in enumerate("C C# D D# E F F# G G# A A# B".split())], default=9), fld("oc", "Octave", "number", 4), fld("a", "A4 reference (Hz)", "number", 440)],
   "var m=(+v.oc+1)*12+(+v.n),hz=v.a*Math.pow(2,(m-69)/12);return '<div class=\"res\">'+f(hz)+' Hz</div><p>MIDI note '+m+'. Formula: f = A4 × 2^((n − 69) ÷ 12).</p>'", MUSIC_REL)
tool_shell("/metronome/", "Online Metronome – Free, Adjustable BPM", "Online Metronome", "A simple accurate metronome with adjustable tempo and beats per bar. Runs in your browser.",
           "<div class='box'><div class='row'><label>BPM <input id='bpm' type='number' value='100' min='20' max='300' style='width:90px'></label><label>Beats/bar <input id='bb' type='number' value='4' min='1' max='12' style='width:70px'></label><button id='go' %s>Start</button></div><div class='res' id='bt'>–</div></div>" % BTN,
           r"""<script>(function(){var ac,t=0,nb=0,on=false,nxt=0,b=document.getElementById('bt');function clk(tm,acc){var o=ac.createOscillator(),g=ac.createGain();o.frequency.value=acc?1200:800;g.gain.setValueAtTime(.3,tm);g.gain.exponentialRampToValueAtTime(.001,tm+.05);o.connect(g);g.connect(ac.destination);o.start(tm);o.stop(tm+.06)}
function tick(){if(!on)return;var bpm=Math.max(20,Math.min(300,+document.getElementById('bpm').value||100)),bb=Math.max(1,+document.getElementById('bb').value||4);while(nxt<ac.currentTime+.15){clk(nxt,nb%bb===0);(function(n){setTimeout(function(){b.textContent=(n%bb)+1},Math.max(0,(nxt-ac.currentTime)*1000))})(nb);nxt+=60/bpm;nb++}setTimeout(tick,25)}
document.getElementById('go').onclick=function(){if(on){on=false;this.textContent='Start';return}ac=ac||new (window.AudioContext||window.webkitAudioContext)();ac.resume();on=true;nb=0;nxt=ac.currentTime+.05;this.textContent='Stop';tick()}})();</script>""", rel=MUSIC_REL)
tool_shell("/tap-tempo/", "Tap Tempo – BPM Counter", "Tap Tempo (BPM Counter)", "Tap the button or press any key in rhythm to measure a song's BPM.",
           "<div class='box'><button id='tp' %s style='font-size:1.4rem;padding:28px;width:100%%'>Tap</button><div class='res' id='r'>–</div><p id='s'>Tap at least twice. Resets after 2 seconds of silence.</p></div>" % BTN,
           r"""<script>(function(){var T=[];function tap(){var n=performance.now();if(T.length&&n-T[T.length-1]>2000)T=[];T.push(n);if(T.length>1){var d=(T[T.length-1]-T[0])/(T.length-1);document.getElementById('r').textContent=Math.round(60000/d)+' BPM';document.getElementById('s').textContent=T.length+' taps, average '+Math.round(d)+' ms per beat'}}
document.getElementById('tp').onclick=tap;document.addEventListener('keydown',function(e){if(e.target.tagName!=='INPUT'){tap()}})})();</script>""", rel=MUSIC_REL)
tool_shell("/tone-generator/", "Online Tone Generator – Sine, Square, Saw (Hz)", "Online Tone Generator", "Play a pure tone at any frequency. Useful for tuning and testing speakers. Keep the volume low.",
           "<div class='box'><div class='row'><label>Frequency (Hz) <input id='hz' type='number' value='440' min='20' max='20000' style='width:100px'></label><label>Wave <select id='wv'><option>sine</option><option>square</option><option>sawtooth</option><option>triangle</option></select></label><button id='go' %s>Play</button></div><p>Tip: A4 = 440 Hz. Start quietly; high frequencies can be loud and unpleasant.</p></div>" % BTN,
           r"""<script>(function(){var ac,o,g;document.getElementById('go').onclick=function(){if(o){o.stop();o=null;this.textContent='Play';return}ac=ac||new (window.AudioContext||window.webkitAudioContext)();o=ac.createOscillator();g=ac.createGain();g.gain.value=.08;o.type=document.getElementById('wv').value;o.frequency.value=Math.max(20,Math.min(20000,+document.getElementById('hz').value||440));o.connect(g);g.connect(ac.destination);o.start();this.textContent='Stop'};document.getElementById('hz').oninput=function(){if(o)o.frequency.value=Math.max(20,Math.min(20000,+this.value||440))}})();</script>""", rel=MUSIC_REL)
tool_shell("/virtual-piano/", "Virtual Piano – Play Online with Keyboard", "Virtual Piano", "Click the keys or use your computer keyboard (A–K for white keys, W/E/T/Y/U for black).",
           "<div class='box'><div id='kb' style='display:flex;position:relative;height:150px;user-select:none'></div></div>",
           r"""<script>(function(){var ac,N=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'],K='awsedftgyhujk',kb=document.getElementById('kb'),keys=[];
for(var i=0;i<13;i++){var bl=N[i%12].indexOf('#')>-1,d=document.createElement('div');d.dataset.m=60+i;d.title=N[i%12]+(i>11?5:4);d.style.cssText=bl?'position:absolute;left:'+(i*8.33-3.5)+'%;width:7%;height:90px;background:#222;z-index:2;border-radius:0 0 4px 4px':'flex:1;border:1px solid #888;background:#fff;color:#000;border-radius:0 0 4px 4px';if(!bl)d.style.flex='0 0 '+(100/8)+'%';kb.appendChild(d);keys.push(d)}
var wi=0;keys.forEach(function(d){if(d.style.position!=='absolute'){d.style.position='absolute';d.style.left=(wi*12.5)+'%';d.style.width='12.5%';d.style.height='100%';wi++}else{var m=+d.dataset.m-60,wpos=[0,0,1,1,2,3,3,4,4,5,5,6][m];d.style.left=((wpos+1)*12.5-3.5)+'%';d.style.width='7%'}});
function play(d){ac=ac||new (window.AudioContext||window.webkitAudioContext)();var o=ac.createOscillator(),g=ac.createGain();o.type='triangle';o.frequency.value=440*Math.pow(2,(+d.dataset.m-69)/12);g.gain.setValueAtTime(.3,ac.currentTime);g.gain.exponentialRampToValueAtTime(.001,ac.currentTime+1.2);o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+1.3)}
keys.forEach(function(d){d.onmousedown=function(){play(d)}});document.addEventListener('keydown',function(e){if(e.repeat)return;var i=K.indexOf(e.key.toLowerCase());if(i>-1)play(keys[i])})})();</script>""", rel=MUSIC_REL)
CC("chord-transposer", "Chord Transposer", "Paste chords (like C Am F G) and shift them up or down by semitones.", [fld("t", "Chords", "textarea", "C Am F G7 Dm7/F Bbmaj7"), fld("s", "Semitones (±)", "number", 2), fld("fl", "Use flats", opts=[(0, "Sharps"), (1, "Flats")], default=0)],
   r"""var S='C C# D D# E F F# G G# A A# B'.split(' '),Fl='C Db D Eb E F Gb G Ab A Bb B'.split(' '),I={C:0,'C#':1,Db:1,D:2,'D#':3,Eb:3,E:4,F:5,'F#':6,Gb:6,G:7,'G#':8,Ab:8,A:9,'A#':10,Bb:10,B:11};var sh=+v.s||0,tb=+v.fl?Fl:S;function tr(x){return x in I?tb[((I[x]+sh)%12+12)%12]:x}
var o=(v.t||'').replace(/\b([A-G][#b]?)([^\s/]*)(?:\/([A-G][#b]?))?/g,function(m,r,q,b){return tr(r)+q+(b?'/'+tr(b):'')});return '<div class="res" style="white-space:pre-wrap">'+o.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</div><p>Shift: '+sh+' semitones. Note: lyrics containing capital A–G words may also be changed.</p>'""", MUSIC_REL)
# circle of fifths (computed)
cf_maj = ["C", "G", "D", "A", "E", "B", "F♯", "D♭", "A♭", "E♭", "B♭", "F"]; cf_min = ["Am", "Em", "Bm", "F♯m", "C♯m", "G♯m", "E♭m", "B♭m", "Fm", "Cm", "Gm", "Dm"]
cf_sig = ["0", "1♯", "2♯", "3♯", "4♯", "5♯ (or 7♭)", "6♯ / 6♭", "5♭", "4♭", "3♭", "2♭", "1♭"]
dpage("/circle-of-fifths/", "Circle of Fifths – Keys, Signatures & Relative Minors", "Circle of Fifths", "Every major key with its relative minor and key signature, in fifths order.",
      tbl(["Major key", "Relative minor", "Key signature"], [(a, b, c) for a, b, c in zip(cf_maj, cf_min, cf_sig)]) + ad() +
      "<p>Moving clockwise raises the key by a perfect fifth (7 semitones) and adds one sharp; moving counter-clockwise adds a flat. The relative minor shares the key signature and sits a minor third below its major.</p>", rel=MUSIC_REL)
# ---------------- art tools
CC("color-palette-generator", "Color Palette Generator", "Build complementary, analogous, triadic and monochrome palettes from one base color.", [fld("c", "Base color", "color", "#3b82f6")],
   r"""function h2r(h){var n=parseInt(h.slice(1),16);return[n>>16&255,n>>8&255,n&255]}function rgb2hsl(r,g,b){r/=255;g/=255;b/=255;var M=Math.max(r,g,b),m=Math.min(r,g,b),l=(M+m)/2,h=0,s=0;if(M!==m){var d=M-m;s=l>.5?d/(2-M-m):d/(M+m);h=M===r?(g-b)/d+(g<b?6:0):M===g?(b-r)/d+2:(r-g)/d+4;h*=60}return[h,s,l]}
function hsl(h,s,l){h=((h%360)+360)%360;var a=s*Math.min(l,1-l);function k(n){var x=(n+h/30)%12;return Math.round(255*(l-a*Math.max(-1,Math.min(x-3,9-x,1))))}return'#'+[k(0),k(8),k(4)].map(function(x){return('0'+x.toString(16)).slice(-2)}).join('')}
var c=h2r(v.c),H=rgb2hsl(c[0],c[1],c[2]);function row(n,a){return'<h3>'+n+'</h3><div style="display:flex">'+a.map(function(x){return'<div style="flex:1;height:60px;background:'+x+'" title="'+x+'"></div>'}).join('')+'</div><p>'+a.join(' · ')+'</p>'}
return row('Complementary',[v.c,hsl(H[0]+180,H[1],H[2])])+row('Analogous',[hsl(H[0]-30,H[1],H[2]),v.c,hsl(H[0]+30,H[1],H[2])])+row('Triadic',[v.c,hsl(H[0]+120,H[1],H[2]),hsl(H[0]+240,H[1],H[2])])+row('Monochrome',[.2,.35,.5,.65,.8].map(function(l){return hsl(H[0],H[1],l)}))""", ART_REL,
   extra="<p>Palettes use hue rotation on the colour wheel (HSL): complementary +180°, analogous ±30°, triadic ±120°.</p>")
CC("contrast-checker", "Color Contrast Checker (WCAG)", "Check text and background contrast against WCAG 2 AA and AAA thresholds.", [fld("f", "Text color", "color", "#222222"), fld("b", "Background", "color", "#ffffff")],
   r"""function L(h){var n=parseInt(h.slice(1),16);return[n>>16&255,n>>8&255,n&255].map(function(x){x/=255;return x<=.03928?x/12.92:Math.pow((x+.055)/1.055,2.4)}).reduce(function(a,x,i){return a+x*[.2126,.7152,.0722][i]},0)}
var a=L(v.f),b=L(v.b),r=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);function p(x){return x?'Pass':'Fail'}return'<div style="padding:16px;border-radius:8px;background:'+v.b+';color:'+v.f+'">Sample text</div><div class="res">'+f(r)+' : 1</div><p>AA normal text (4.5): <b>'+p(r>=4.5)+'</b> · AA large text (3): <b>'+p(r>=3)+'</b> · AAA normal (7): <b>'+p(r>=7)+'</b></p>'""", ART_REL,
   faq=[("What contrast ratio does WCAG require?", "WCAG 2 AA requires at least 4.5:1 for normal text and 3:1 for large text; AAA requires 7:1 and 4.5:1.")])
CC("hex-to-rgb-hsl-converter", "HEX to RGB & HSL Converter", "Convert a color between HEX, RGB and HSL.", [fld("c", "Color", "color", "#3b82f6")],
   r"""var n=parseInt(v.c.slice(1),16),r=n>>16&255,g=n>>8&255,b=n&255,R=r/255,G=g/255,B=b/255,M=Math.max(R,G,B),m=Math.min(R,G,B),l=(M+m)/2,h=0,s=0;if(M!==m){var d=M-m;s=l>.5?d/(2-M-m):d/(M+m);h=M===R?(G-B)/d+(G<B?6:0):M===G?(B-R)/d+2:(R-G)/d+4;h*=60}
return'<div style="height:50px;background:'+v.c+';border-radius:8px"></div><p>HEX <b>'+v.c.toUpperCase()+'</b></p><p>RGB <b>rgb('+r+', '+g+', '+b+')</b></p><p>HSL <b>hsl('+Math.round(h)+', '+Math.round(s*100)+'%, '+Math.round(l*100)+'%)</b></p>'""", ART_REL)
CC("css-gradient-generator", "CSS Gradient Generator", "Create a linear gradient and copy the CSS.", [fld("a", "Color 1", "color", "#3b82f6"), fld("b", "Color 2", "color", "#ec4899"), fld("d", "Angle (deg)", "number", 135)],
   r"""var g='linear-gradient('+(+v.d||0)+'deg, '+v.a+', '+v.b+')';return'<div style="height:120px;border-radius:8px;background:'+g+'"></div><p><code>background: '+g+';</code></p>'""", ART_REL)
CC("golden-ratio-calculator", "Golden Ratio Calculator", "Given one length, find the matching golden-ratio parts (φ ≈ 1.618034).", [fld("x", "Longer part", "number", 100)],
   "var p=(1+Math.sqrt(5))/2;return '<div class=\"res\">'+f(v.x/p)+' <small>shorter part</small></div><p>Whole: <b>'+f(v.x*(1+1/p))+'</b> · Longer part ÷ shorter = '+f(p)+'</p><p>If you know the shorter part s: longer = s × 1.618.</p>'", ART_REL)
CC("print-size-to-pixels-calculator", "Print Size to Pixels Calculator", "Pixels needed to print at a given size and DPI (e.g. 300 DPI for sharp prints).", [fld("w", "Width (inches)", "number", 8.27), fld("h", "Height (inches)", "number", 11.69), fld("d", "DPI", "number", 300)],
   "return '<div class=\"res\">'+Math.round(v.w*v.d)+' × '+Math.round(v.h*v.d)+' px</div><p>'+f(v.w*v.h*v.d*v.d/1e6)+' megapixels. Pixels = inches × DPI. A4 is 8.27 × 11.69 in.</p>'", ART_REL)
tool_shell("/pixel-art-maker/", "Pixel Art Maker – Draw & Download PNG", "Pixel Art Maker", "Draw on a pixel grid, pick colors, and download your sprite as a PNG. Nothing is uploaded.",
           "<div class='box'><div class='row'><label>Size <select id='sz'><option>8</option><option selected>16</option><option>32</option><option>64</option></select></label><input id='col' type='color' value='#3b82f6'><button id='er' %s>Eraser</button><button id='cl' %s>Clear</button><button id='dl' %s>Download PNG</button></div><canvas id='cv' width='512' height='512' style='border:1px solid var(--bd);max-width:100%%;touch-action:none;image-rendering:pixelated;background:repeating-conic-gradient(#ddd 0 25%%,#fff 0 50%%) 0 0/16px 16px'></canvas></div>" % (BTN, BTN, BTN),
           r"""<script>(function(){var cv=document.getElementById('cv'),x=cv.getContext('2d'),n=16,G=[],er=false,dn=false;function init(){n=+document.getElementById('sz').value;G=[];for(var i=0;i<n*n;i++)G.push(null);draw()}function draw(){x.clearRect(0,0,512,512);var s=512/n;G.forEach(function(c,i){if(c){x.fillStyle=c;x.fillRect((i%n)*s,Math.floor(i/n)*s,s,s)}});x.strokeStyle='rgba(0,0,0,.12)';for(var i=0;i<=n;i++){x.beginPath();x.moveTo(i*s,0);x.lineTo(i*s,512);x.moveTo(0,i*s);x.lineTo(512,i*s);x.stroke()}}
function at(e){var r=cv.getBoundingClientRect(),s=r.width/n,cx=Math.floor((e.clientX-r.left)/s),cy=Math.floor((e.clientY-r.top)/s);if(cx<0||cy<0||cx>=n||cy>=n)return;G[cy*n+cx]=er?null:document.getElementById('col').value;draw()}
cv.onpointerdown=function(e){dn=true;at(e)};cv.onpointermove=function(e){if(dn)at(e)};window.onpointerup=function(){dn=false};document.getElementById('sz').onchange=init;document.getElementById('cl').onclick=init;document.getElementById('er').onclick=function(){er=!er;this.textContent=er?'Drawing':'Eraser'};
document.getElementById('dl').onclick=function(){var o=document.createElement('canvas');o.width=o.height=n;var c=o.getContext('2d');G.forEach(function(k,i){if(k){c.fillStyle=k;c.fillRect(i%n,Math.floor(i/n),1,1)}});var a=document.createElement('a');a.href=o.toDataURL('image/png');a.download='pixel-art.png';a.click()};init()})();</script>""", rel=ART_REL)
# print-size reference pages (computed): ISO A sizes (mm) and US sizes (in)
SIZES = [("a0", "A0", 841, 1189), ("a1", "A1", 594, 841), ("a2", "A2", 420, 594), ("a3", "A3", 297, 420), ("a4", "A4", 210, 297), ("a5", "A5", 148, 210), ("a6", "A6", 105, 148),
         ("us-letter", "US Letter", 215.9, 279.4), ("us-legal", "US Legal", 215.9, 355.6), ("tabloid", "Tabloid (11×17 in)", 279.4, 431.8)]
PAPER_LINKS = []
for sk, sn, wmm, hmm in SIZES:
    PAPER_LINKS.append(("%s Size in Pixels (72, 150, 300, 600 DPI)" % sn, "/%s-size-in-pixels/" % sk))
    rows = [(str(d), "%d × %d px" % (round(wmm / 25.4 * d), round(hmm / 25.4 * d)), "%s MP" % fmt(round(wmm / 25.4 * d) * round(hmm / 25.4 * d) / 1e6)) for d in (72, 96, 150, 300, 600)]
    dpage("/%s-size-in-pixels/" % sk, "%s Size in Pixels at 72, 150, 300 & 600 DPI" % sn, "%s Size in Pixels" % sn,
          "%s is %s × %s mm (%s × %s in). Pixel dimensions at common DPI values." % (sn, fmt(wmm), fmt(hmm), fmt(wmm / 25.4), fmt(hmm / 25.4)),
          ad() + tbl(["DPI", "Pixels (W × H)", "Megapixels"], rows) + "<p>Pixels = inches × DPI. Use 300 DPI for sharp print, 150 for posters viewed at a distance, and 72–96 for screens.</p>"
          "<p><a href='%s/print-size-to-pixels-calculator/'>Custom size calculator →</a></p>" % PREFIX, rel=ART_REL,
          faq=[("What is %s in pixels at 300 DPI?" % sn, "%d × %d pixels." % (round(wmm / 25.4 * 300), round(hmm / 25.4 * 300)))])
# ---------------- game dev / gaming tools
CC("damage-dps-calculator", "Damage & DPS Calculator", "Expected damage per second including crit chance and multiplier.", [fld("d", "Base damage per hit", "number", 50), fld("r", "Attacks per second", "number", 1.5), fld("c", "Crit chance (%)", "number", 20), fld("m", "Crit multiplier (×)", "number", 2)],
   "var e=v.d*(1+Math.min(100,Math.max(0,v.c))/100*(v.m-1)),dps=e*v.r;return '<div class=\"res\">'+f(dps)+' <small>DPS</small></div><p>Expected damage per hit: <b>'+f(e)+'</b> (average of normal and critical hits).</p>'", GDEV_REL,
   extra="<p>Expected hit = damage × (1 + crit chance × (multiplier − 1)). Games vary in how armor and buffs stack.</p>")
CC("xp-level-curve-calculator", "XP Level Curve Calculator", "Design a level curve: XP needed = base × level^exponent. Shows the first 20 levels.", [fld("b", "Base XP", "number", 100), fld("e", "Exponent", "number", 1.5)],
   "var rows='',t=0;for(var l=1;l<=20;l++){var x=Math.round(v.b*Math.pow(l,v.e));t+=x;rows+='<tr><td>'+l+'</td><td>'+f(x)+'</td><td>'+f(t)+'</td></tr>'}return '<table><tr><th>Level</th><th>XP to next</th><th>Total XP</th></tr>'+rows+'</table>'", GDEV_REL,
   extra="<p>An exponent near 1 grows steadily; 1.5–2 is a common feel for RPG leveling; higher values make late levels very slow.</p>")
CC("drop-rate-calculator", "Drop Rate Probability Calculator", "Chance of getting at least one drop after N attempts: 1 − (1 − p)^N, and attempts needed for a target confidence.", [fld("p", "Drop rate (%)", "number", 1), fld("n", "Attempts", "number", 100)],
   "var p=v.p/100;if(p<=0||p>=1)return '<p>Enter a rate between 0 and 100 (exclusive).</p>';var c=1-Math.pow(1-p,v.n);function need(q){return Math.ceil(Math.log(1-q)/Math.log(1-p))}return '<div class=\"res\">'+f(c*100)+'%</div><p>chance of at least one drop in '+f(v.n)+' attempts.</p><p>Attempts for 50%: <b>'+f(need(.5))+'</b> · 90%: <b>'+f(need(.9))+'</b> · 99%: <b>'+f(need(.99))+'</b></p><p>Assumes each attempt is independent with a fixed rate and no pity system.</p>'", GDEV_REL,
   faq=[("Does a 1% drop rate guarantee a drop in 100 tries?", "No. With independent 1% attempts the chance of at least one drop in 100 tries is about 63%.")])
CC("sprite-sheet-calculator", "Sprite Sheet Calculator", "Columns, rows and frame size for a sprite sheet or tile atlas.", [fld("w", "Sheet width (px)", "number", 512), fld("h", "Sheet height (px)", "number", 256), fld("tw", "Frame width (px)", "number", 32), fld("th", "Frame height (px)", "number", 32)],
   "var c=Math.floor(v.w/v.tw),r=Math.floor(v.h/v.th);return '<div class=\"res\">'+c+' × '+r+' = '+(c*r)+' frames</div><p>Unused: '+(v.w-c*v.tw)+' px wide, '+(v.h-r*v.th)+' px tall.</p>'", GDEV_REL)
CC("power-of-two-calculator", "Power of Two Texture Size Calculator", "Nearest power-of-two sizes for textures (many GPUs and engines prefer them).", [fld("x", "Size (px)", "number", 300)],
   "var x=Math.max(1,Math.floor(v.x)),up=Math.pow(2,Math.ceil(Math.log2(x))),dn=Math.pow(2,Math.floor(Math.log2(x)));return '<div class=\"res\">'+up+' px <small>next power of two</small></div><p>Previous: <b>'+dn+'</b>. Powers of two: 1, 2, 4, 8 … 512, 1024, 2048, 4096.</p>'", GDEV_REL)
CC("elo-calculator", "Elo Rating Calculator", "Expected score and rating change for a match, using the standard Elo formula.", [fld("a", "Your rating", "number", 1500), fld("b", "Opponent rating", "number", 1600), fld("k", "K-factor", "number", 32)],
   "var e=1/(1+Math.pow(10,(v.b-v.a)/400));return '<div class=\"res\">'+f(e*100)+'% <small>expected score</small></div><p>If you win: <b>+'+f(v.k*(1-e))+'</b> · draw: <b>'+(v.k*(.5-e)>=0?'+':'')+f(v.k*(.5-e))+'</b> · loss: <b>'+f(-v.k*e)+'</b></p>'", GDEV_REL,
   extra="<p>E = 1 ÷ (1 + 10^((Rb − Ra) ÷ 400)); new rating = old + K × (result − E). Many games use modified systems, so treat this as the textbook Elo.</p>")
CC("win-rate-calculator", "Win Rate Calculator", "Win rate from wins and losses, and wins needed in a row to reach a target.", [fld("w", "Wins", "number", 60), fld("l", "Losses", "number", 40), fld("t", "Target win rate (%)", "number", 60)],
   "var g=v.w+v.l,r=g?v.w/g*100:0,t=v.t/100,n=t<1&&r<v.t?Math.ceil((t*g-v.w)/(1-t)):0;return '<div class=\"res\">'+f(r)+'%</div><p>'+f(g)+' games played.</p>'+(n>0?'<p>Consecutive wins needed to reach '+f(v.t)+'%: <b>'+f(n)+'</b></p>':'')", GDEV_REL)
CC("kd-ratio-calculator", "K/D Ratio Calculator", "Kill/death and KDA ratio from your stats.", [fld("k", "Kills", "number", 150), fld("d", "Deaths", "number", 100), fld("a", "Assists", "number", 50)],
   "return '<div class=\"res\">K/D '+f(v.d?v.k/v.d:v.k)+'</div><p>KDA ((K+A)/D): <b>'+f(v.d?(+v.k+ +v.a)/v.d:+v.k+ +v.a)+'</b></p>'", GDEV_REL)
EASE = [("linear", "t", lambda t: t), ("easeInQuad", "t²", lambda t: t * t), ("easeOutQuad", "t(2−t)", lambda t: t * (2 - t)), ("easeInOutQuad", "t<½ ? 2t² : −1+(4−2t)t", lambda t: 2 * t * t if t < .5 else -1 + (4 - 2 * t) * t),
        ("easeInCubic", "t³", lambda t: t ** 3), ("easeOutCubic", "(t−1)³+1", lambda t: (t - 1) ** 3 + 1), ("easeInOutCubic", "t<½ ? 4t³ : (t−1)(2t−2)²+1", lambda t: 4 * t ** 3 if t < .5 else (t - 1) * (2 * t - 2) ** 2 + 1),
        ("easeInSine", "1−cos(tπ/2)", lambda t: 1 - math.cos(t * math.pi / 2)), ("easeOutSine", "sin(tπ/2)", lambda t: math.sin(t * math.pi / 2))]
dpage("/easing-functions/", "Easing Functions Reference – Formulas & Values", "Easing Functions Reference", "Common easing formulas for animation and game dev, with computed values at t = 0.25, 0.5, 0.75.",
      ad() + tbl(["Function", "Formula (t from 0 to 1)", "t=0.25", "t=0.5", "t=0.75"], [(n, "<code>%s</code>" % esc(fm), "%.3f" % fn(.25), "%.3f" % fn(.5), "%.3f" % fn(.75)) for n, fm, fn in EASE]) +
      "<p>Each function maps normalized time t (0 to 1) to progress (0 to 1). Ease-in starts slow, ease-out ends slow.</p>", rel=GDEV_REL)
# ---------------- hubs
SC_HUB = "".join("<h2>%s</h2><div class='links'>%s</div>" % (esc(sn), "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in SCALE_LINKS if any(p == "/%s-%s-scale/" % (rslug(r), sk) for r in ROOTS))) for sk, sn, _, _ in SCALES)
CH_HUB = "".join("<h2>%s chords</h2><div class='links'>%s</div>" % (esc(cn), "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in CHORD_LINKS if any(p == "/%s-%s-chord/" % (rslug(r), ck) for r in ROOTS))) for ck, cn, _, _ in CHORDS)
dpage("/music-scales/", "Music Scales – Notes of Every Major, Minor & Modal Scale", "Music Scales", "Notes and step patterns for 12 scale types in every key.", SC_HUB + ad(), rel=MUSIC_REL)
dpage("/music-chords/", "Chord Finder – Notes in Every Chord", "Chord Notes Reference", "Notes in 13 chord types for all 12 roots.", CH_HUB + ad(), rel=MUSIC_REL)
MUSIC_ALL = MUSIC_LINKS_T + [("Music Scales (all keys)", "/music-scales/"), ("Chord Notes Reference", "/music-chords/")]
dpage("/music-tools/", "Free Music Tools – Metronome, Scales, Chords, Piano & More", "Music & Composing Tools", "Free browser tools for musicians, producers and composers. Nothing to install.",
      "".join("<div class='box'><h2 style='margin-top:0'><a href='%s%s'>%s</a></h2></div>" % (PREFIX, p, esc(t)) for t, p in MUSIC_ALL) + ad())
ART_ALL = ART_LINKS_T + PAPER_LINKS
dpage("/art-tools/", "Free Art & Design Tools – Palettes, Contrast, Pixel Art & Print Sizes", "Art & Design Tools", "Color, gradient, pixel-art and print-size tools for artists and designers.",
      "".join("<div class='box'><h2 style='margin-top:0'><a href='%s%s'>%s</a></h2></div>" % (PREFIX, p, esc(t)) for t, p in ART_LINKS_T) + "<h2>Paper sizes in pixels</h2><div class='links'>%s</div>" % "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in PAPER_LINKS) + ad())
dpage("/game-dev-tools/", "Game Development & Gaming Calculators – DPS, XP, Drop Rates, Elo", "Game Dev & Gaming Calculators", "Calculators for game designers and players.",
      "".join("<div class='box'><h2 style='margin-top:0'><a href='%s%s'>%s</a></h2></div>" % (PREFIX, p, esc(t)) for t, p in GDEV_LINKS_T) + ad())
MUSIC_ALLL = MUSIC_ALL + SCALE_LINKS + CHORD_LINKS
popular.extend(MUSIC_LINKS_T[:2] + ART_LINKS_T[:2] + GDEV_LINKS_T[:3])
