/* Copy or save a screenshot of the tool/result on any page. html-to-image (MIT) is loaded only when the button is used. */
(function(){
var D=document,B=D.documentElement.getAttribute('data-b')||'';
function $(s,r){return (r||D).querySelector(s)}function $$(s,r){return Array.prototype.slice.call((r||D).querySelectorAll(s))}
function toast(m){var t=D.createElement('div');t.className='toast';t.setAttribute('role','status');t.textContent=m;D.body.appendChild(t);setTimeout(function(){t.remove()},2200)}
var lib=null;function load(){return lib||(lib=new Promise(function(res,rej){var s=D.createElement('script');s.src=B+'/assets/html-to-image.js';s.onload=function(){res(window.htmlToImage)};s.onerror=function(){lib=null;rej()};D.head.appendChild(s)}))}
function region(){var main=$('main'),h1=$('h1',main);if(!main||!h1)return null;var cs=getComputedStyle(D.body),wrap=D.createElement('main');wrap.className='w';wrap.style.cssText='position:absolute;left:-10000px;top:0;width:'+Math.min(main.clientWidth||760,760)+'px;padding:24px;margin:0;background:'+cs.backgroundColor+';color:'+cs.color+';font-family:'+cs.fontFamily;
$$('input,textarea,select',main).forEach(function(e){if(e.tagName==='TEXTAREA')e.textContent=e.value;else if(e.tagName==='SELECT')$$('option',e).forEach(function(o){if(o.selected)o.setAttribute('selected','');else o.removeAttribute('selected')});else if(e.type==='checkbox'||e.type==='radio'){if(e.checked)e.setAttribute('checked','');else e.removeAttribute('checked')}else e.setAttribute('value',e.value)});
var live=[],n=h1;while(n){if(n!==h1&&n.tagName==='H2')break;if(!(n.matches&&n.matches('.tbar,.priv,.toc,ins,nav,.more,.share,script,style,.embedbox,.ed-bar'))){var c=n.cloneNode(true);wrap.appendChild(c);$$('canvas',n).forEach(function(cv,i){live.push([cv,$$('canvas',c)[i]])});if(n.tagName==='CANVAS')live.push([n,c])}n=n.nextElementSibling}
live.forEach(function(p){if(!p[1])return;try{p[1].width=p[0].width;p[1].height=p[0].height;p[1].getContext('2d').drawImage(p[0],0,0)}catch(e){}});
$$('[hidden]',wrap).forEach(function(e){e.remove()});D.body.appendChild(wrap);return wrap}
function shot(mode,btn){var old=btn&&btn.textContent;if(btn){btn.disabled=true;btn.textContent='Capturing…'}
return load().then(function(h){var w=region();if(!w)throw 0;return h.toBlob(w,{pixelRatio:2,skipFonts:true,backgroundColor:getComputedStyle(D.body).backgroundColor}).then(function(b){w.remove();return b},function(e){w.remove();throw e})}).then(function(b){if(!b)throw 0;
var name=(location.pathname.replace(/^\/|\/$/g,'').split('/').pop()||'tool')+'.png';
if(mode==='copy'&&navigator.clipboard&&window.ClipboardItem){return navigator.clipboard.write([new ClipboardItem({'image/png':b})]).then(function(){toast('Image copied. Paste it anywhere.')},function(){save(b,name);toast('Copy blocked, saved as a file instead')})}
save(b,name);toast(mode==='copy'?'Copy not supported here, saved as a file':'Saved '+name)}).catch(function(){toast('Could not capture this page')}).then(function(){if(btn){btn.disabled=false;btn.textContent=old}})}
function save(b,name){var u=URL.createObjectURL(b),a=D.createElement('a');a.href=u;a.download=name;D.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},4000)}
$$('[data-shotcopy]').forEach(function(b){b.addEventListener('click',function(){shot('copy',b)})});$$('[data-shotsave]').forEach(function(b){b.addEventListener('click',function(){shot('save',b)})});
var bar=$('.tbar');if(bar){var c=D.createElement('button');c.type='button';c.textContent='📸 Copy as image';c.addEventListener('click',function(){shot('copy',c)});bar.appendChild(c);var s=D.createElement('button');s.type='button';s.textContent='⬇ PNG';s.addEventListener('click',function(){shot('save',s)});bar.appendChild(s)}
})();
