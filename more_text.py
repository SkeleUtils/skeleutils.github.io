# Text and developer tools. Loaded by generate.py. All client-side.
def ta(id_, rows=8, ph="", ro=False):
    return ('<textarea id="%s" rows="%d" placeholder="%s"%s style="width:100%%;font:15px/1.5 ui-monospace,monospace;padding:10px;border:1px solid var(--bd);border-radius:8px;background:var(--bg);color:var(--fg)"></textarea>'
            % (id_, rows, esc(ph), " readonly" if ro else ""))
def btn(id_, label, extra=""):
    return '<button id="%s" type="button" %s %s>%s</button>' % (id_, BTN, extra, esc(label))
def bx(inner): return '<div class="box">' + inner + '</div>'
def jtool(slug_, title, h1, intro, inner, js, extra="", faq=None, rel="", head=""):
    script = "<script>(function(){var $=function(i){return document.getElementById(i)};" + js + "})();</script>"
    tool_shell("/%s/" % slug_, title, h1, intro, inner, script, extra=extra, faq=faq, rel=rel, head=head)
COPY_JS = r"""function copy(t,b){if(navigator.clipboard){navigator.clipboard.writeText(t).then(function(){var o=b.textContent;b.textContent='Copied!';setTimeout(function(){b.textContent=o},1200)})}}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function ri(n){var a=new Uint32Array(1),lim=Math.floor(4294967296/n)*n;do{crypto.getRandomValues(a)}while(a[0]>=lim);return a[0]%n}
"""
TXT_PRIV = ("Is my text uploaded or stored?", "No. Everything runs in your browser; nothing is sent to a server or saved.")

TEXT_NAMES = [
 ("word-counter", "Word Counter"), ("character-counter", "Character Counter"), ("case-converter", "Case Converter"), ("lorem-ipsum-generator", "Lorem Ipsum Generator"),
 ("json-formatter", "JSON Formatter & Validator"), ("json-to-csv-converter", "JSON to CSV Converter"), ("csv-to-json-converter", "CSV to JSON Converter"),
 ("base64-encode-decode", "Base64 Encode & Decode"), ("url-encode-decode", "URL Encode & Decode"), ("hash-generator", "Hash Generator (MD5, SHA-256)"),
 ("uuid-generator", "UUID Generator"), ("password-generator", "Password Generator"), ("regex-tester", "Regex Tester"), ("diff-checker", "Text Diff Checker"),
 ("remove-duplicate-lines", "Remove Duplicate Lines"), ("text-to-slug", "Text to Slug Converter"), ("random-number-generator", "Random Number Generator"),
 ("unix-timestamp-converter", "Unix Timestamp Converter"), ("color-converter", "HEX RGB HSL Color Converter"), ("number-base-converter", "Number Base Converter"),
 ("text-to-binary-converter", "Text to Binary Converter"), ("roman-numeral-converter", "Roman Numeral Converter"), ("number-to-words-converter", "Number to Words Converter"),
 ("morse-code-translator", "Morse Code Translator"), ("markdown-preview", "Markdown Previewer"), ("fancy-text-generator", "Fancy Text Generator"),
 ("jwt-decoder", "JWT Decoder"), ("screen-resolution-checker", "What Is My Screen Resolution")]
TEXT_LINKS = [(n, "/%s/" % s) for s, n in TEXT_NAMES]
TEXT_REL = _rel(TEXT_LINKS)
def T(slug_, h1, intro, inner, js, how="", faq=None, title=None):
    jtool(slug_, title or (h1 + " – Free Online Tool"), h1, intro, inner, COPY_JS + js, extra=how, faq=(faq or []) + [TXT_PRIV], rel=TEXT_REL)

# 1 word counter
T("word-counter", "Word Counter", "Count words, characters, sentences and paragraphs instantly, with reading and speaking time.",
  bx(ta("in", 10, "Type or paste your text here") ) + '<div id="o" class="row" style="margin-top:12px"></div>',
  r"""var t=$('in');function go(){var s=t.value,w=(s.trim().match(/\S+/g)||[]).length,se=(s.match(/[^.!?]+[.!?]+(\s|$)/g)||[]).length||(s.trim()?1:0),p=s.split(/\n\s*\n/).filter(function(x){return x.trim()}).length;
var R=[['Words',w],['Characters',s.length],['Characters (no spaces)',s.replace(/\s/g,'').length],['Sentences',se],['Paragraphs',p],['Reading time',(w?Math.max(1,Math.round(w/200)):0)+' min'],['Speaking time',(w?Math.max(1,Math.round(w/130)):0)+' min']];
$('o').innerHTML=R.map(function(r){return '<div class="box" style="flex:1 1 130px;margin:0"><div style="color:var(--mut);font-size:13px">'+r[0]+'</div><div class="res" style="margin:0">'+r[1]+'</div></div>'}).join('')}
t.addEventListener('input',go);go();""",
  how="<p>Reading time assumes 200 words per minute and speaking time 130 words per minute.</p>")
# 2 character counter
LIMS = [("280", "X / Twitter post (280)"), ("160", "SMS message (160)"), ("160", "Meta description (160)"), ("60", "SEO title tag (60)"), ("2200", "Instagram caption (2,200)"), ("100", "YouTube title (100)"), ("5000", "YouTube description (5,000)"), ("3000", "LinkedIn post (3,000)")]
T("character-counter", "Character Counter", "Count characters against limits for X, SMS, SEO titles, Instagram and more.",
  bx(fld("lim", "Limit", opts=LIMS, default="280").replace("data-f", "")) .replace('<select id="lim"', '<select id="lim" style="margin-bottom:10px"') + bx(ta("in", 8, "Type or paste your text")) + '<div id="o"></div>',
  r"""var t=$('in'),l=$('lim');function go(){var n=t.value.length,m=parseInt(l.value,10);$('o').innerHTML='<div class="res">'+n+' / '+m+'</div><p>'+(m-n>=0?(m-n)+' characters left':'<b style="color:#c0392b">'+(n-m)+' over the limit</b>')+'</p><div style="height:10px;background:var(--card);border:1px solid var(--bd);border-radius:6px"><div style="height:100%;width:'+Math.min(100,n/m*100)+'%;background:'+(n>m?'#c0392b':'var(--acc)')+';border-radius:6px"></div></div><p>Words: '+(t.value.trim().match(/\S+/g)||[]).length+'</p>'}
t.addEventListener('input',go);l.addEventListener('change',go);go();""")
# 3 case converter
CASES = [("upper", "UPPERCASE"), ("lower", "lowercase"), ("title", "Title Case"), ("sentence", "Sentence case"), ("camel", "camelCase"), ("pascal", "PascalCase"), ("snake", "snake_case"), ("kebab", "kebab-case"), ("constant", "CONSTANT_CASE")]
T("case-converter", "Case Converter", "Convert text to UPPERCASE, lowercase, Title Case, camelCase, snake_case and more.",
  bx(ta("in", 6, "Type or paste your text") + '<p class="row">' + "".join(btn("c_" + k, l, 'data-c="%s"' % k) for k, l in CASES) + '</p>' + ta("out", 6, "Result appears here", True) + '<p>' + btn("cp", "Copy result") + '</p>'),
  r"""var t=$('in'),o=$('out');function W(s){return s.replace(/([a-z0-9])([A-Z])/g,'$1 $2').split(/[^A-Za-z0-9]+/).filter(Boolean)}
function cap(w){w=w.toLowerCase();return w.charAt(0).toUpperCase()+w.slice(1)}
var F={upper:function(s){return s.toUpperCase()},lower:function(s){return s.toLowerCase()},title:function(s){return s.toLowerCase().replace(/(^|\s|[-(])([a-z])/g,function(m,a,b){return a+b.toUpperCase()})},sentence:function(s){return s.toLowerCase().replace(/(^\s*|[.!?]\s+)([a-z])/g,function(m,a,b){return a+b.toUpperCase()})},
camel:function(s){return W(s).map(function(w,i){return i?cap(w):w.toLowerCase()}).join('')},pascal:function(s){return W(s).map(cap).join('')},snake:function(s){return W(s).join('_').toLowerCase()},kebab:function(s){return W(s).join('-').toLowerCase()},constant:function(s){return W(s).join('_').toUpperCase()}};
document.querySelectorAll('[data-c]').forEach(function(b){b.onclick=function(){o.value=F[b.getAttribute('data-c')](t.value)}});$('cp').onclick=function(){copy(o.value,this)};""")
# 4 lorem
T("lorem-ipsum-generator", "Lorem Ipsum Generator", "Generate placeholder paragraphs, sentences or words for designs and mockups.",
  bx('<div class="row">' + fld("n", "How many", "number", 3) + fld("k", "Type", opts=[("p", "Paragraphs"), ("s", "Sentences"), ("w", "Words")], default="p") + '</div><p><label><input type="checkbox" id="cl" checked> Start with "Lorem ipsum dolor sit amet"</label></p><p>' + btn("go", "Generate") + " " + btn("cp", "Copy") + '</p>' + ta("out", 10, "", True)),
  r"""var L='lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua ut enim ad minim veniam quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur excepteur sint occaecat cupidatat non proident sunt in culpa qui officia deserunt mollit anim id est laborum'.split(' ');
function r(n){return Math.floor(Math.random()*n)}function sent(){var n=8+r(10),w=[];for(var i=0;i<n;i++)w.push(L[r(L.length)]);var s=w.join(' ');return s.charAt(0).toUpperCase()+s.slice(1)+'.'}
function para(){var n=3+r(4),a=[];for(var i=0;i<n;i++)a.push(sent());return a.join(' ')}
$('go').onclick=function(){var n=Math.max(1,Math.min(200,parseInt($('n').value,10)||1)),k=$('k').value,out=[],i;if(k==='p'){for(i=0;i<n;i++)out.push(para());if($('cl').checked)out[0]='Lorem ipsum dolor sit amet, consectetur adipiscing elit. '+out[0]}else if(k==='s'){for(i=0;i<n;i++)out.push(sent())}else{var w=[];for(i=0;i<n;i++)w.push(L[r(L.length)]);out.push(w.join(' '))}$('out').value=out.join(k==='p'?'\n\n':' ')};
$('cp').onclick=function(){copy($('out').value,this)};$('go').click();""")
# 5 json formatter
T("json-formatter", "JSON Formatter & Validator", "Pretty-print, minify and validate JSON, with the exact error if it is invalid.",
  bx(ta("in", 10, '{"paste":"your JSON here"}') + '<p class="row">' + fld("ind", "Indent", opts=[("2", "2 spaces"), ("4", "4 spaces"), ("1", "1 tab")], default="2") + '</p><p>' + btn("f", "Format") + " " + btn("m", "Minify") + " " + btn("cp", "Copy output") + '</p><p id="st" style="font-weight:600"></p>' + ta("out", 10, "", True)),
  r"""function run(min){var st=$('st');try{var o=JSON.parse($('in').value),i=$('ind').value;$('out').value=min?JSON.stringify(o):JSON.stringify(o,null,i==='1'?'\t':parseInt(i,10));st.textContent='Valid JSON ✓';st.style.color='#1e8e3e'}catch(e){st.textContent='Invalid JSON: '+e.message;st.style.color='#c0392b'}}
$('f').onclick=function(){run(false)};$('m').onclick=function(){run(true)};$('cp').onclick=function(){copy($('out').value,this)};""")
# 6 json->csv
T("json-to-csv-converter", "JSON to CSV Converter", "Convert a JSON array of objects into CSV you can open in Excel or Google Sheets.",
  bx(ta("in", 10, '[{"name":"Ann","age":30},{"name":"Bob","age":25}]') + '<p>' + btn("go", "Convert") + " " + btn("dl", "Download .csv") + '</p><p id="st"></p>' + ta("out", 10, "", True)),
  r"""function q(v){if(v===null||v===undefined)return '';if(typeof v==='object')v=JSON.stringify(v);v=String(v);return /[",\n\r]/.test(v)?'"'+v.replace(/"/g,'""')+'"':v}
$('go').onclick=function(){try{var d=JSON.parse($('in').value);if(!Array.isArray(d))d=[d];var h=[];d.forEach(function(o){if(o&&typeof o==='object')Object.keys(o).forEach(function(k){if(h.indexOf(k)<0)h.push(k)})});var rows=[h.map(q).join(',')];d.forEach(function(o){rows.push(h.map(function(k){return q(o==null?'':o[k])}).join(','))});$('out').value=rows.join('\n');$('st').textContent=d.length+' rows, '+h.length+' columns'}catch(e){$('st').textContent='Invalid JSON: '+e.message}};
$('dl').onclick=function(){var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([$('out').value],{type:'text/csv'}));a.download='data.csv';a.click()};""")
# 7 csv->json
T("csv-to-json-converter", "CSV to JSON Converter", "Convert CSV (with a header row) into a JSON array of objects.",
  bx(ta("in", 10, "name,age\nAnn,30\nBob,25") + '<p class="row">' + fld("d", "Delimiter", opts=[("c", "Comma ,"), ("s", "Semicolon ;"), ("t", "Tab")], default="c") + '</p><p>' + btn("go", "Convert") + " " + btn("cp", "Copy") + '</p><p id="st"></p>' + ta("out", 10, "", True)),
  r"""function parse(t,d){var rows=[],r=[],f='',q=false;t=t.replace(/\r\n?/g,'\n');for(var i=0;i<t.length;i++){var c=t.charAt(i);if(q){if(c==='"'){if(t.charAt(i+1)==='"'){f+='"';i++}else q=false}else f+=c}else if(c==='"')q=true;else if(c===d){r.push(f);f=''}else if(c==='\n'){r.push(f);rows.push(r);r=[];f=''}else f+=c}if(f!==''||r.length){r.push(f);rows.push(r)}return rows}
$('go').onclick=function(){var d={c:',',s:';',t:'\t'}[$('d').value],rows=parse($('in').value,d).filter(function(r){return r.length>1||r[0]!==''});if(!rows.length){$('st').textContent='No data.';return}var h=rows[0],o=rows.slice(1).map(function(r){var x={};h.forEach(function(k,i){x[k]=r[i]===undefined?'':r[i]});return x});$('out').value=JSON.stringify(o,null,2);$('st').textContent=o.length+' records'};
$('cp').onclick=function(){copy($('out').value,this)};""")
# 8 base64
T("base64-encode-decode", "Base64 Encode & Decode", "Encode text to Base64 or decode Base64 back to text (UTF-8 safe).",
  bx(ta("in", 6, "Text or Base64") + '<p>' + btn("e", "Encode →") + " " + btn("d", "← Decode") + " " + btn("cp", "Copy output") + '</p><p id="st" style="color:#c0392b"></p>' + ta("out", 6, "", True)),
  r"""function enc(s){var b=new TextEncoder().encode(s),r='';for(var i=0;i<b.length;i++)r+=String.fromCharCode(b[i]);return btoa(r)}
function dec(s){s=s.trim().replace(/-/g,'+').replace(/_/g,'/').replace(/\s/g,'');while(s.length%4)s+='=';var r=atob(s),b=new Uint8Array(r.length);for(var i=0;i<r.length;i++)b[i]=r.charCodeAt(i);return new TextDecoder('utf-8',{fatal:true}).decode(b)}
$('e').onclick=function(){$('st').textContent='';$('out').value=enc($('in').value)};$('d').onclick=function(){try{$('st').textContent='';$('out').value=dec($('in').value)}catch(e){$('st').textContent='That is not valid Base64 text.'}};$('cp').onclick=function(){copy($('out').value,this)};""")
# 9 url encode
T("url-encode-decode", "URL Encode & Decode", "Percent-encode text for URLs or decode %20-style strings back to readable text.",
  bx(ta("in", 5, "Text or URL") + '<p>' + btn("e", "Encode (component)") + " " + btn("u", "Encode (full URL)") + " " + btn("d", "Decode") + " " + btn("cp", "Copy") + '</p><p id="st" style="color:#c0392b"></p>' + ta("out", 5, "", True)),
  r"""$('e').onclick=function(){$('st').textContent='';$('out').value=encodeURIComponent($('in').value)};$('u').onclick=function(){$('st').textContent='';$('out').value=encodeURI($('in').value)};
$('d').onclick=function(){try{$('st').textContent='';$('out').value=decodeURIComponent($('in').value.replace(/\+/g,' '))}catch(e){$('st').textContent='Malformed % sequence.'}};$('cp').onclick=function(){copy($('out').value,this)};""",
  how="<p>Use <em>component</em> encoding for query values; use <em>full URL</em> to keep characters such as : / ? & intact.</p>")
# 10 hash
T("hash-generator", "Hash Generator – MD5, SHA-1, SHA-256, SHA-512", "Generate MD5, SHA-1, SHA-256, SHA-384 and SHA-512 hashes of any text instantly.",
  bx(ta("in", 5, "Type text to hash")) + '<div id="o"></div>',
  r"""function md5(s){var b=new TextEncoder().encode(s),n=b.length,nb=((n+8)>>>6)+1,w=new Int32Array(nb*16),i;for(i=0;i<n;i++)w[i>>2]|=b[i]<<((i&3)*8);w[n>>2]|=0x80<<((n&3)*8);w[nb*16-2]=n*8;
var K=[],S=[7,12,17,22,5,9,14,20,4,11,16,23,6,10,15,21];for(i=0;i<64;i++)K[i]=Math.floor(Math.abs(Math.sin(i+1))*4294967296)|0;
var a0=1732584193,b0=-271733879,c0=-1732584194,d0=271733878;
for(var o=0;o<w.length;o+=16){var A=a0,B=b0,C=c0,D=d0;for(i=0;i<64;i++){var F,g;if(i<16){F=(B&C)|(~B&D);g=i}else if(i<32){F=(D&B)|(~D&C);g=(5*i+1)&15}else if(i<48){F=B^C^D;g=(3*i+5)&15}else{F=C^(B|~D);g=(7*i)&15}
F=(F+A+K[i]+w[o+g])|0;A=D;D=C;C=B;var sh=S[(i>>4)*4+(i&3)];B=(B+((F<<sh)|(F>>>(32-sh))))|0}a0=(a0+A)|0;b0=(b0+B)|0;c0=(c0+C)|0;d0=(d0+D)|0}
function hx(v){var r='';for(var j=0;j<4;j++)r+=('0'+((v>>>(j*8))&255).toString(16)).slice(-2);return r}return hx(a0)+hx(b0)+hx(c0)+hx(d0)}
async function sha(a,s){var d=await crypto.subtle.digest(a,new TextEncoder().encode(s));return Array.from(new Uint8Array(d)).map(function(b){return('0'+b.toString(16)).slice(-2)}).join('')}
async function go(){var s=$('in').value,H=[['MD5',md5(s)]];if(crypto.subtle){for(var a of ['SHA-1','SHA-256','SHA-384','SHA-512'])H.push([a,await sha(a,s)])}
$('o').innerHTML=H.map(function(h){return '<div class="box" style="margin:8px 0"><b>'+h[0]+'</b><div style="word-break:break-all;font-family:monospace">'+h[1]+'</div></div>'}).join('')}
$('in').addEventListener('input',go);go();""",
  how="<p>MD5 and SHA-1 are fine for checksums but are not secure for passwords or signatures; use SHA-256 or stronger for security work.</p>")
# 11 uuid
T("uuid-generator", "UUID Generator (v4)", "Generate random version 4 UUIDs / GUIDs in bulk.",
  bx('<div class="row">' + fld("n", "How many", "number", 5) + '</div><p>' + btn("go", "Generate") + " " + btn("cp", "Copy all") + '</p>' + ta("out", 8, "", True)),
  r"""function u(){if(crypto.randomUUID)return crypto.randomUUID();var b=crypto.getRandomValues(new Uint8Array(16));b[6]=b[6]&15|64;b[8]=b[8]&63|128;var h=Array.from(b,function(x){return('0'+x.toString(16)).slice(-2)}).join('');return h.slice(0,8)+'-'+h.slice(8,12)+'-'+h.slice(12,16)+'-'+h.slice(16,20)+'-'+h.slice(20)}
$('go').onclick=function(){var n=Math.max(1,Math.min(1000,parseInt($('n').value,10)||1)),a=[];for(var i=0;i<n;i++)a.push(u());$('out').value=a.join('\n')};$('cp').onclick=function(){copy($('out').value,this)};$('go').click();""")
# 12 password
T("password-generator", "Password Generator – Strong & Random", "Create strong random passwords with your browser's secure random generator. Nothing is sent anywhere.",
  bx('<div class="row">' + fld("len", "Length", "number", 16) + '</div><p><label><input type="checkbox" id="lo" checked> a-z</label> <label><input type="checkbox" id="up" checked> A-Z</label> <label><input type="checkbox" id="di" checked> 0-9</label> <label><input type="checkbox" id="sy" checked> !@#$%</label> <label><input type="checkbox" id="am"> avoid look-alikes (0 O l 1 I)</label></p><p>' + btn("go", "Generate") + " " + btn("cp", "Copy") + '</p><div class="res" id="pw" style="word-break:break-all;font-family:monospace;font-size:20px"></div><p id="st" style="color:var(--mut)"></p>'),
  r"""function go(){var set='';if($('lo').checked)set+='abcdefghijkmnopqrstuvwxyz'+($('am').checked?'':'l');if($('up').checked)set+='ABCDEFGHJKLMNPQRSTUVWXYZ'+($('am').checked?'':'IO');if($('di').checked)set+=$('am').checked?'23456789':'0123456789';if($('sy').checked)set+='!@#$%^&*()-_=+[]{};:,.?';
if(!set){$('pw').textContent='';$('st').textContent='Select at least one character type.';return}var n=Math.max(4,Math.min(128,parseInt($('len').value,10)||16)),p='';for(var i=0;i<n;i++)p+=set.charAt(ri(set.length));$('pw').textContent=p;var bits=Math.round(n*Math.log2(set.length));$('st').textContent='About '+bits+' bits of entropy — '+(bits>=100?'very strong':bits>=70?'strong':bits>=50?'okay':'weak')}
$('go').onclick=go;$('cp').onclick=function(){copy($('pw').textContent,this)};go();""")
# 13 regex
T("regex-tester", "Regex Tester", "Test JavaScript regular expressions with live match highlighting and capture groups.",
  bx('<div class="row">' + fld("re", "Pattern", "text", r"(\w+)@(\w+)\.com") + fld("fl", "Flags", "text", "g") + '</div><p>' + ta("txt", 6, "Test text", False) + '</p><div id="o"></div>'),
  r"""function go(){var o=$('o'),t=$('txt').value,re;try{var f=$('fl').value.replace(/[^dgimsuvy]/g,'');re=new RegExp($('re').value,f.indexOf('g')<0?f+'g':f)}catch(e){o.textContent='Invalid pattern: '+e.message;return}
var m,out='',last=0,list=[],n=0;re.lastIndex=0;while((m=re.exec(t))&&n<500){n++;out+=esc(t.slice(last,m.index))+'<mark>'+esc(m[0])+'</mark>';last=m.index+m[0].length;list.push(m);if(m[0]==='')re.lastIndex++}out+=esc(t.slice(last));
o.innerHTML='<p><b>'+list.length+'</b> match'+(list.length===1?'':'es')+'</p><pre style="white-space:pre-wrap">'+out+'</pre>'+list.map(function(m,i){return '<div>#'+(i+1)+' at '+m.index+': <code>'+esc(m[0])+'</code>'+(m.length>1?' groups: '+Array.prototype.slice.call(m,1).map(function(g){return '<code>'+esc(String(g))+'</code>'}).join(', '):'')+'</div>'}).join('')}
document.querySelectorAll('input,textarea').forEach(function(e){e.addEventListener('input',go)});go();""")
# 14 diff
T("diff-checker", "Text Diff Checker – Compare Two Texts", "Paste two versions of a text and see added and removed lines side by side.",
  bx('<div class="row"><div style="flex:1 1 300px">' + ta("a", 10, "Original text") + '</div><div style="flex:1 1 300px">' + ta("b", 10, "Changed text") + '</div></div><p>' + btn("go", "Compare") + '</p><div id="o" style="font-family:monospace;white-space:pre-wrap"></div>'),
  r"""$('go').onclick=function(){var A=$('a').value.split('\n'),B=$('b').value.split('\n');if(A.length>1500||B.length>1500){$('o').textContent='Please compare up to 1,500 lines at a time.';return}
var n=A.length,m=B.length,T=new Uint16Array((n+1)*(m+1)),W=m+1,i,j;for(i=n-1;i>=0;i--)for(j=m-1;j>=0;j--)T[i*W+j]=A[i]===B[j]?T[(i+1)*W+j+1]+1:Math.max(T[(i+1)*W+j],T[i*W+j+1]);
var out=[],add=0,del=0;i=0;j=0;while(i<n&&j<m){if(A[i]===B[j]){out.push('<div>  '+esc(A[i])+'</div>');i++;j++}else if(T[(i+1)*W+j]>=T[i*W+j+1]){out.push('<div style="background:rgba(220,60,60,.18)">- '+esc(A[i])+'</div>');del++;i++}else{out.push('<div style="background:rgba(40,160,80,.2)">+ '+esc(B[j])+'</div>');add++;j++}}
while(i<n){out.push('<div style="background:rgba(220,60,60,.18)">- '+esc(A[i])+'</div>');del++;i++}while(j<m){out.push('<div style="background:rgba(40,160,80,.2)">+ '+esc(B[j])+'</div>');add++;j++}
$('o').innerHTML='<p><b>'+add+'</b> added · <b>'+del+'</b> removed'+(add+del?'':' — texts are identical')+'</p>'+out.join('')};""")
# 15 dedupe
T("remove-duplicate-lines", "Remove Duplicate Lines", "Delete duplicate lines from a list, with options to trim, ignore case and sort.",
  bx(ta("in", 10, "One item per line") + '<p><label><input type="checkbox" id="tr" checked> trim spaces</label> <label><input type="checkbox" id="ic"> ignore case</label> <label><input type="checkbox" id="ee" checked> remove empty lines</label> <label><input type="checkbox" id="so"> sort A→Z</label></p><p>' + btn("go", "Remove duplicates") + " " + btn("cp", "Copy") + '</p><p id="st"></p>' + ta("out", 10, "", True)),
  r"""$('go').onclick=function(){var L=$('in').value.split(/\r?\n/),seen={},out=[],tr=$('tr').checked,ic=$('ic').checked,ee=$('ee').checked;L.forEach(function(l){if(tr)l=l.trim();if(ee&&!l)return;var k=ic?l.toLowerCase():l;if(seen[k])return;seen[k]=1;out.push(l)});if($('so').checked)out.sort(function(a,b){return a.localeCompare(b)});$('out').value=out.join('\n');$('st').textContent=(L.length-out.length)+' removed, '+out.length+' kept'};$('cp').onclick=function(){copy($('out').value,this)};""")
# 16 slug
T("text-to-slug", "Text to Slug Converter", "Turn any title into a clean, SEO-friendly URL slug.",
  bx(fld("in", "Title or text", "text", "", ph="My Awesome Blog Post!").replace("data-f", "") + '<div class="res" id="o" style="word-break:break-all;font-family:monospace;font-size:20px"></div><p>' + btn("cp", "Copy slug") + '</p>'),
  r"""function go(){var s=$('in').value.normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase().replace(/&/g,' and ').replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'');$('o').textContent=s}$('in').addEventListener('input',go);$('cp').onclick=function(){copy($('o').textContent,this)};go();""")
# 17 random number
T("random-number-generator", "Random Number Generator", "Generate random numbers in any range, with or without repeats.",
  bx('<div class="row">' + fld("mn", "Minimum", "number", 1) + fld("mx", "Maximum", "number", 100) + fld("c", "How many", "number", 1) + '</div><p><label><input type="checkbox" id="un"> no repeats</label></p><p>' + btn("go", "Generate") + '</p><div class="res" id="o" style="word-break:break-word"></div>'),
  r"""$('go').onclick=function(){var a=Math.ceil(+$('mn').value),b=Math.floor(+$('mx').value),c=Math.max(1,Math.min(1000,parseInt($('c').value,10)||1));if(!(b>=a)){$('o').textContent='Maximum must be ≥ minimum.';return}var span=b-a+1,out=[];if($('un').checked){if(c>span){$('o').textContent='Not enough unique numbers in that range.';return}var seen={};while(out.length<c){var x=a+ri(span);if(!seen[x]){seen[x]=1;out.push(x)}}}else for(var i=0;i<c;i++)out.push(a+ri(span));$('o').textContent=out.join(', ')};$('go').click();""")
# 18 timestamp
T("unix-timestamp-converter", "Unix Timestamp Converter", "Convert Unix timestamps (seconds or milliseconds) to dates, and dates to timestamps.",
  bx('<p>Current Unix time: <b id="now"></b></p><div class="row">' + fld("ts", "Timestamp", "text", "", ph="e.g. 1700000000").replace("data-f", "") + '</div><div id="o1" style="margin:10px 0"></div><div class="row">' + fld("dt", "Date & time (your local time)", "datetime-local", "").replace("data-f", "") + '</div><div id="o2" style="margin-top:10px"></div>'),
  r"""function rel(ms){var s=Math.round((ms-Date.now())/1000),a=Math.abs(s),u=a<60?[a,'second']:a<3600?[Math.round(a/60),'minute']:a<86400?[Math.round(a/3600),'hour']:[Math.round(a/86400),'day'];return s>=0?'in '+u[0]+' '+u[1]+(u[0]===1?'':'s'):u[0]+' '+u[1]+(u[0]===1?'':'s')+' ago'}
function g1(){var v=$('ts').value.trim(),n=Number(v);if(!v||!isFinite(n)){$('o1').textContent='';return}var ms=Math.abs(n)<1e11?n*1000:n,d=new Date(ms);if(isNaN(d)){$('o1').textContent='Out of range';return}$('o1').innerHTML='<p>UTC: <b>'+d.toISOString()+'</b></p><p>Your time: <b>'+d.toString()+'</b></p><p>'+rel(ms)+' ('+(Math.abs(n)<1e11?'seconds':'milliseconds')+' detected)</p>'}
function g2(){var v=$('dt').value;if(!v){$('o2').textContent='';return}var d=new Date(v);$('o2').innerHTML='<p>Seconds: <b>'+Math.floor(d/1000)+'</b></p><p>Milliseconds: <b>'+d.getTime()+'</b></p>'}
$('ts').addEventListener('input',g1);$('dt').addEventListener('input',g2);function tick(){$('now').textContent=Math.floor(Date.now()/1000)}tick();setInterval(tick,1000);""")
# 19 color converter
T("color-converter", "HEX to RGB to HSL Color Converter", "Convert colors between HEX, RGB and HSL and preview them live.",
  bx('<div class="row">' + fld("in", "Color (hex, rgb() or hsl())", "text", "#0b6bcb").replace("data-f", "") + '<label style="display:flex;flex-direction:column;gap:4px">Picker<input id="pk" type="color" value="#0b6bcb" style="padding:2px;min-width:70px;height:44px"></label></div><div id="sw" style="height:70px;border-radius:10px;border:1px solid var(--bd);margin:12px 0"></div><div id="o"></div>'),
  r"""function h2r(h,s,l){h=((h%360)+360)%360;s/=100;l/=100;var c=(1-Math.abs(2*l-1))*s,x=c*(1-Math.abs((h/60)%2-1)),m=l-c/2,r,g,b;if(h<60){r=c;g=x;b=0}else if(h<120){r=x;g=c;b=0}else if(h<180){r=0;g=c;b=x}else if(h<240){r=0;g=x;b=c}else if(h<300){r=x;g=0;b=c}else{r=c;g=0;b=x}return[r,g,b].map(function(v){return Math.round((v+m)*255)})}
function r2h(r,g,b){r/=255;g/=255;b/=255;var M=Math.max(r,g,b),m=Math.min(r,g,b),d=M-m,h=0,l=(M+m)/2,s=d?d/(1-Math.abs(2*l-1)):0;if(d){if(M===r)h=((g-b)/d)%6;else if(M===g)h=(b-r)/d+2;else h=(r-g)/d+4;h*=60;if(h<0)h+=360}return[Math.round(h),Math.round(s*100),Math.round(l*100)]}
function parse(s){s=s.trim().toLowerCase();var m=s.match(/^#?([0-9a-f]{3}|[0-9a-f]{6})$/);if(m){var h=m[1];if(h.length===3)h=h.replace(/./g,'$&$&');return[parseInt(h.slice(0,2),16),parseInt(h.slice(2,4),16),parseInt(h.slice(4,6),16)]}
m=s.match(/^rgb\(?\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)\s*\)?$/);if(m)return[+m[1],+m[2],+m[3]].map(function(v){return Math.min(255,v)});
m=s.match(/^hsl\(?\s*(\d+(?:\.\d+)?)[\s,]+(\d+(?:\.\d+)?)%?[\s,]+(\d+(?:\.\d+)?)%?\s*\)?$/);if(m)return h2r(+m[1],+m[2],+m[3]);return null}
function hex(c){return'#'+c.map(function(v){return('0'+v.toString(16)).slice(-2)}).join('').toUpperCase()}
function show(c){var hs=r2h(c[0],c[1],c[2]);$('sw').style.background=hex(c);$('pk').value=hex(c).toLowerCase();$('o').innerHTML=[['HEX',hex(c)],['RGB','rgb('+c.join(', ')+')'],['HSL','hsl('+hs[0]+', '+hs[1]+'%, '+hs[2]+'%)']].map(function(r){return'<div class="box" style="margin:8px 0"><b>'+r[0]+'</b> <span style="font-family:monospace">'+r[1]+'</span></div>'}).join('')}
$('in').addEventListener('input',function(){var c=parse(this.value);if(c)show(c)});$('pk').addEventListener('input',function(){$('in').value=this.value;show(parse(this.value))});show(parse('#0b6bcb'));""")
# 20 number base
T("number-base-converter", "Number Base Converter – Binary, Decimal, Hex, Octal", "Convert numbers between binary, octal, decimal, hexadecimal and base 36.",
  bx('<div class="row">' + fld("in", "Number", "text", "255").replace("data-f", "") + fld("b", "From base", opts=[("2", "Binary (2)"), ("8", "Octal (8)"), ("10", "Decimal (10)"), ("16", "Hex (16)"), ("36", "Base 36")], default="10").replace("data-f", "") + '</div><div id="o" style="margin-top:12px"></div>'),
  r"""function pb(s,b){s=s.trim().toLowerCase().replace(/^0[xbo]/,'').replace(/[\s_]/g,'');if(!s)return null;var n=0n,B=BigInt(b);for(var i=0;i<s.length;i++){var d=parseInt(s.charAt(i),36);if(isNaN(d)||d>=b)return null;n=n*B+BigInt(d)}return n}
function go(){var n=pb($('in').value,parseInt($('b').value,10));if(n===null){$('o').innerHTML='<p>Enter a valid number for the chosen base.</p>';return}$('o').innerHTML=[[2,'Binary'],[8,'Octal'],[10,'Decimal'],[16,'Hexadecimal'],[32,'Base 32'],[36,'Base 36']].map(function(r){return'<div class="box" style="margin:8px 0"><b>'+r[1]+'</b> <span style="font-family:monospace;word-break:break-all">'+n.toString(r[0]).toUpperCase()+'</span></div>'}).join('')}
$('in').addEventListener('input',go);$('b').addEventListener('change',go);go();""")
# 21 text to binary
T("text-to-binary-converter", "Text to Binary Converter", "Convert text to binary (and binary back to text). Supports UTF-8.",
  bx(ta("in", 5, "Type text, or paste binary like 01001000 01101001") + '<p>' + btn("e", "Text → Binary") + " " + btn("d", "Binary → Text") + " " + btn("cp", "Copy") + '</p><p id="st" style="color:#c0392b"></p>' + ta("out", 5, "", True)),
  r"""$('e').onclick=function(){$('st').textContent='';$('out').value=Array.from(new TextEncoder().encode($('in').value)).map(function(b){return('00000000'+b.toString(2)).slice(-8)}).join(' ')};
$('d').onclick=function(){try{var s=$('in').value.replace(/[^01]/g,'');if(!s||s.length%8)throw 0;var b=new Uint8Array(s.length/8);for(var i=0;i<b.length;i++)b[i]=parseInt(s.substr(i*8,8),2);$('st').textContent='';$('out').value=new TextDecoder('utf-8',{fatal:true}).decode(b)}catch(e){$('st').textContent='Enter binary in 8-bit groups.'}};$('cp').onclick=function(){copy($('out').value,this)};""")
# 22 roman
T("roman-numeral-converter", "Roman Numeral Converter", "Convert numbers (1–3999) to Roman numerals and Roman numerals to numbers.",
  bx('<div class="row">' + fld("n", "Number (1–3999)", "number", 2026).replace("data-f", "") + fld("r", "Roman numeral", "text", "").replace("data-f", "") + '</div><div class="res" id="o"></div>'),
  r"""function toR(n){var M=[[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']],r='';M.forEach(function(p){while(n>=p[0]){r+=p[1];n-=p[0]}});return r}
function fromR(s){s=s.toUpperCase();if(!s||!/^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$/.test(s))return null;var v={I:1,V:5,X:10,L:50,C:100,D:500,M:1000},t=0;for(var i=0;i<s.length;i++){var a=v[s.charAt(i)],b=v[s.charAt(i+1)]||0;t+=a<b?-a:a}return t}
$('n').addEventListener('input',function(){var n=parseInt(this.value,10);$('r').value='';$('o').textContent=n>=1&&n<=3999?toR(n):'Enter 1–3999'});
$('r').addEventListener('input',function(){var v=fromR(this.value);$('n').value='';$('o').textContent=v===null?(this.value?'Not a valid Roman numeral':''):v});$('n').dispatchEvent(new Event('input'));""",
  how="<p>Roman numerals use I=1, V=5, X=10, L=50, C=100, D=500, M=1000. A smaller symbol before a larger one is subtracted (IV = 4, IX = 9).</p>")
# 23 number to words
T("number-to-words-converter", "Number to Words Converter", "Write any number in English words (for cheques, forms and contracts).",
  bx(fld("in", "Number", "text", "1234567.89").replace("data-f", "") + '<div class="res" id="o" style="font-size:22px;word-break:break-word"></div><p>' + btn("cp", "Copy") + '</p>'),
  r"""var O=['zero','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen'],TN=['','','twenty','thirty','forty','fifty','sixty','seventy','eighty','ninety'],SC=['','thousand','million','billion','trillion','quadrillion','quintillion'];
function ch(n){var s='';if(n>=100){s+=O[Math.floor(n/100)]+' hundred';n%=100;if(n)s+=' '}if(n>=20)s+=TN[Math.floor(n/10)]+(n%10?'-'+O[n%10]:'');else if(n>0)s+=O[n];return s}
function words(str){str=str.replace(/[,\s]/g,'');var neg=false;if(str.charAt(0)==='-'){neg=true;str=str.slice(1)}if(!/^\d*\.?\d*$/.test(str)||!/\d/.test(str))return null;var p=str.split('.'),ip=(p[0]||'0').replace(/^0+(?=\d)/,'');if(ip.length>21)return'Number too large';
var parts=[],i=ip.length,k=0;while(i>0){var c=parseInt(ip.slice(Math.max(0,i-3),i),10);if(c)parts.unshift(ch(c)+(SC[k]?' '+SC[k]:''));i-=3;k++}var r=parts.length?parts.join(' '):'zero';if(p[1])r+=' point '+p[1].split('').map(function(d){return O[+d]}).join(' ');return(neg?'minus ':'')+r}
function go(){var w=words($('in').value);$('o').textContent=w===null?'Enter a number':w}$('in').addEventListener('input',go);$('cp').onclick=function(){copy($('o').textContent,this)};go();""")
# 24 morse
T("morse-code-translator", "Morse Code Translator", "Translate text to Morse code and Morse back to text. Use spaces between letters and / between words.",
  bx(ta("in", 5, "Text or Morse (.... . .-.. .-.. ---)") + '<p>' + btn("e", "Text → Morse") + " " + btn("d", "Morse → Text") + " " + btn("cp", "Copy") + '</p>' + ta("out", 5, "", True)),
  r"""var M={A:'.-',B:'-...',C:'-.-.',D:'-..',E:'.',F:'..-.',G:'--.',H:'....',I:'..',J:'.---',K:'-.-',L:'.-..',M:'--',N:'-.',O:'---',P:'.--.',Q:'--.-',R:'.-.',S:'...',T:'-',U:'..-',V:'...-',W:'.--',X:'-..-',Y:'-.--',Z:'--..',0:'-----',1:'.----',2:'..---',3:'...--',4:'....-',5:'.....',6:'-....',7:'--...',8:'---..',9:'----.','.':'.-.-.-',',':'--..--','?':'..--..',"'":'.----.','!':'-.-.--','/':'-..-.','(':'-.--.',')':'-.--.-','&':'.-...',':':'---...',';':'-.-.-.','=':'-...-','+':'.-.-.','-':'-....-','"':'.-..-.','@':'.--.-.'},R={};Object.keys(M).forEach(function(k){R[M[k]]=k});
$('e').onclick=function(){$('out').value=$('in').value.toUpperCase().split(/\s+/).map(function(w){return w.split('').map(function(c){return M[c]||''}).filter(Boolean).join(' ')}).join(' / ')};
$('d').onclick=function(){$('out').value=$('in').value.trim().split(/\s*\/\s*|\s{3,}/).map(function(w){return w.split(/\s+/).map(function(c){return R[c]||'?'}).join('')}).join(' ')};$('cp').onclick=function(){copy($('out').value,this)};""")
# 25 markdown
T("markdown-preview", "Markdown Previewer", "Type Markdown on the left and see the formatted result live.",
  bx('<div class="row"><div style="flex:1 1 300px">' + ta("in", 14, "# Title\n\nSome **bold** text, *italic*, `code` and a [link](https://example.com).\n\n- item one\n- item two") + '</div><div id="o" style="flex:1 1 300px;min-height:200px;padding:10px;border:1px solid var(--bd);border-radius:8px"></div></div>'),
  r"""function inl(t){return t.replace(/`([^`]+)`/g,'<code>$1</code>').replace(/\*\*([^*]+)\*\*/g,'<strong>$1</strong>').replace(/\*([^*]+)\*/g,'<em>$1</em>').replace(/\[([^\]]+)\]\((https?:\/\/[^)\s]+|mailto:[^)\s]+)\)/g,'<a href="$2" rel="noopener nofollow">$1</a>')}
function md(s){s=esc(s);var L=s.split('\n'),out=[],list=null,code=false,para=[];function fl(){if(para.length){out.push('<p>'+inl(para.join(' '))+'</p>');para=[]}}function el(){if(list){out.push('</'+list+'>');list=null}}
L.forEach(function(l){var m;if(/^```/.test(l)){fl();el();out.push(code?'</pre>':'<pre>');code=!code;return}if(code){out.push(l+'\n');return}
if(m=l.match(/^(#{1,6})\s+(.*)$/)){fl();el();out.push('<h'+m[1].length+'>'+inl(m[2])+'</h'+m[1].length+'>');return}
if(m=l.match(/^\s*[-*+]\s+(.*)$/)){fl();if(list!=='ul'){el();out.push('<ul>');list='ul'}out.push('<li>'+inl(m[1])+'</li>');return}
if(m=l.match(/^\s*\d+[.)]\s+(.*)$/)){fl();if(list!=='ol'){el();out.push('<ol>');list='ol'}out.push('<li>'+inl(m[1])+'</li>');return}
if(m=l.match(/^&gt;\s?(.*)$/)){fl();el();out.push('<blockquote>'+inl(m[1])+'</blockquote>');return}
if(/^---+$/.test(l.trim())){fl();el();out.push('<hr>');return}if(!l.trim()){fl();el();return}el();para.push(l.trim())});fl();el();if(code)out.push('</pre>');return out.join('')}
function go(){$('o').innerHTML=md($('in').value)}$('in').addEventListener('input',go);go();""",
  how="<p>Supports headings, bold, italic, inline code, code blocks, lists, quotes, links and horizontal rules.</p>")
# 26 fancy text
FANCY = [("Bold", 0x1D400, 0x1D41A, 0x1D7CE), ("Bold Italic", 0x1D468, 0x1D482, None), ("Bold Script", 0x1D4D0, 0x1D4EA, None), ("Bold Fraktur", 0x1D56C, 0x1D586, None),
         ("Monospace", 0x1D670, 0x1D68A, 0x1D7F6), ("Sans", 0x1D5A0, 0x1D5BA, 0x1D7E2), ("Sans Bold", 0x1D5D4, 0x1D5EE, 0x1D7EC), ("Sans Italic", 0x1D608, 0x1D622, None), ("Sans Bold Italic", 0x1D63C, 0x1D656, None)]
T("fancy-text-generator", "Fancy Text Generator – Cool Fonts to Copy & Paste", "Turn plain text into bold, script, monospace and other Unicode fonts for bios, usernames and posts.",
  bx(fld("in", "Your text", "text", "Hello World").replace("data-f", "")) + '<div id="o"></div>',
  "var ST=" + json.dumps([[n, a, b, d] for n, a, b, d in FANCY]) + r""";
function conv(s,st){var A=st[1],a=st[2],d=st[3],r='';for(var ch of s){var c=ch.codePointAt(0);if(c>=65&&c<=90)r+=String.fromCodePoint(A+c-65);else if(c>=97&&c<=122)r+=String.fromCodePoint(a+c-97);else if(c>=48&&c<=57&&d!==null)r+=String.fromCodePoint(d+c-48);else r+=ch}return r}
var CIR='ⒶⒷⒸⒹⒺⒻⒼⒽⒾⒿⓀⓁⓂⓃⓄⓅⓆⓇⓈⓉⓊⓋⓌⓍⓎⓏ',cir='ⓐⓑⓒⓓⓔⓕⓖⓗⓘⓙⓚⓛⓜⓝⓞⓟⓠⓡⓢⓣⓤⓥⓦⓧⓨⓩ',UD={a:'ɐ',b:'q',c:'ɔ',d:'p',e:'ǝ',f:'ɟ',g:'ƃ',h:'ɥ',i:'ᴉ',j:'ɾ',k:'ʞ',l:'l',m:'ɯ',n:'u',o:'o',p:'d',q:'b',r:'ɹ',s:'s',t:'ʇ',u:'n',v:'ʌ',w:'ʍ',x:'x',y:'ʎ',z:'z'};
function go(){var s=$('in').value||'',R=ST.map(function(st){return[st[0],conv(s,st)]});
R.push(['Circled',s.replace(/[A-Z]/g,function(c){return CIR.charAt(c.charCodeAt(0)-65)}).replace(/[a-z]/g,function(c){return cir.charAt(c.charCodeAt(0)-97)})]);
R.push(['Upside down',s.toLowerCase().split('').map(function(c){return UD[c]||c}).reverse().join('')]);
R.push(['Strikethrough',Array.from(s).map(function(c){return c+'̶'}).join('')]);R.push(['Underline',Array.from(s).map(function(c){return c+'̲'}).join('')]);
$('o').innerHTML=R.map(function(r,i){return'<div class="box" style="margin:8px 0;display:flex;gap:10px;align-items:center;justify-content:space-between"><div><div style="color:var(--mut);font-size:12px">'+r[0]+'</div><div style="font-size:20px;word-break:break-all">'+esc(r[1])+'</div></div><button type="button" data-i="'+i+'" style="padding:6px 12px;border-radius:8px;border:1px solid var(--bd);background:var(--bg);color:var(--fg);cursor:pointer">Copy</button></div>'}).join('');
document.querySelectorAll('[data-i]').forEach(function(b){b.onclick=function(){copy(R[b.getAttribute('data-i')][1],b)}})}
$('in').addEventListener('input',go);go();""",
  how="<p>These are Unicode characters, so they work anywhere text is accepted (Instagram, X, Discord, Steam). Some apps and screen readers may not display them correctly.</p>")
# 27 jwt
T("jwt-decoder", "JWT Decoder – Decode JSON Web Tokens", "Decode the header and payload of a JWT. Decoding happens locally; the signature is not verified.",
  bx(ta("in", 5, "Paste a JWT (eyJhbGciOi...)") + '<p id="st" style="color:#c0392b"></p><h3>Header</h3><pre id="h" style="white-space:pre-wrap"></pre><h3>Payload</h3><pre id="p" style="white-space:pre-wrap"></pre><p id="ex"></p>'),
  r"""function d(s){s=s.replace(/-/g,'+').replace(/_/g,'/');while(s.length%4)s+='=';var r=atob(s),b=new Uint8Array(r.length);for(var i=0;i<r.length;i++)b[i]=r.charCodeAt(i);return JSON.parse(new TextDecoder().decode(b))}
function go(){var t=$('in').value.trim().split('.');$('st').textContent='';$('h').textContent='';$('p').textContent='';$('ex').textContent='';if(!t[0])return;try{var h=d(t[0]),p=d(t[1]);$('h').textContent=JSON.stringify(h,null,2);$('p').textContent=JSON.stringify(p,null,2);if(p.exp)$('ex').textContent='Expires: '+new Date(p.exp*1000).toISOString()+(p.exp*1000<Date.now()?' (expired)':'');if(p.iat)$('ex').textContent+=' Issued: '+new Date(p.iat*1000).toISOString()}catch(e){$('st').textContent='This does not look like a valid JWT.'}}
$('in').addEventListener('input',go);""",
  how="<p><strong>Security note:</strong> a JWT payload is only encoded, not encrypted. Anyone holding the token can read it, and this tool does not verify the signature. Never paste tokens for live production accounts into any website you do not trust.</p>")
# 28 screen resolution
T("screen-resolution-checker", "What Is My Screen Resolution?", "See your screen resolution, browser window size, pixel ratio and more, live.",
  '<div class="box" id="o"></div>',
  r"""function go(){var s=screen,R=[['Screen resolution',s.width+' × '+s.height+' px'],['Browser viewport',window.innerWidth+' × '+window.innerHeight+' px'],['Device pixel ratio',String(window.devicePixelRatio)],['Actual pixels (approx.)',Math.round(s.width*window.devicePixelRatio)+' × '+Math.round(s.height*window.devicePixelRatio)+' px'],['Color depth',s.colorDepth+'-bit'],['Orientation',(s.orientation&&s.orientation.type)||(s.width>s.height?'landscape':'portrait')],['Browser',navigator.userAgent]];
$('o').innerHTML='<table>'+R.map(function(r){return'<tr><th>'+r[0]+'</th><td style="word-break:break-word">'+esc(r[1])+'</td></tr>'}).join('')+'</table>'}
window.addEventListener('resize',go);go();""",
  how="<p>Screen resolution is the size of your display in CSS pixels; multiply by the pixel ratio for the physical pixel count on high-density screens.</p>")

write("/text-tools/", page("Free Text & Developer Tools", "Word counter, case converter, JSON formatter, password generator, hash generator and more. Free, private, in your browser.", "/text-tools/",
      "<h1>Text & Developer Tools</h1><p>All free, no sign-up, and nothing leaves your browser.</p>" + ad() + '<div class="links">%s</div>' % TEXT_REL)); urls.append("/text-tools/")
for t_, p_ in TEXT_LINKS[:10]: popular.append((t_, p_))
CATS_EXTRA += '<a href="%s/text-tools/">Text & dev tools</a>' % PREFIX
