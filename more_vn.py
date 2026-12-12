# Visual novel hub and script converter tool. Loaded after more_tutorials.py.
_vg = {t["slug"]: t for t in GODOT_T if t["track"] == "Visual novels"}
_vu = {t["slug"]: t for t in UNITY_T if t["track"] == "Visual novels"}
_h = "<p>Visual novels (VNs) are story games: text, art, music and choices. They are one of the easiest game types to finish alone, and they sell. This page collects every visual novel tutorial on the site, whichever engine you pick.</p>"
_h += "<h2>Which engine should I use?</h2>" + tbl(["", "Ren'Py", "Godot 4", "Unity 6"], [
    ("Best for", "Writers who want to start today", "Custom UI, mixed-genre VNs", "Teams, mobile, mixed with 3D"),
    ("Language", "Ren'Py script plus Python", "GDScript (or your own JSON)", "C#"),
    ("VN features built in", "Everything: saves, rollback, skip, history, auto", "None, you build them (tutorials below)", "None, you build them (tutorials below)"),
    ("Time to first scene", "Minutes", "An evening", "An evening"),
    ("Cost", "Free, open source", "Free, open source", "Free tier, check unity.com for terms")])
_h += "<p><b>Short answer:</b> if the story is the product, use <a href='%s/renpy-tutorials/'>Ren'Py</a>. If you want unusual interfaces, mini-games or to mix a VN into a bigger game, use Godot or Unity.</p>" % PREFIX
_h += "<h2>Ren'Py: write a visual novel in an afternoon</h2><div class='tcards'>%s</div><p><a href='%s/renpy-tutorials/'>All %d Ren'Py tutorials →</a></p>" % ("".join(_card(t) for t in RENPY_T[:6]), PREFIX, len(RENPY_T))
_h += ad()
_h += "<h2>Build your own VN engine in Godot 4 (7 parts)</h2><div class='tcards'>%s</div>" % "".join(_card(t) for t in _vg.values())
_h += "<h2>Build your own VN engine in Unity 6 (7 parts)</h2><div class='tcards'>%s</div>" % "".join(_card(t) for t in _vu.values())
_h += "<h2>Tools</h2><div class='links'><a href='%s/visual-novel-script-converter/'>Visual novel script converter (Ren'Py, Godot, Unity)</a><a href='%s/game-tutorials/'>All game tutorials</a><a href='%s/level-editor/'>Level editor</a></div>" % (PREFIX, PREFIX, PREFIX)
dpage("/visual-novel-tutorials/", "Visual Novel Tutorials – Ren'Py, Godot and Unity (Free)", "Visual Novel Tutorials",
      "Free step-by-step visual novel tutorials: make a VN in Ren'Py, or build your own engine in Godot 4 or Unity 6 with choices, saves and backlog.", _h,
      faq=[("What is the easiest way to make a visual novel?", "Ren'Py. It has dialogue, choices, saving, rollback and skip built in, and you can write a playable scene in minutes."),
           ("Can I make a visual novel in Godot or Unity?", "Yes. The tutorials here build a complete runner in seven parts, with JSON scripts, choices, flags, saves, auto, skip and backlog."),
           ("Do I need to draw my own art?", "No. Many VNs use commissioned or licensed art, or start with plain colour backgrounds. Check licences before you sell a game."),
           ("Can I sell a visual novel?", "Yes, with Ren'Py, Godot and Unity, subject to each engine's licence. Check the official terms.")])

_conv_inner = """<p>Write your story in a plain format and get a <b>Ren'Py script</b> and story JSON for the <b>Godot</b> and <b>Unity</b> visual novel tutorials. Runs in your browser; nothing is uploaded.</p>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:12px">
<div><label><b>Your script</b></label><textarea id="vi" rows="22" style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea><p><button id="vgo" """ + BTN + """>Convert</button> <button id="vex" class="ghost">Load example</button></p></div>
<div><label><b>Output</b></label> <select id="vfmt"><option value="renpy">Ren'Py (.rpy)</option><option value="godot">Godot JSON</option><option value="unity">Unity JSON</option></select>
<textarea id="vo" rows="22" readonly style="width:100%;font:13px/1.4 monospace;padding:8px"></textarea><p><button id="vcp" class="ghost">Copy</button> <button id="vdl" class="ghost">Download</button></p></div></div>
<h2>Format</h2><ul><li><code># intro</code> starts a scene named intro.</li><li><code>bg room</code>, <code>music calm</code>, <code>sfx door</code></li><li><code>show mara left happy</code> (name, position, expression) and <code>hide mara</code></li><li><code>Mara: Hello there.</code> is dialogue. A line without a name is narration.</li><li><code>? Thank her -&gt; thanks | trust+1</code> is a choice that jumps to scene thanks and adds 1 to trust. Consecutive <code>?</code> lines form one menu.</li><li><code>-&gt; end</code> jumps to a scene.</li></ul>"""
_conv_js = r"""<script>(function(){
var $=function(i){return document.getElementById(i)};
var EX="# intro\nbg room\nmusic calm\nshow mara left happy\nMara: You made it! I was worried.\nShe hands you a cup of tea.\n? Thank her -> thanks | trust+1\n? Ignore her -> cold\n\n# thanks\nMara: Anytime.\n-> end\n\n# cold\nshow mara left sad\nMara: Oh. Okay.\n-> end\n\n# end\nTHE END\n";
function parse(src){var sc=[],cur=null,ch=null;
 src.split(/\r?\n/).forEach(function(l){l=l.trim();if(!l)return;var m;
  if(m=l.match(/^#\s*(?:scene\s+)?([\w-]+)/)){cur={id:m[1],c:[]};sc.push(cur);ch=null;return}
  if(!cur){cur={id:"start",c:[]};sc.push(cur)}
  if(m=l.match(/^\?\s*(.+?)\s*->\s*([\w-]+)\s*(?:\|\s*([\w-]+)\s*([+-]\d+))?$/)){
   if(!ch){ch={t:"choice",o:[]};cur.c.push(ch)}
   ch.o.push({text:m[1],to:m[2],v:m[3]||"",n:m[4]?parseInt(m[4],10):0});return}
  ch=null;
  if(m=l.match(/^->\s*([\w-]+)/)){cur.c.push({t:"jump",to:m[1]});return}
  if(m=l.match(/^(bg|music|sfx|hide)\s+(\S+)/i)){cur.c.push({t:m[1].toLowerCase(),id:m[2]});return}
  if(m=l.match(/^show\s+(\S+)(?:\s+(left|center|right))?(?:\s+(\S+))?/i)){cur.c.push({t:"show",id:m[1],pos:(m[2]||"center").toLowerCase(),expr:m[3]||"normal"});return}
  if(m=l.match(/^([^:]{1,24}):\s+(.+)$/)){cur.c.push({t:"say",who:m[1].trim(),text:m[2]});return}
  cur.c.push({t:"say",who:"",text:l})});
 return sc}
function q(s){return '"'+s.replace(/\\/g,"\\\\").replace(/"/g,'\\"').replace(/\[/g,"[[").replace(/\{/g,"{{")+'"'}
function ident(n){var s=n.toLowerCase().replace(/[^a-z0-9]+/g,"_").replace(/^_+|_+$/g,"");return /^[a-z_]/.test(s)?s:"c_"+s}
function renpy(sc){var chars={},o="";
 sc.forEach(function(s){s.c.forEach(function(c){if(c.t==="say"&&c.who)chars[c.who]=ident(c.who)})});
 Object.keys(chars).forEach(function(n){o+="define "+chars[n]+" = Character("+q(n)+")\n"});
 var vars={};sc.forEach(function(s){s.c.forEach(function(c){if(c.t==="choice")c.o.forEach(function(x){if(x.v)vars[x.v]=1})})});
 Object.keys(vars).forEach(function(v){o+="default "+v+" = 0\n"});
 if(o)o+="\n";
 sc.forEach(function(s,i){o+="label "+(i===0?"start":s.id)+":\n";if(i===0&&s.id!=="start"){}
  var ended=false;
  s.c.forEach(function(c){var p="    ";ended=false;
   if(c.t==="bg")o+=p+"scene bg "+c.id+"\n"+p+"with dissolve\n";
   else if(c.t==="music")o+=p+'play music "audio/'+c.id+'.ogg" fadein 1.0\n';
   else if(c.t==="sfx")o+=p+'play sound "audio/'+c.id+'.ogg"\n';
   else if(c.t==="show")o+=p+"show "+c.id+" "+c.expr+(c.pos!=="center"?" at "+c.pos:"")+"\n";
   else if(c.t==="hide")o+=p+"hide "+c.id+"\n";
   else if(c.t==="say")o+=p+(c.who?chars[c.who]+" ":"")+q(c.text)+"\n";
   else if(c.t==="jump"){o+=p+(c.to==="end"&&!sc.some(function(z){return z.id==="end"})?"return":"jump "+c.to)+"\n";ended=true}
   else if(c.t==="choice"){o+=p+"menu:\n";c.o.forEach(function(x){o+=p+"    "+q(x.text)+":\n";if(x.v)o+=p+"        $ "+x.v+" "+(x.n<0?"-=":"+=")+" "+Math.abs(x.n)+"\n";o+=p+"        jump "+x.to+"\n"});ended=true}});
  if(!ended)o+="    return\n";o+="\n"});
 return o}
function godot(sc){var scenes={},vars={};
 sc.forEach(function(s){scenes[s.id]=s.c.map(function(c){
  if(c.t==="bg")return{bg:c.id};if(c.t==="music")return{music:c.id};if(c.t==="sfx")return{sfx:c.id};
  if(c.t==="hide")return{hide:c.id};if(c.t==="show")return{show:c.id,pos:c.pos,expr:c.expr};
  if(c.t==="say")return{who:c.who,text:c.text};if(c.t==="jump")return{"goto":c.to};
  return{choice:c.o.map(function(x){var r={text:x.text};if(x.v){vars[x.v]=0;r.add={};r.add[x.v]=x.n}r["goto"]=x.to;return r})}})});
 return JSON.stringify({start:sc.length?sc[0].id:"",vars:vars,scenes:scenes},null,2)}
function unity(sc){return JSON.stringify({start:sc.length?sc[0].id:"",scenes:sc.map(function(s){return{id:s.id,cmds:s.c.map(function(c){
  if(c.t==="bg")return{bg:c.id};if(c.t==="music")return{music:c.id};if(c.t==="sfx")return{sfx:c.id};
  if(c.t==="hide")return{hide:c.id};if(c.t==="show")return{show:c.id,pos:c.pos,expr:c.expr};
  if(c.t==="say")return c.who?{who:c.who,text:c.text}:{text:c.text};if(c.t==="jump")return{jump:c.to};
  return{choices:c.o.map(function(x){var r={text:x.text,jump:x.to};if(x.v){r.addVar=x.v;r.addValue=x.n}return r})}})}})},null,2)}
function run(){var sc=parse($("vi").value),f=$("vfmt").value;$("vo").value=sc.length?(f==="renpy"?renpy(sc):f==="godot"?godot(sc):unity(sc)):""}
$("vgo").onclick=run;$("vfmt").onchange=run;$("vi").oninput=run;
$("vex").onclick=function(){$("vi").value=EX;run()};
$("vcp").onclick=function(){$("vo").select();try{document.execCommand("copy")}catch(e){}};
$("vdl").onclick=function(){var f=$("vfmt").value,b=new Blob([$("vo").value],{type:"text/plain"}),a=document.createElement("a");a.href=URL.createObjectURL(b);a.download=f==="renpy"?"script.rpy":"story.json";a.click()};
$("vi").value=EX;run();
})();</script>"""
tool_shell("/visual-novel-script-converter/", "Visual Novel Script Converter – Ren'Py, Godot and Unity", "Visual Novel Script Converter",
           "Write a visual novel in a simple format and convert it to a Ren'Py script or story JSON for Godot and Unity.", _conv_inner, _conv_js,
           faq=[("Is my script uploaded?", "No. The conversion runs entirely in your browser."),
                ("Does the Ren'Py output run as is?", "It produces valid labels, characters, menus and variables. Add your images and audio files to the game folder using the same names."),
                ("Which JSON does Godot and Unity use?", "The formats match the Godot 4 and Unity 6 visual novel tutorial series on this site.")],
           rel="<a href='%s/visual-novel-tutorials/'>Visual novel tutorials</a><a href='%s/renpy-tutorials/'>Ren'Py tutorials</a>" % (PREFIX, PREFIX))
