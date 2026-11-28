(function(){
var D=document,B=D.documentElement.getAttribute('data-b')||'';
function $(s,r){return (r||D).querySelector(s)}function $$(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
function toast(m){var t=D.createElement('div');t.className='toast';t.setAttribute('role','status');t.textContent=m;D.body.appendChild(t);setTimeout(function(){t.remove()},2000)}
function copy(t,m){if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).then(function(){toast(m)},function(){fb(t,m)})}else fb(t,m)}
function fb(t,m){var a=D.createElement('textarea');a.value=t;a.style.cssText='position:fixed;opacity:0';D.body.appendChild(a);a.select();var ok=false;try{ok=D.execCommand('copy')}catch(e){}a.remove();toast(ok?m:'Press Ctrl+C to copy')}
function fm(x){if(!isFinite(x))return'—';if(x===0)return'0';var a=Math.abs(x);if(a<1e-5||a>=1e15)return x.toExponential(4);var d=Math.max(0,5-Math.floor(Math.log10(a)));return Number(x.toFixed(d)).toLocaleString('en-US',{maximumFractionDigits:d})}
var Q=new URLSearchParams(location.search),EMB=Q.get('embed')==='1',CLEAN=location.origin+location.pathname;

/* ===== 1. natural-language converter ("5 ft 11 in to cm", "100 usd to eur") ===== */
var U=null,UL=null,MAP={},FX=null;
function loadUnits(){return UL||(UL=fetch(B+'/assets/units.json').then(function(r){return r.json()}).then(function(j){U=j;
function add(k,i){k=k.toLowerCase().trim();if(!k)return;(MAP[k]=MAP[k]||[]).push(i)}
j.u.forEach(function(u,i){add(u[1],i);add(u[2],i);add(u[3],i)});
Object.keys(j.al).forEach(function(k){j.u.forEach(function(u,i){if(u[1]===j.al[k])add(k,i)})})}).catch(function(){U={u:[],al:{},x:[]}}))}
function look(t){t=t.toLowerCase().replace(/\./g,'').replace(/\s+/g,' ').trim();if(MAP[t])return MAP[t];if(/s$/.test(t)&&MAP[t.slice(0,-1)])return MAP[t.slice(0,-1)];return null}
function tryParse(L,R){var re=/(-?\d*\.?\d+(?:e[+-]?\d+)?)\s*([^\d\s][^\d]*?)(?=\s*-?\d|\s*$)/g,parts=[],m,used='';
while((m=re.exec(L))){parts.push([parseFloat(m[1]),m[2].trim()]);used+=m[0]}if(!parts.length||used.replace(/\s/g,'')!==L.replace(/\s/g,''))return null;
var rc=look(R);if(!rc)return null;var cands=parts.map(function(p){return look(p[1])});if(cands.some(function(c){return!c}))return null;
for(var ri=0;ri<rc.length;ri++){var ru=U.u[rc[ri]],cat=ru[0],sel=[];
for(var k=0;k<cands.length;k++){var f=null;for(var c=0;c<cands[k].length;c++)if(U.u[cands[k][c]][0]===cat){f=cands[k][c];break}if(f===null){sel=null;break}sel.push(f)}
if(!sel)continue;if(sel.length>1&&U.c[cat]==='Temperature')continue;
var base=0;parts.forEach(function(p,i){var u=U.u[sel[i]];base+=p[0]*u[4]+u[5]});var out=(base-ru[5])/ru[4];
return{val:out,unit:ru,from:U.u[sel[0]],parts:parts.map(function(p,i){return fm(p[0])+' '+U.u[sel[i]][3]}).join(' '),multi:sel.length>1}}
return null}
function getRates(cb){var r=null;try{var c=JSON.parse(localStorage.getItem('fx2')||'null');if(c&&Date.now()-c.t<36e5)r=c.d.rates}catch(e){}if(r)return cb(r);
fetch('https://open.er-api.com/v6/latest/USD').then(function(x){return x.json()}).then(function(d){if(d.result!=='success')throw 0;try{localStorage.setItem('fx2',JSON.stringify({t:Date.now(),d:d}))}catch(e){}cb(d.rates)}).catch(function(){cb(null)})}
function answer(q,cb){loadUnits().then(function(){var s=q.toLowerCase().replace(/(\d),(?=\d{3}\b)/g,'$1').replace(/→|->|=/g,' to ').replace(/\s+/g,' ').trim();if(!/\d/.test(s))return cb('');
var seps=/ (?:to|into|in|as) /g,m,res=null;
var fx=s.match(/^(-?\d*\.?\d+)\s*([a-z]{3}) (?:to|into|in|as) ([a-z]{3})$/);
if(fx&&U.x.indexOf(fx[2].toUpperCase())>-1&&U.x.indexOf(fx[3].toUpperCase())>-1){cb('<span class="hint">Fetching live rate…</span>');return getRates(function(r){if(!r)return cb('<span class="hint">Live rates unavailable right now.</span>');var a=fx[2].toUpperCase(),b=fx[3].toUpperCase(),v=parseFloat(fx[1])/r[a]*r[b];cb('<div class="big">= '+fm(v)+' '+b+'</div><small>'+fm(parseFloat(fx[1]))+' '+a+' → '+b+' at today’s rate · <a href="'+B+'/'+a.toLowerCase()+'-to-'+b.toLowerCase()+'/">Open converter →</a></small>')})}
while((m=seps.exec(' '+s+' '))){var i=m.index,L=(' '+s+' ').slice(0,i).trim(),R=(' '+s+' ').slice(i+m[0].length).trim();res=tryParse(L,R);if(res)break;seps.lastIndex=m.index+1}
if(!res)return cb('');
var link=(!res.multi&&res.from[0]===res.unit[0])?'<a href="'+B+'/'+res.from[6]+'-to-'+res.unit[6]+'/">Open converter →</a>':'';
cb('<div class="big">= '+fm(res.val)+' '+esc(res.unit[3])+'</div><small>'+esc(res.parts)+' → '+esc(res.unit[2])+' · '+link+'</small>')})}
window.UF={answer:answer};

/* ===== 2. shareable results: every input lives in the URL ===== */
var fields=$$('[data-f]');if(!fields.length&&$('#r')&&$('#v'))fields=$$('#v,#f,#t');
fields=fields.filter(function(e){return e.id&&e.type!=='file'&&e.type!=='password'});
if(fields.length&&!EMB||(fields.length&&EMB)){
var defs={};fields.forEach(function(e){defs[e.id]=e.value});
fields.forEach(function(e){if(Q.has(e.id)){e.value=Q.get(e.id);e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}});
function stateUrl(){var p=[];fields.forEach(function(e){if(e.value!==''&&e.value!==defs[e.id])p.push(encodeURIComponent(e.id)+'='+encodeURIComponent(e.value))});return CLEAN+(p.length?'?'+p.join('&'):'')}
var tm;function sync(){clearTimeout(tm);tm=setTimeout(function(){var u=stateUrl();if(u.length<1800){var keep=EMB?'&embed=1':'';try{history.replaceState(null,'',u.replace(location.origin,'')+(keep?(u.indexOf('?')>-1?keep:'?embed=1'):''))}catch(e){}}},400)}
fields.forEach(function(e){e.addEventListener('input',sync);e.addEventListener('change',sync)});
var bar=$('.tbar');if(bar&&!EMB){var b=D.createElement('button');b.type='button';b.textContent='🔗 Copy link to this result';b.addEventListener('click',function(){var u=stateUrl();if(u.length>1800)return toast('Too much text to put in a link');copy(u,'Link copied. It reopens with your numbers.')});bar.appendChild(b);
if(navigator.share){var s=D.createElement('button');s.type='button';s.textContent='Share result';s.addEventListener('click',function(){var o=$('#o')||$('#r');navigator.share({title:D.title,text:o?o.innerText.split('\n')[0]:'',url:stateUrl()}).catch(function(){})});bar.appendChild(s)}}}

/* ===== 3. installable, works offline ===== */
if('serviceWorker' in navigator&&/^https?:$/.test(location.protocol)&&!EMB){navigator.serviceWorker.register(B+'/sw.js',{scope:B+'/'}).catch(function(){})}
var dp=null;window.addEventListener('beforeinstallprompt',function(e){e.preventDefault();dp=e;var s=$('#installbtn');if(s)s.hidden=false});
var ib=$('#installbtn');if(ib)ib.addEventListener('click',function(){if(dp){dp.prompt();dp=null;ib.hidden=true}});
window.addEventListener('offline',function(){toast('You are offline. Tools you have opened before still work.')});

/* ===== 4. privacy meter: what has this page contacted? ===== */
var main=$('main'),LAB=[[/er-api\.com$/,'live exchange rates (rates are downloaded; nothing you type is sent)'],[/googlesyndication|doubleclick|google\.com|gstatic|googleadservices/,'Google ads'],[/plausible\.io$/,'cookieless analytics']];
if(main&&main.hasAttribute('data-tool')&&!EMB&&window.PerformanceObserver){
var ext={},chip=D.createElement('div');chip.className='priv';var h1=$('h1',main),anchor=h1&&h1.nextElementSibling;
if(anchor){anchor.parentNode.insertBefore(chip,anchor.nextSibling);
function lab(h){for(var i=0;i<LAB.length;i++)if(LAB[i][0].test(h))return LAB[i][1];return h}
function render(){var k=Object.keys(ext);chip.innerHTML='<button type="button" aria-expanded="false">🔒 '+(k.length?k.length+' outside server'+(k.length>1?'s':'')+' contacted since you opened this page':'Private: 0 outside servers contacted since you opened this page')+' <u>details</u></button><div hidden><p>Your numbers, text and files are processed in your browser and are not sent to us.'+(k.length?'':' This page has not contacted any other server.')+'</p>'+(k.length?'<ul>'+k.map(function(h){return'<li><b>'+esc(h)+'</b>: '+esc(lab(h))+'</li>'}).join('')+'</ul>':'')+'<p>Check it yourself: open your browser’s developer tools, choose the Network tab and use the tool.</p></div>';
var bt=$('button',chip),dv=$('div',chip);bt.addEventListener('click',function(){dv.hidden=!dv.hidden;bt.setAttribute('aria-expanded',String(!dv.hidden))})}
render();try{new PerformanceObserver(function(l){var ch=false;l.getEntries().forEach(function(e){try{var u=new URL(e.name,location.href);if(u.origin!==location.origin&&!ext[u.host]){ext[u.host]=1;ch=true}}catch(x){}});if(ch){var open=$('div',chip)&&!$('div',chip).hidden;render();if(open){$('div',chip).hidden=false}}}).observe({type:'resource',buffered:true})}catch(e){}}}

/* ===== 5. embed any tool ===== */
if(EMB){D.documentElement.className+=' emb';var mt=D.createElement('meta');mt.name='robots';mt.content='noindex';D.head.appendChild(mt);
var pw=D.createElement('a');pw.className='powered';pw.target='_blank';pw.rel='noopener';pw.href=CLEAN;pw.textContent='Free tool by '+(D.documentElement.getAttribute('data-s')||'us')+' – open the full version ↗';if(main)main.appendChild(pw);
function ph(){try{parent.postMessage({type:'uf-height',h:D.documentElement.scrollHeight},'*')}catch(e){}}window.addEventListener('load',ph);if(window.ResizeObserver)new ResizeObserver(ph).observe(D.body)}
var eb=$('[data-embed]'),ebx=$('.embedbox');if(eb&&ebx){eb.addEventListener('click',function(){ebx.hidden=!ebx.hidden;if(!ebx.hidden){var h1=$('h1');var code='<iframe src="'+CLEAN+'?embed=1" title="'+esc(h1?h1.textContent:D.title)+'" width="100%" height="520" style="border:1px solid #d0d7de;border-radius:12px;max-width:720px" loading="lazy"></iframe>\n<script>addEventListener("message",function(e){if(e.data&&e.data.type==="uf-height"){var f=document.querySelectorAll("iframe");for(var i=0;i<f.length;i++)if(f[i].contentWindow===e.source)f[i].style.height=e.data.h+"px"}})<\/script>';var ta=$('textarea',ebx);ta.value=code;ta.focus();ta.select()}});
var cb=$('[data-copyembed]',ebx);if(cb)cb.addEventListener('click',function(){copy($('textarea',ebx).value,'Embed code copied')})}
})();
