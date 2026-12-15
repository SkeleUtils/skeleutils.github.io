# Free tool: Psych Engine character JSON -> V-Slice character JSON. Loaded after more_vn.py.
_pc_inner = """<p>Paste a <b>Psych Engine</b> character JSON and get a <b>V-Slice</b> character file. Everything runs in your browser. Read <a href='""" + PREFIX + """/fnf-modding/port-psych-characters-to-vslice/'>how the fields map</a> and treat the result as a starting point: offsets usually need a nudge in the Animation Editor.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px">
<div><label><b>Psych character JSON</b></label><textarea id="pci" rows="20" style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea>
<p><label>Character ID <input id="pcid" value="mychar" style="padding:6px"></label> <label>Sing time multiplier <input id="pcm" type="number" step="0.1" value="1.1" style="width:70px;padding:6px"></label></p>
<p><button id="pcgo" """ + BTN + """>Convert</button> <button id="pcex" class="ghost">Load example</button></p></div>
<div><label><b>V-Slice character JSON</b></label><textarea id="pco" rows="20" readonly style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea>
<p id="pcmsg" aria-live="polite"></p><p><button id="pccp" class="ghost">Copy</button> <button id="pcdl" class="ghost">Download</button></p></div></div>
<h2>What it converts</h2><ul><li><code>image</code>, <code>scale</code>, <code>healthicon</code>, <code>flip_x</code>, <code>no_antialiasing</code></li><li><code>position</code> to <code>offsets</code> and <code>camera_position</code> to <code>cameraOffsets</code></li><li><code>sing_duration</code> to <code>singTime</code> (multiplied, adjustable)</li><li>Every animation: <code>anim</code>, <code>name</code>, <code>fps</code>, <code>loop</code>, <code>indices</code>, <code>offsets</code></li></ul>
<p>Not converted: <code>healthbar_colors</code> (V-Slice has no equivalent). Save the output as <code>data/characters/&lt;id&gt;.json</code> in your mod.</p>"""
_pc_js = r"""<script>(function(){
var $=function(i){return document.getElementById(i)};
var EX={"animations":[{"anim":"idle","name":"Idle","fps":24,"loop":false,"indices":[],"offsets":[0,0]},{"anim":"singLEFT","name":"Left","fps":24,"loop":false,"indices":[],"offsets":[5,-6]},{"anim":"singDOWN","name":"Down","fps":24,"loop":false,"indices":[],"offsets":[-20,-30]},{"anim":"singUP","name":"Up","fps":24,"loop":false,"indices":[],"offsets":[-46,27]},{"anim":"singRIGHT","name":"Right","fps":24,"loop":false,"indices":[],"offsets":[-48,-7]}],"image":"characters/MyChar","scale":1,"sing_duration":4,"healthicon":"mychar","position":[0,0],"camera_position":[0,0],"flip_x":false,"no_antialiasing":false,"healthbar_colors":[161,161,161]};
function conv(p,id,mult){
 var o={version:"1.0.0",name:id,renderType:"sparrow",assetPath:String(p.image||"").replace(/^images\//,""),scale:p.scale==null?1:p.scale,
  singTime:Math.round((p.sing_duration==null?4:p.sing_duration)*mult*100)/100,
  healthIcon:{id:p.healthicon||id},offsets:p.position||[0,0],cameraOffsets:p.camera_position||[0,0],isPixel:!!p.no_antialiasing,flipX:!!p.flip_x,startingAnimation:"idle",animations:[]};
 var skipped=[];
 (p.animations||[]).forEach(function(a){
  var r={name:a.anim,prefix:a.name,frameRate:a.fps==null?24:a.fps,looped:!!a.loop,offsets:a.offsets||[0,0]};
  if(a.indices&&a.indices.length)r.frameIndices=a.indices;
  o.animations.push(r)});
 if(!p.animations||!p.animations.length)skipped.push("No animations found.");
 if(p.healthbar_colors)skipped.push("healthbar_colors has no V-Slice equivalent and was skipped.");
 return {o:o,notes:skipped}}
function run(){var t=$("pci").value.trim(),m=$("pcmsg");
 if(!t){$("pco").value="";m.textContent="";return}
 try{var p=JSON.parse(t);var r=conv(p,$("pcid").value.trim()||"mychar",parseFloat($("pcm").value)||1.1);
  $("pco").value=JSON.stringify(r.o,null,2);m.textContent=r.notes.join(" ")||"Converted."}
 catch(e){$("pco").value="";m.textContent="Invalid JSON: "+e.message}}
$("pcgo").onclick=run;$("pci").oninput=run;$("pcid").oninput=run;$("pcm").oninput=run;
$("pcex").onclick=function(){$("pci").value=JSON.stringify(EX,null,2);run()};
$("pccp").onclick=function(){$("pco").select();try{document.execCommand("copy")}catch(e){}};
$("pcdl").onclick=function(){var b=new Blob([$("pco").value],{type:"application/json"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=($("pcid").value.trim()||"mychar")+".json";a.click()};
$("pci").value=JSON.stringify(EX,null,2);run();
})();</script>"""
tool_shell("/psych-to-vslice-character-converter/", "Psych Engine to V-Slice Character Converter (Free, In Browser)", "Psych to V-Slice Character Converter",
           "Convert a Psych Engine character JSON into a V-Slice character file for Friday Night Funkin' 0.3 and later.", _pc_inner, _pc_js,
           faq=[("Does this convert my whole Psych mod?", "No. It converts one character file. For whole mods, see the converter tools linked in the Psych to V-Slice tutorials."),
                ("Why do the offsets look wrong in game?", "Psych and V-Slice place characters differently. Fix offsets in V-Slice's Animation Editor with onion skin, then press F5."),
                ("Is my file uploaded?", "No. The conversion runs entirely in your browser.")],
           rel="<a href='%s/fnf-modding/'>FNF V-Slice modding tutorials</a><a href='%s/json-formatter/'>JSON formatter</a>" % (PREFIX, PREFIX))


# ---- Psych chart -> V-Slice chart + metadata
_cc_inner = """<p>Paste a <b>Psych Engine</b> chart JSON and get a <b>V-Slice</b> chart file and metadata file. It fixes the lane flip caused by <code>mustHitSection</code>. Runs in your browser. Read <a href='""" + PREFIX + """/fnf-modding/port-psych-charts-to-vslice/'>how chart porting works</a>, then open the result in the V-Slice Chart Editor and check it.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px">
<div><label><b>Psych chart JSON</b></label><textarea id="cci" rows="16" style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea>
<p><label>Song ID <input id="ccid" value="mysong" style="padding:6px;width:130px"></label> <label>Difficulty <input id="ccd" value="hard" style="padding:6px;width:90px"></label></p>
<p><button id="ccgo" """ + BTN + """>Convert</button> <button id="ccex" class="ghost">Load example</button></p><p id="ccmsg" aria-live="polite"></p></div>
<div><label><b>Chart file</b> <small>save as <code>&lt;id&gt;-chart.json</code></small></label><textarea id="cco" rows="9" readonly style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea>
<p><button id="cccp" class="ghost">Copy</button> <button id="ccdl" class="ghost">Download</button></p>
<label><b>Metadata file</b> <small>save as <code>&lt;id&gt;-metadata.json</code></small></label><textarea id="ccm" rows="9" readonly style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea>
<p><button id="ccmcp" class="ghost">Copy</button> <button id="ccmdl" class="ghost">Download</button></p></div></div>
<h2>What it converts</h2><ul><li>Every note: time, lane and hold length. Lanes are remapped so <b>0 to 3 are the player and 4 to 7 the opponent</b>.</li><li>BPM and BPM changes, scroll speed, characters, stage and song name.</li></ul>
<p>Not converted: Psych events, custom note types and Lua. The tool tells you how many were skipped. The audio must be exported as <code>Inst.ogg</code> and <code>Voices-&lt;character&gt;.ogg</code>. Field versions can change between game releases, so compare the output with a chart and metadata file from the base game.</p>"""
_cc_js = r"""<script>(function(){
var $=function(i){return document.getElementById(i)};
var EX={"song":{"song":"Test","bpm":120,"speed":2.2,"needsVoices":true,"player1":"bf","player2":"dad","gfVersion":"gf","stage":"stage","notes":[{"mustHitSection":true,"sectionNotes":[[0,0,0],[500,1,0],[1000,2,250]]},{"mustHitSection":false,"sectionNotes":[[2000,0,0],[2500,5,0]]}],"events":[]}};
function conv(j,id,diff){
 var s=j.song||j; if(!s.notes)throw new Error("No notes array found. Is this a Psych chart?");
 var bpm=s.bpm||100,t=0,notes=[],changes=[{t:0,b:bpm,n:4,d:4,bt:[4,4,4,4]}],skippedTypes=0,cur=bpm;
 s.notes.forEach(function(sec,i){
  if(sec.changeBPM&&sec.bpm){cur=sec.bpm;if(i>0)changes.push({t:Math.round(t),b:cur,n:4,d:4,bt:[4,4,4,4]})}
  var must=!!sec.mustHitSection;
  (sec.sectionNotes||[]).forEach(function(n){
   var lane=n[1];if(lane<0||lane>7)return;
   var d=must?lane:(lane+4)%8;
   var o={t:Math.round(n[0]),d:d};if(n[2]>0)o.l=Math.round(n[2]);
   if(n[3]&&typeof n[3]==="string"&&n[3]!==""){skippedTypes++}
   notes.push(o)});
  var beats=sec.sectionBeats||4;t+=beats*60000/cur});
 notes.sort(function(a,b){return a.t-b.t||a.d-b.d});
 var sc={};sc[diff]=s.speed||1;var nn={};nn[diff]=notes;var rt={};rt[diff]=1;
 var ev=(s.events||[]).length;
 var chart={version:"2.0.0",scrollSpeed:sc,events:[],notes:nn,generatedBy:"SkeleUtils Psych to V-Slice chart converter"};
 var p1=s.player1||"bf",p2=s.player2||"dad",gf=s.gfVersion||s.player3||"gf";
 var meta={version:"2.2.4",songName:s.song||id,artist:"Unknown",timeFormat:"ms",divisions:96,looped:false,
  offsets:{instrumental:0,altInstrumentals:{},vocals:{},altVocals:{}},
  playData:{songVariations:[],difficulties:[diff],characters:{player:p1,girlfriend:gf,opponent:p2,instrumental:"",altInstrumentals:[],opponentVocals:[p2],playerVocals:[p1]},stage:s.stage||"mainStage",noteStyle:"funkin",ratings:rt,previewStart:0,previewEnd:15000},
  timeChanges:changes,generatedBy:"SkeleUtils Psych to V-Slice chart converter"};
 var msg=notes.length+" notes converted. ";
 if(ev)msg+=ev+" Psych event group(s) were skipped. ";
 if(skippedTypes)msg+=skippedTypes+" custom note type(s) were converted as normal notes. ";
 if(changes.length>1)msg+=(changes.length-1)+" BPM change(s) added. ";
 return{chart:chart,meta:meta,msg:msg}}
function run(){var t=$("cci").value.trim(),m=$("ccmsg");
 if(!t){$("cco").value="";$("ccm").value="";m.textContent="";return}
 try{var r=conv(JSON.parse(t),$("ccid").value.trim()||"mysong",$("ccd").value.trim()||"hard");
  $("cco").value=JSON.stringify(r.chart,null,2);$("ccm").value=JSON.stringify(r.meta,null,2);m.textContent=r.msg}
 catch(e){$("cco").value="";$("ccm").value="";m.textContent="Problem: "+e.message}}
function cp(id){$(id).select();try{document.execCommand("copy")}catch(e){}}
function dl(id,suffix){var b=new Blob([$(id).value],{type:"application/json"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=($("ccid").value.trim()||"mysong")+suffix;a.click()}
$("ccgo").onclick=run;$("cci").oninput=run;$("ccid").oninput=run;$("ccd").oninput=run;
$("ccex").onclick=function(){$("cci").value=JSON.stringify(EX,null,2);run()};
$("cccp").onclick=function(){cp("cco")};$("ccmcp").onclick=function(){cp("ccm")};
$("ccdl").onclick=function(){dl("cco","-chart.json")};$("ccmdl").onclick=function(){dl("ccm","-metadata.json")};
$("cci").value=JSON.stringify(EX,null,2);run();
})();</script>"""
tool_shell("/psych-to-vslice-chart-converter/", "Psych Engine to V-Slice Chart Converter (Free, In Browser)", "Psych to V-Slice Chart Converter",
           "Convert a Psych Engine chart JSON into V-Slice chart and metadata files, with the mustHitSection lane flip handled.", _cc_inner, _cc_js,
           faq=[("Why are my notes on the wrong side?", "Psych flips lanes by section with mustHitSection. This tool remaps every note so lanes 0 to 3 are the player and 4 to 7 the opponent, as V-Slice expects."),
                ("Does it convert events?", "No. Psych events and custom note types need V-Slice chart events or scripts. The tool reports how many were skipped."),
                ("Do I still need the Chart Editor?", "Yes. Open the result in the V-Slice Chart Editor, check the notes against the audio and add events."),
                ("Is my file uploaded?", "No. It runs entirely in your browser.")],
           rel="<a href='%s/fnf-modding/'>FNF V-Slice modding tutorials</a><a href='%s/psych-to-vslice-character-converter/'>Character converter</a><a href='%s/psych-to-vslice-week-converter/'>Week converter</a>" % (PREFIX, PREFIX, PREFIX))

# ---- Psych week -> V-Slice level
_wc_inner = """<p>Paste a <b>Psych Engine</b> week JSON and get a <b>V-Slice level</b> file so your songs appear in Story Mode and Freeplay. Runs in your browser. See <a href='""" + PREFIX + """/fnf-modding/port-psych-weeks-to-vslice-levels/'>how weeks map to levels</a>.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px">
<div><label><b>Psych week JSON</b></label><textarea id="wci" rows="14" style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea>
<p><label>Level ID <input id="wcid" value="mylevel" style="padding:6px"></label></p><p><button id="wcex" class="ghost">Load example</button></p></div>
<div><label><b>V-Slice level JSON</b> <small>save as <code>data/levels/&lt;id&gt;.json</code></small></label><textarea id="wco" rows="14" readonly style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea>
<p id="wcmsg" aria-live="polite"></p><p><button id="wccp" class="ghost">Copy</button> <button id="wcdl" class="ghost">Download</button></p></div></div>
<p>Song IDs are made from the song names (lowercase, spaces become hyphens). Each ID must match the folder in <code>data/songs/</code>. The title image and props still need to be made by hand.</p>"""
_wc_js = r"""<script>(function(){
var $=function(i){return document.getElementById(i)};
var EX={"songs":[["Bopeebo","dad",[146,113,253]],["Fresh","dad",[146,113,253]]],"weekCharacters":["dad","bf","gf"],"weekBackground":"stage","storyName":"Daddy Dearest","weekName":"Week 1","hideStoryMode":false,"hideFreeplay":false};
function hex(c){return "#"+c.map(function(x){var h=Math.max(0,Math.min(255,x|0)).toString(16);return h.length<2?"0"+h:h}).join("")}
function sid(n){return String(n).toLowerCase().trim().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,"")}
function run(){var t=$("wci").value.trim(),m=$("wcmsg");
 if(!t){$("wco").value="";m.textContent="";return}
 try{var p=JSON.parse(t),id=$("wcid").value.trim()||"mylevel";
  if(!p.songs||!p.songs.length)throw new Error("No songs array found. Is this a Psych week file?");
  var col=p.songs[0][2]||[249,207,81];
  var o={version:"1.0.0",name:p.storyName||p.weekName||id,titleAsset:"storymenu/titles/"+id,background:hex(col),songs:p.songs.map(function(s){return sid(s[0])}),visible:!p.hideStoryMode,props:[]};
  $("wco").value=JSON.stringify(o,null,2);
  m.textContent=p.hideFreeplay?"This week was hidden from Freeplay in Psych. V-Slice has no separate flag for this, so check the menus.":"Converted."}
 catch(e){$("wco").value="";m.textContent="Problem: "+e.message}}
$("wci").oninput=run;$("wcid").oninput=run;
$("wcex").onclick=function(){$("wci").value=JSON.stringify(EX,null,2);run()};
$("wccp").onclick=function(){$("wco").select();try{document.execCommand("copy")}catch(e){}};
$("wcdl").onclick=function(){var b=new Blob([$("wco").value],{type:"application/json"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=($("wcid").value.trim()||"mylevel")+".json";a.click()};
$("wci").value=JSON.stringify(EX,null,2);run();
})();</script>"""
tool_shell("/psych-to-vslice-week-converter/", "Psych Engine Week to V-Slice Level Converter (Free)", "Psych Week to V-Slice Level Converter",
           "Turn a Psych Engine week JSON into a V-Slice level file so your songs show in Story Mode and Freeplay.", _wc_inner, _wc_js,
           faq=[("Why is my song missing from Freeplay?", "V-Slice only lists songs that belong to a level file. Add the song ID to a level's songs list."),
                ("Do I need the title image?", "Yes. Make a title graphic and put it at the path in titleAsset, or change the path to an existing asset."),
                ("Is my file uploaded?", "No. The conversion runs in your browser.")],
           rel="<a href='%s/fnf-modding/'>FNF V-Slice modding tutorials</a><a href='%s/psych-to-vslice-chart-converter/'>Chart converter</a><a href='%s/psych-to-vslice-character-converter/'>Character converter</a>" % (PREFIX, PREFIX, PREFIX))
