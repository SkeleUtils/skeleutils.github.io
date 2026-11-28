/* Screen / webcam / voice recorder using MediaRecorder. No upload, no watermark, no time limit. */
(function(){
var root=document.getElementById('rec');if(!root)return;var MODE=root.getAttribute('data-mode')||'screen',D=document;
function $(s){return root.querySelector(s)}
var isAudio=MODE==='audio',stream=null,rec=null,chunks=[],t0=0,paused=0,pt=0,iv=null,ac=null,raf=0;
root.innerHTML='<div class="ed-row">'+(MODE==='screen'?'<label><input type="checkbox" id="sys" checked> Record system/tab audio (if offered)</label><label><input type="checkbox" id="mic"> Add microphone</label>':'')+
(MODE==='webcam'?'<label><input type="checkbox" id="mic" checked> Record microphone</label>':'')+'</div>'+
'<div class="ed-row"><button type="button" class="ed-btn pri" id="start">● Start recording</button><button type="button" class="ed-btn" id="pause" hidden>❚❚ Pause</button><button type="button" class="ed-btn" id="stop" hidden>■ Stop</button><span id="tm" aria-live="polite" style="font-variant-numeric:tabular-nums"></span></div>'+
(isAudio?'<canvas id="meter" width="600" height="60" style="width:100%;max-width:600px;border:1px solid var(--bd);border-radius:10px"></canvas>':'<video id="live" muted playsinline style="width:100%;max-width:720px;border-radius:12px;background:#000;display:none"></video>')+
'<p id="msg" class="note" aria-live="polite"></p><div id="out"></div>';
function msg(t){$('#msg').textContent=t}
function fmt(s){s=Math.floor(s);var m=Math.floor(s/60);return m+':'+('0'+(s%60)).slice(-2)}
function pick(){var L=isAudio?['audio/webm;codecs=opus','audio/mp4','audio/ogg;codecs=opus','audio/webm']:['video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm'];return L.filter(function(m){return window.MediaRecorder&&MediaRecorder.isTypeSupported(m)})[0]||''}
async function getStream(){
if(MODE==='screen'){if(!navigator.mediaDevices||!navigator.mediaDevices.getDisplayMedia)throw new Error('Screen recording is not supported in this browser (try desktop Chrome, Edge or Firefox).');
var s=await navigator.mediaDevices.getDisplayMedia({video:{frameRate:30},audio:$('#sys')?$('#sys').checked:false});
if($('#mic')&&$('#mic').checked){try{var m=await navigator.mediaDevices.getUserMedia({audio:true});ac=new (window.AudioContext||window.webkitAudioContext)();var d=ac.createMediaStreamDestination();if(s.getAudioTracks().length)ac.createMediaStreamSource(new MediaStream(s.getAudioTracks())).connect(d);ac.createMediaStreamSource(m).connect(d);var out=new MediaStream(s.getVideoTracks().concat(d.stream.getAudioTracks()));out._src=[s,m];return out}catch(e){msg('Microphone unavailable, recording without it.')}}
return s}
if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia)throw new Error('Recording is not supported in this browser.');
return navigator.mediaDevices.getUserMedia(MODE==='webcam'?{video:{width:{ideal:1280},height:{ideal:720}},audio:$('#mic').checked}:{audio:{echoCancellation:true,noiseSuppression:true}})}
function meter(s){try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();var a=ac.createAnalyser();a.fftSize=256;ac.createMediaStreamSource(s).connect(a);var c=$('#meter'),x=c.getContext('2d'),b=new Uint8Array(a.frequencyBinCount);(function f(){a.getByteFrequencyData(b);x.clearRect(0,0,c.width,c.height);x.fillStyle='#e11d48';var w=c.width/b.length;for(var i=0;i<b.length;i++){var h=b[i]/255*c.height;x.fillRect(i*w,c.height-h,w-1,h)}raf=requestAnimationFrame(f)})()}catch(e){}}
function cleanup(){clearInterval(iv);cancelAnimationFrame(raf);[stream].concat(stream&&stream._src||[]).forEach(function(s){s&&s.getTracks().forEach(function(t){t.stop()})});if(ac){try{ac.close()}catch(e){}ac=null}var l=$('#live');if(l)l.srcObject=null}
$('#start').onclick=async function(){try{$('#out').innerHTML='';msg('');stream=await getStream()}catch(e){msg(e&&e.message?e.message:'Permission denied or no device found.');return}
var mt=pick();chunks=[];try{rec=new MediaRecorder(stream,mt?{mimeType:mt}:undefined)}catch(e){msg('Recording is not supported in this browser.');cleanup();return}
rec.ondataavailable=function(e){if(e.data.size)chunks.push(e.data)};
rec.onstop=function(){cleanup();var type=(rec.mimeType||mt||(isAudio?'audio/webm':'video/webm')).split(';')[0],ext=/mp4/.test(type)?(isAudio?'m4a':'mp4'):/ogg/.test(type)?'ogg':(isAudio?'weba':'webm'),b=new Blob(chunks,{type:type}),u=URL.createObjectURL(b),n=MODE+'-recording-'+new Date().toISOString().slice(0,19).replace(/[:T]/g,'-')+'.'+ext;
$('#out').innerHTML=(isAudio?'<audio controls src="'+u+'" style="width:100%"></audio>':'<video controls src="'+u+'" style="width:100%;max-width:720px;border-radius:12px"></video>')+'<p><a class="ed-btn pri" download="'+n+'" href="'+u+'">⬇ Download '+n+'</a> <small>'+(b.size/1e6).toFixed(1)+' MB · '+fmt(pt)+'</small></p>';
$('#start').hidden=false;$('#pause').hidden=true;$('#stop').hidden=true;$('#tm').textContent=''};
stream.getVideoTracks().forEach(function(t){t.onended=function(){if(rec&&rec.state!=='inactive')rec.stop()}});
var l=$('#live');if(l){l.srcObject=stream;l.style.display='block';l.style.transform=MODE==='webcam'?'scaleX(-1)':'none';l.play()}if(isAudio)meter(stream);
rec.start(1000);t0=Date.now();paused=0;pt=0;$('#start').hidden=true;$('#pause').hidden=false;$('#stop').hidden=false;iv=setInterval(function(){if(rec.state==='recording'){pt=(Date.now()-t0-paused)/1000;$('#tm').textContent='● '+fmt(pt)}},250)};
$('#pause').onclick=function(){if(rec.state==='recording'){rec.pause();pause0=Date.now();this.textContent='▶ Resume'}else if(rec.state==='paused'){paused+=Date.now()-pause0;rec.resume();this.textContent='❚❚ Pause'}};var pause0=0;
$('#stop').onclick=function(){if(rec&&rec.state!=='inactive')rec.stop()};
})();
