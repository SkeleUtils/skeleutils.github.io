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
