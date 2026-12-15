(function(){
var B=document.documentElement.getAttribute('data-b')||'',D=document;
function $(s,r){return (r||D).querySelector(s)}function $$(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))}
function toast(m){var t=D.createElement('div');t.className='toast';t.setAttribute('role','status');t.textContent=m;D.body.appendChild(t);setTimeout(function(){t.remove()},1800)}
function ls(k,v){try{if(v===undefined)return JSON.parse(localStorage.getItem(k)||'null');localStorage.setItem(k,JSON.stringify(v))}catch(e){return null}}
function copy(txt,msg){if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(txt).then(function(){toast(msg||'Copied')},function(){fb(txt,msg)})}else{fb(txt,msg)}}
function fb(txt,msg){var a=D.createElement('textarea');a.value=txt;a.style.position='fixed';a.style.opacity='0';D.body.appendChild(a);a.select();var ok=false;try{ok=D.execCommand('copy')}catch(e){}a.remove();toast(ok?(msg||'Copied'):'Press Ctrl+C to copy')}
/* ---- search ---- */
var IDX=null,loading=null,STOP={to:1,in:1,of:1,the:1,a:1,for:1,and:1};
function load(){return loading||(loading=fetch(B+'/search-index.json').then(function(r){return r.json()}).then(function(j){IDX=j.map(function(e){return{t:e[0],u:e[1],k:e[0].toLowerCase()}})}).catch(function(){IDX=[]}))}
function find(q,n){var T=q.toLowerCase().split(/[^a-z0-9°µ²³à-ɏ]+/).filter(Boolean),F=T.filter(function(w){return!STOP[w]});if(F.length)T=F;if(!T.length)return[];var out=[];
IDX.forEach(function(e){var s=0;for(var i=0;i<T.length;i++){var ix=e.k.indexOf(T[i]);if(ix<0){s=-1;break}s+=(ix===0||/[^a-z0-9]/.test(e.k.charAt(ix-1)))?3:1}if(s>0)out.push([s-e.k.length/300,e])});
out.sort(function(a,b){return b[0]-a[0]});return out.slice(0,n).map(function(x){return x[1]})}
function li(e){return '<a href="'+B+e.u+'">'+e.t.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</a>'}
$$('form.sf').forEach(function(f){var inp=$('input',f);if(!inp||f.hasAttribute('data-page'))return;var box=D.createElement('div');box.className='sr';box.hidden=true;f.appendChild(box);var on=-1;
function show(){load().then(function(){var q=inp.value.trim();if(!q){var rt=ls('rt')||[];box.innerHTML=rt.length?'<div class="hint">Recently used</div>'+rt.slice(0,5).map(function(e){return li({t:e[0],u:e[1]})}).join(''):'<div class="hint">Type to search all tools</div>';box.hidden=false;on=-1;return}
var r=find(q,8);box.innerHTML='<div class="ans" hidden></div>'+(r.length?r.map(li).join(''):'<div class="hint">No match. Press Enter to search all pages.</div>');box.hidden=false;on=-1;if(window.UF)UF.answer(q,function(h){var a=$('.ans',box);if(a&&h){a.innerHTML=h;a.hidden=false}})})}
inp.addEventListener('input',show);inp.addEventListener('focus',show);
inp.addEventListener('keydown',function(e){var a=$$('a',box);if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!a.length)return;on=(on+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a.forEach(function(x,i){x.classList.toggle('on',i===on)})}
else if(e.key==='Enter'&&on>=0&&a[on]){e.preventDefault();location.href=a[on].href}else if(e.key==='Escape'){box.hidden=true}});
D.addEventListener('click',function(e){if(!f.contains(e.target))box.hidden=true})});
D.addEventListener('keydown',function(e){if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(D.activeElement.tagName)){var i=$('.hd form.sf input');if(i){e.preventDefault();i.focus()}}});
/* ---- search results page ---- */
var sp=$('#sp');if(sp){var si=$('input',sp.parentNode),q0=new URLSearchParams(location.search).get('q')||'';si.value=q0;
function rs(){load().then(function(){var q=si.value.trim();sp.innerHTML='<div class="ans" hidden></div>'+(q?(function(){var r=find(q,60);return r.length?'<p>'+r.length+(r.length===60?'+':'')+' results</p><div class="links" style="flex-direction:column;gap:6px">'+r.map(li).join('')+'</div>':'<p>No tools found for “'+q.replace(/</g,'&lt;')+'”. Try a shorter word, or browse the <a href="'+B+'/all-tools/">full tool list</a>.</p>'})():'<p>Type above to search every tool and reference page.</p>');if(q&&window.UF)UF.answer(q,function(h){var a=$('.ans',sp);if(a&&h){a.innerHTML=h;a.hidden=false}})})}
si.addEventListener('input',rs);rs()}
/* ---- recently used ---- */
var m=$('main');if(m&&m.hasAttribute('data-tool')){var rt=ls('rt')||[],p=location.pathname,h1=$('h1');if(h1){rt=rt.filter(function(e){return e[1]!==p.replace(B,'')});rt.unshift([h1.textContent,p.replace(B,'')]);ls('rt',rt.slice(0,8))}}
var rc=$('#recent');if(rc){var r2=ls('rt')||[];if(r2.length){rc.hidden=false;$('.links',rc).innerHTML=r2.map(function(e){return li({t:e[0],u:e[1]})}).join('')}}
/* ---- share ---- */
var url=location.href.split('#')[0];
$$('[data-nativeshare]').forEach(function(b){if(navigator.share)b.hidden=false;b.addEventListener('click',function(){navigator.share({title:D.title,url:url}).catch(function(){})})});
$$('[data-copylink]').forEach(function(b){b.addEventListener('click',function(){copy(url,'Link copied')})});
var hs=$('.shbtn');if(hs)hs.addEventListener('click',function(){if(navigator.share){navigator.share({title:D.title,url:url}).catch(function(){})}else{var s=$('#share');if(s){s.scrollIntoView({behavior:'smooth'});var b=$('[data-copylink]',s);if(b)b.focus()}}});
/* ---- tool niceties: live region, copy result, reset, flash ---- */
var out=$('#o')||$('#r');if(out){out.setAttribute('aria-live','polite');
var bar=D.createElement('div');bar.className='tbar';var cb=D.createElement('button');cb.type='button';cb.textContent='Copy result';cb.addEventListener('click',function(){var t=(out.innerText||'').trim();if(t)copy(t,'Result copied');else toast('Nothing to copy yet')});bar.appendChild(cb);
var fs=$$('[data-f]');if($('#o')&&fs.length){var init=fs.map(function(e){return e.value});var rb=D.createElement('button');rb.type='button';rb.textContent='Reset';rb.addEventListener('click',function(){fs.forEach(function(e,i){e.value=init[i];e.dispatchEvent(new Event('input',{bubbles:true}))})});bar.appendChild(rb)}
out.parentNode.insertBefore(bar,out.nextSibling);
if(window.MutationObserver){var t;new MutationObserver(function(){out.classList.remove('flash');void out.offsetWidth;out.classList.add('flash')}).observe(out,{childList:true,characterData:true,subtree:true})}}
/* ---- table of contents for long pages ---- */
var hh=$$('main h2');if(m&&!m.hasAttribute('data-tool')&&hh.length>=6){var h=$('main h1'),n=h&&h.nextElementSibling;if(n){var d=D.createElement('details');d.className='toc';d.open=hh.length<12;var ol='<summary>On this page ('+hh.length+')</summary><ol>';hh.forEach(function(x,i){if(!x.id)x.id='s'+i;ol+='<li><a href="#'+x.id+'">'+x.textContent.replace(/</g,'&lt;')+'</a></li>'});d.innerHTML=ol+'</ol>';n.parentNode.insertBefore(d,n.nextSibling)}}
/* ---- back to top ---- */
var tt=D.createElement('button');tt.className='totop';tt.type='button';tt.setAttribute('aria-label','Back to top');tt.textContent='↑';D.body.appendChild(tt);tt.addEventListener('click',function(){window.scrollTo({top:0})});
window.addEventListener('scroll',function(){tt.style.display=window.scrollY>700?'block':'none'},{passive:true});
/* ---- Skelby: pick a random joke on each visit ---- */
$$('[data-j]').forEach(function(el){try{var a=JSON.parse(el.getAttribute('data-j'));if(a&&a.length>1){var cur=el.textContent,n=a[Math.floor(Math.random()*a.length)];if(a.length>2&&n===cur)n=a[(a.indexOf(n)+1)%a.length];el.textContent=n}}catch(e){}});
})();

/* start here: pick of the day + surprise me */
(function(){try{var sp=document.getElementById('spot');if(sp){var L=JSON.parse(sp.getAttribute('data-list')||'[]');if(L.length>1){var it=L[Math.floor(Date.now()/864e5)%L.length],a=sp.querySelector('.spot-a');a.setAttribute('href',it[2]);a.querySelector('b').textContent=it[0];a.querySelector('small').textContent=it[1]}}
var b=document.getElementById('surp');if(b)b.addEventListener('click',function(){var P=JSON.parse(b.getAttribute('data-list')||'[]');if(P.length)location.href=P[Math.floor(Math.random()*P.length)]})}catch(e){}})();

/* copy buttons on code blocks */
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-cp]');if(!b)return;var c=b.closest('.code'),t=c&&c.querySelector('code');if(!t)return;var s=t.textContent,done=function(){var o=b.textContent;b.textContent='Copied';setTimeout(function(){b.textContent=o},1400)};
if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(s).then(done,function(){});else{var a=document.createElement('textarea');a.value=s;document.body.appendChild(a);a.select();try{document.execCommand('copy');done()}catch(x){}a.remove()}});
