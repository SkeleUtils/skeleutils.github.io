/* Tile map level editor with playtest. Runs fully in the browser; nothing is uploaded. */
(function(){
var root=document.getElementById('lvl');if(!root)return;
var D=document,LS='skeleutils-level-v1';
function $(s,r){return (r||root).querySelector(s)}
function el(t,a,h){var e=D.createElement(t);if(a)for(var k in a)e.setAttribute(k,a[k]);if(h!=null)e.innerHTML=h;return e}
function clamp(v,a,b){return v<a?a:v>b?b:v}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var FN=['solid','hazard','oneway','ladder','water'],FB=[1,2,4,8,16],FC=['#ef4444','#d946ef','#facc15','#22d3ee','#3b82f6'];

/* ---------- built-in tileset (drawn in code, 16px tiles, 8 columns) ---------- */
var BT_NAMES=['Grass','Dirt','Stone','Stone brick','Sand','Snow','Plank','Metal','Red brick','Ice','Lava','Water','Spikes','Ladder','Platform','Bridge','Cloud','Bush','Flower','Trunk','Leaves','Window','Torch','Sign','Crate','Barrel','Chest','Gem block','Dark brick','Chain','Vine','Boulder','Stone floor','Checker floor','Wood floor','Cracked floor','Dungeon wall','Torch wall','Stairs','Bones'];
var BT_FLAGS=[1,1,1,1,1,1,1,1,1,1,2,16,2,8,4,4,0,0,0,0,0,0,0,0,1,1,0,1,0,8,8,1,0,0,0,0,1,1,0,0];
function builtin(){
  var c=el('canvas');c.width=128;c.height=80;var g=c.getContext('2d'),seed=7;
  function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
  function R(x,y,w,h,col){g.fillStyle=col;g.fillRect(x,y,w,h)}
  function sp(ox,oy,col,n,y0,y1){for(var i=0;i<n;i++)R(ox+Math.floor(rnd()*15),oy+(y0||0)+Math.floor(rnd()*((y1||16)-(y0||0)-1)),rnd()<.3?2:1,1,col)}
  function blk(ox,oy,a,b,d){R(ox,oy,16,16,a);sp(ox,oy,b,14);sp(ox,oy,d,9)}
  function brk(ox,oy,a,m){R(ox,oy,16,16,a);for(var r=0;r<4;r++){R(ox,oy+r*4+3,16,1,m);var o=r%2?4:0;R(ox+o,oy+r*4,1,3,m);R(ox+o+8,oy+r*4,1,3,m)}}
  var draw=[
  function(x,y){blk(x,y,'#8b5a2b','#9c6a35','#6e4520');R(x,y,16,4,'#4fae45');R(x,y+4,16,1,'#3a8a35');for(var i=0;i<16;i+=3)R(x+i,y+4,1,2,'#4fae45');R(x+1,y,3,1,'#7bd45f');R(x+9,y+1,4,1,'#7bd45f')},
  function(x,y){blk(x,y,'#8b5a2b','#9c6a35','#6e4520')},
  function(x,y){blk(x,y,'#8a8f98','#a3a9b3','#6b7078')},
  function(x,y){brk(x,y,'#7d8590','#4f565f')},
  function(x,y){blk(x,y,'#e3c88a','#f0dba5','#c9ad6c')},
  function(x,y){blk(x,y,'#8b5a2b','#9c6a35','#6e4520');R(x,y,16,5,'#f4f9ff');R(x,y+5,3,2,'#f4f9ff');R(x+7,y+5,4,3,'#f4f9ff');R(x+13,y+5,3,1,'#f4f9ff');R(x,y+4,16,1,'#c8dcec')},
  function(x,y){R(x,y,16,16,'#b9803f');for(var i=0;i<4;i++)R(x,y+i*4+3,16,1,'#7d5124');R(x+1,y+1,1,1,'#4a2f12');R(x+14,y+1,1,1,'#4a2f12');R(x+1,y+9,1,1,'#4a2f12');R(x+14,y+9,1,1,'#4a2f12')},
  function(x,y){R(x,y,16,16,'#5b6b7d');R(x,y,16,1,'#8a9bb0');R(x,y+15,16,1,'#2f3b48');R(x,y,1,16,'#8a9bb0');R(x+15,y,1,16,'#2f3b48');R(x+2,y+2,2,2,'#aab6c4');R(x+12,y+2,2,2,'#aab6c4');R(x+2,y+12,2,2,'#aab6c4');R(x+12,y+12,2,2,'#aab6c4')},
  function(x,y){brk(x,y,'#b4483a','#7e2e25')},
  function(x,y){blk(x,y,'#aee3f5','#d8f5ff','#86cfe8');R(x+2,y+2,5,1,'#fff');R(x+2,y+3,1,3,'#fff')},
  function(x,y){R(x,y,16,16,'#e8571e');R(x,y,16,3,'#ffb23e');for(var i=0;i<16;i+=4)R(x+i,y+3,2,1,'#ffb23e');sp(x,y,'#ffd36e',6,4,16);sp(x,y,'#b8350f',6,4,16)},
  function(x,y){g.globalAlpha=.7;R(x,y,16,16,'#3b8fe0');g.globalAlpha=.9;R(x,y,16,2,'#8ccbff');R(x+3,y+6,4,1,'#8ccbff');R(x+10,y+11,4,1,'#8ccbff');g.globalAlpha=1},
  function(x,y){for(var i=0;i<4;i++){g.fillStyle='#c7ccd3';g.beginPath();g.moveTo(x+i*4,y+16);g.lineTo(x+i*4+2,y+7);g.lineTo(x+i*4+4,y+16);g.fill();R(x+i*4+2,y+8,1,8,'#8f96a0')}},
  function(x,y){R(x+3,y,2,16,'#a06a2c');R(x+11,y,2,16,'#a06a2c');for(var i=2;i<16;i+=4)R(x+5,y+i,6,2,'#c58a43')},
  function(x,y){R(x,y,16,4,'#b98440');R(x,y+3,16,1,'#6e4a1d');R(x+1,y+1,1,1,'#4a2f12');R(x+14,y+1,1,1,'#4a2f12')},
  function(x,y){for(var i=0;i<16;i+=5){R(x+i,y,4,4,'#a8743a');R(x+i,y+3,4,1,'#6e4a1d')}R(x,y+4,16,1,'#6e4a1d')},
  function(x,y){R(x+2,y+7,12,5,'#fff');R(x+4,y+4,6,5,'#fff');R(x+8,y+5,5,5,'#fff');R(x+3,y+11,10,1,'#dbe8f5')},
  function(x,y){R(x+1,y+9,6,6,'#3f9a3a');R(x+5,y+6,7,9,'#4fae45');R(x+10,y+9,5,6,'#3f9a3a');R(x+6,y+7,3,1,'#7bd45f')},
  function(x,y){R(x+7,y+7,2,9,'#3f9a3a');R(x+5,y+11,2,1,'#3f9a3a');R(x+9,y+10,2,1,'#3f9a3a');R(x+6,y+3,4,4,'#f2c230');R(x+7,y+4,2,2,'#e2552e')},
  function(x,y){R(x+4,y,8,16,'#7a4d24');R(x+4,y,1,16,'#5a3716');R(x+11,y,1,16,'#9c6a35');R(x+7,y+3,1,3,'#5a3716');R(x+8,y+9,1,4,'#5a3716')},
  function(x,y){R(x,y,16,16,'#3f9a3a');sp(x,y,'#58b84f',14);sp(x,y,'#2d7a2c',9)},
  function(x,y){R(x+1,y+1,14,14,'#4a3320');R(x+3,y+3,10,10,'#8fd3ff');R(x+3,y+3,10,2,'#c4ebff');R(x+7,y+3,2,10,'#4a3320');R(x+3,y+7,10,2,'#4a3320')},
  function(x,y){R(x+7,y+6,2,10,'#7a4d24');R(x+5,y+3,6,4,'#ffd23f');R(x+6,y+1,4,3,'#ff8a1f');R(x+7,y,2,2,'#ffe98a')},
  function(x,y){R(x+7,y+7,2,9,'#7a4d24');R(x+2,y+2,12,7,'#b9803f');R(x+2,y+2,12,1,'#d9a560');R(x+4,y+5,8,1,'#7d5124')},
  function(x,y){R(x,y,16,16,'#b9803f');R(x,y,16,2,'#7d5124');R(x,y+14,16,2,'#7d5124');R(x,y,2,16,'#7d5124');R(x+14,y,2,16,'#7d5124');for(var i=2;i<14;i++){R(x+i,y+i,1,1,'#7d5124');R(x+15-i,y+i,1,1,'#7d5124')}},
  function(x,y){R(x+2,y+1,12,14,'#9a5f2a');R(x+2,y+4,12,2,'#5b6b7d');R(x+2,y+10,12,2,'#5b6b7d');R(x+3,y+1,2,14,'#b8793a')},
  function(x,y){R(x+1,y+6,14,9,'#a06a2c');R(x+1,y+3,14,4,'#c58a43');R(x+1,y+8,14,1,'#5b3a14');R(x+7,y+7,2,3,'#ffd23f')},
  function(x,y){blk(x,y,'#6d3fb5','#8a5bd1','#4e2a8c');R(x+5,y+5,6,6,'#7ef0ff');R(x+6,y+6,2,2,'#fff');R(x+9,y+9,2,2,'#2aa7c2')},
  function(x,y){brk(x,y,'#3a3f4b','#2a2e37')},
  function(x,y){for(var i=0;i<16;i+=5){R(x+5,y+i,6,3,'#9aa3ad');R(x+7,y+i+1,2,1,'#3a3f4b')}},
  function(x,y){R(x+7,y,2,16,'#3f9a3a');R(x+3,y+3,4,2,'#58b84f');R(x+9,y+8,4,2,'#58b84f');R(x+4,y+11,3,2,'#58b84f');R(x+10,y+1,3,2,'#58b84f')},
  function(x,y){R(x+2,y+3,12,12,'#7a7f88');R(x+1,y+5,14,8,'#8a8f98');R(x+4,y+4,4,2,'#a3a9b3');R(x+9,y+9,3,2,'#6b7078')},
  function(x,y){R(x,y,16,16,'#4a4f5c');R(x,y,16,1,'#3a3e49');R(x,y,1,16,'#3a3e49');R(x+8,y,1,16,'#3a3e49');R(x,y+8,16,1,'#3a3e49');sp(x,y,'#5a606e',8);sp(x,y,'#3d414c',5)},
  function(x,y){for(var j=0;j<4;j++)for(var i=0;i<4;i++)R(x+i*4,y+j*4,4,4,(i+j)%2?'#59506a':'#4a4259');R(x,y+15,16,1,'#2f2a3a')},
  function(x,y){R(x,y,16,16,'#8b6232');for(var i=0;i<16;i+=4){R(x+i,y,1,16,'#5e3f1c')}R(x,y+5,16,1,'#6c4a22');R(x+4,y+11,12,1,'#6c4a22');sp(x,y,'#9d7340',8)},
  function(x,y){R(x,y,16,16,'#4a4f5c');R(x,y,16,1,'#3a3e49');R(x,y,1,16,'#3a3e49');R(x+3,y+3,3,1,'#22252d');R(x+5,y+4,2,2,'#22252d');R(x+7,y+6,1,4,'#22252d');R(x+8,y+9,3,1,'#22252d');R(x+10,y+10,1,4,'#22252d')},
  function(x,y){brk(x,y,'#343948','#1b1e26');R(x,y,16,3,'#555c70');R(x,y+3,16,1,'#1b1e26')},
  function(x,y){brk(x,y,'#343948','#1b1e26');R(x,y,16,3,'#555c70');R(x+7,y+7,2,6,'#7a4d24');R(x+5,y+3,6,5,'#ffd23f');R(x+6,y+2,4,3,'#ff8a1f');R(x+7,y+1,2,2,'#ffe98a')},
  function(x,y){R(x,y,16,16,'#4a4f5c');for(var i=0;i<4;i++){R(x+1+i*2,y+2+i*3,14-i*2,2,'#8a90a0');R(x+1+i*2,y+4+i*3,14-i*2,1,'#2a2d36')}},
  function(x,y){R(x,y,16,16,'#4a4f5c');R(x+3,y+9,10,2,'#e8e4d4');R(x+2,y+8,3,4,'#e8e4d4');R(x+11,y+8,3,4,'#e8e4d4');R(x+5,y+2,6,5,'#e8e4d4');R(x+6,y+4,1,2,'#22252d');R(x+9,y+4,1,2,'#22252d')}];
  for(var i=0;i<40;i++)draw[i]((i%8)*16,Math.floor(i/8)*16);
  return c;
}
function mkBuiltin(){return {kind:'builtin',tw:16,cols:8,count:40,flags:BT_FLAGS.slice(),img:builtin(),url:null}}
var TS=mkBuiltin();
function fl(id){return id>0?(TS.flags[id-1]|0):0}
function tname(id){return TS.kind==='builtin'?(BT_NAMES[id-1]||('Tile '+id)):('Tile '+id)}

/* ---------- map model ---------- */
var OT={player:{c:'#38bdf8',s:'P',n:'Player start'},enemy:{c:'#ef4444',s:'E',n:'Enemy'},coin:{c:'#facc15',s:'●',n:'Coin'},goal:{c:'#22c55e',s:'⚑',n:'Goal'},checkpoint:{c:'#a78bfa',s:'✓',n:'Checkpoint'},spring:{c:'#fb923c',s:'↑',n:'Spring'},door:{c:'#a16207',s:'D',n:'Door'},trigger:{c:'#14b8a6',s:'T',n:'Trigger'}};
var M,lid=1,oid=1,cur=0,selObj=0;
function mkLayer(n,w,h,col){return {id:lid++,name:n,vis:true,op:1,col:col!==false,data:new Int32Array(w*h)}}
function newMap(w,h,ts,mode){
  if(mode==='dungeon'){M={name:'My Dungeon',mode:'dungeon',w:w,h:h,ts:ts,bg:'#14161c',layers:[mkLayer('Floor',w,h,false),mkLayer('Walls',w,h,true),mkLayer('Decor',w,h,false)],objs:[]};
    var F=M.layers[0],Wl=M.layers[1];for(var y=0;y<h;y++)for(var x=0;x<w;x++){F.data[y*w+x]=33;if(x===0||y===0||x===w-1||y===h-1)Wl.data[y*w+x]=37}cur=1;selObj=0;return}
  M={name:'My Level',mode:'platform',w:w,h:h,ts:ts,bg:'#8fd3ff',layers:[mkLayer('Background',w,h,false),mkLayer('Ground',w,h,true),mkLayer('Foreground',w,h,false)],objs:[]};cur=1;selObj=0}
function layer(){return M.layers[cur]}
function lById(id){for(var i=0;i<M.layers.length;i++)if(M.layers[i].id===id)return M.layers[i]}
function snap(){return JSON.stringify({mode:M.mode,w:M.w,h:M.h,ts:M.ts,bg:M.bg,name:M.name,cur:cur,layers:M.layers.map(function(L){return {id:L.id,name:L.name,vis:L.vis,op:L.op,col:L.col,data:Array.from(L.data)}}),objs:M.objs})}
function restore(s){var o=JSON.parse(s);M.mode=o.mode||'platform';M.w=o.w;M.h=o.h;M.ts=o.ts;M.bg=o.bg;M.name=o.name;cur=o.cur;M.layers=o.layers.map(function(L){L.data=Int32Array.from(L.data);return L});M.objs=o.objs;if(!M.objs.some(function(o){return o.id===selObj}))selObj=0}

/* ---------- history ---------- */
var hist=[],hp=0,stroke=null,saveT=0;
function push(c){hist.length=hp;hist.push(c);if(hist.length>300)hist.shift();hp=hist.length;touched()}
function put(L,x,y,v){if(x<0||y<0||x>=M.w||y>=M.h)return;var i=y*M.w+x,o=L.data[i];if(o===v)return;L.data[i]=v;if(stroke)stroke.push([L.id,i,o,v])}
function begin(){stroke=[]}
function commit(){var ch=stroke;stroke=null;if(!ch||!ch.length)return;push({u:function(){for(var i=ch.length-1;i>=0;i--){var c=ch[i],L=lById(c[0]);if(L)L.data[c[1]]=c[2]}},r:function(){for(var i=0;i<ch.length;i++){var c=ch[i],L=lById(c[0]);if(L)L.data[c[1]]=c[3]}}})}
function op(fn){var b=snap();fn();var a=snap();push({u:function(){restore(b)},r:function(){restore(a)}});refresh()}
function undo(){if(hp>0){hist[--hp].u();refresh()}}
function redo(){if(hp<hist.length){hist[hp++].r();refresh()}}
function touched(){clearTimeout(saveT);saveT=setTimeout(save,700)}
function save(){try{localStorage.setItem(LS,JSON.stringify(project()))}catch(e){}}

/* ---------- project IO ---------- */
function project(){return {format:'skeleutils-level',version:1,name:M.name,mode:M.mode,width:M.w,height:M.h,tileSize:M.ts,background:M.bg,
  layers:M.layers.map(function(L){return {name:L.name,visible:L.vis,opacity:L.op,collides:L.col,data:Array.from(L.data)}}),
  objects:M.objs.map(function(o){return {id:o.id,type:o.type,name:o.name,x:o.x,y:o.y,w:o.w,h:o.h,props:o.props}}),
  tileset:{kind:TS.kind,tileSize:TS.tw,flags:TS.flags,image:TS.kind==='custom'?TS.url:null}}}
function loadProject(o){
  if(!o||o.format!=='skeleutils-level')throw new Error('Not a SkeleUtils level file');
  var w=o.width|0,h=o.height|0;if(w<1||h<1||w>512||h>512)throw new Error('Bad map size');
  M={name:o.name||'My Level',mode:o.mode==='dungeon'?'dungeon':'platform',w:w,h:h,ts:o.tileSize||16,bg:o.background||'#8fd3ff',layers:[],objs:[]};lid=1;oid=1;
  (o.layers||[]).forEach(function(L){var n=mkLayer(L.name||'Layer',w,h,L.collides);n.vis=L.visible!==false;n.op=L.opacity==null?1:L.opacity;for(var i=0;i<w*h;i++)n.data[i]=(L.data&&L.data[i])|0;M.layers.push(n)});
  if(!M.layers.length)M.layers.push(mkLayer('Layer 1',w,h,true));
  (o.objects||[]).forEach(function(b){var n={id:oid++,type:OT[b.type]?b.type:'trigger',name:b.name||'',x:+b.x||0,y:+b.y||0,w:b.w||1,h:b.h||1,props:b.props||{}};M.objs.push(n)});
  cur=Math.min(1,M.layers.length-1);selObj=0;
  var t=o.tileset||{};
  if(t.kind==='custom'&&t.image){var im=new Image();im.onload=function(){var tw=t.tileSize||16;TS={kind:'custom',tw:tw,cols:Math.max(1,Math.floor(im.width/tw)),count:0,flags:t.flags||[],img:im,url:t.image};TS.count=TS.cols*Math.floor(im.height/tw);refresh()};im.src=t.image}
  else{TS=mkBuiltin();if(t.flags&&t.flags.length>=32)TS.flags=t.flags.concat(BT_FLAGS.slice(t.flags.length))}
}
function fromTiled(o){
  var w=o.width,h=o.height;if(!w||!h||w>512||h>512)throw new Error('Bad map size');
  M={name:'Imported map',mode:'platform',w:w,h:h,ts:o.tilewidth||16,bg:'#8fd3ff',layers:[],objs:[]};lid=1;oid=1;
  (o.layers||[]).forEach(function(L){
    if(L.type==='tilelayer'){if(!Array.isArray(L.data))throw new Error('Tile data must be CSV/JSON (not base64) – in Tiled use Tile Layer Format: CSV');
      var n=mkLayer(L.name||'Layer',w,h,true);n.vis=L.visible!==false;n.op=L.opacity==null?1:L.opacity;for(var i=0;i<w*h;i++)n.data[i]=(L.data[i]||0)&0x1FFFFFFF;M.layers.push(n)}
    else if(L.type==='objectgroup'){(L.objects||[]).forEach(function(b){var ty=String(b.type||b.class||b.name||'').toLowerCase();if(!OT[ty])ty='trigger';var pr={};(b.properties||[]).forEach(function(p){pr[p.name]=p.value});var t=o.tilewidth||16;M.objs.push({id:oid++,type:ty,name:b.name||'',x:(b.x||0)/t,y:(b.y||0)/t-(b.gid?1:0),w:Math.max(1,(b.width||t)/t),h:Math.max(1,(b.height||t)/t),props:pr})})}
  });
  if(!M.layers.length)M.layers.push(mkLayer('Layer 1',w,h,true));cur=0;selObj=0;TS=mkBuiltin();
}
function tiledOut(){
  var ls=[],id=1;
  M.layers.forEach(function(L){ls.push({id:id++,name:L.name,type:'tilelayer',x:0,y:0,width:M.w,height:M.h,opacity:L.op,visible:L.vis,data:Array.from(L.data),properties:[{name:'collides',type:'bool',value:L.col}]})});
  ls.push({id:id++,name:'Objects',type:'objectgroup',draworder:'topdown',opacity:1,visible:true,x:0,y:0,objects:M.objs.map(function(o){
    var pr=[];for(var k in o.props)pr.push({name:k,type:'string',value:String(o.props[k])});
    return {id:o.id,name:o.name||o.type,type:o.type,x:o.x*M.ts,y:o.y*M.ts,width:o.w*M.ts,height:o.h*M.ts,rotation:0,visible:true,properties:pr}})});
  var tiles=[];for(var i=0;i<TS.count;i++){var f=TS.flags[i]|0;if(f){var pr=[];FN.forEach(function(n,j){if(f&FB[j])pr.push({name:n,type:'bool',value:true})});tiles.push({id:i,properties:pr})}}
  var iw=TS.cols*TS.tw,ih=Math.ceil(TS.count/TS.cols)*TS.tw;
  return {compressionlevel:-1,height:M.h,infinite:false,layers:ls,nextlayerid:id,nextobjectid:oid,properties:[{name:'mode',type:'string',value:M.mode}],orientation:'orthogonal',renderorder:'right-down',tiledversion:'1.10.2',tileheight:M.ts,tilewidth:M.ts,
    tilesets:[{firstgid:1,name:'tileset',image:'tileset.png',imagewidth:iw,imageheight:ih,columns:TS.cols,tilecount:TS.count,tilewidth:TS.tw,tileheight:TS.tw,margin:0,spacing:0,tiles:tiles}],type:'map',version:'1.10',width:M.w}
}

/* ---------- dungeon tools ---------- */
function selectTile(id){stamp={w:1,h:1,d:[id]};pal={x:(id-1)%TS.cols,y:Math.floor((id-1)/TS.cols),w:1,h:1}}
function wallId(){var id=stamp.d[0]|0;return id&&(fl(id)&1)?id:37}
function enclose(){var Wl=null;M.layers.forEach(function(L){if(L.col&&!Wl)Wl=L});if(!Wl)Wl=layer();var id=wallId();
  for(var x=0;x<M.w;x++){Wl.data[x]=id;Wl.data[(M.h-1)*M.w+x]=id}for(var y=0;y<M.h;y++){Wl.data[y*M.w]=id;Wl.data[y*M.w+M.w-1]=id}}
function genDungeon(w,h){
  newMap(w,h,16,'dungeon');var F=M.layers[0],Wl=M.layers[1],Dc=M.layers[2],i;F.data.fill(0);Wl.data.fill(37);
  function ri(a,b){return a+Math.floor(Math.random()*(b-a+1))}
  var rooms=[],tries=0;
  while(rooms.length<Math.max(4,Math.round(w*h/110))&&tries++<400){var rw=ri(5,11),rh=ri(4,8);if(rw>w-4||rh>h-4)continue;var rx=ri(2,w-rw-2),ry=ri(2,h-rh-2),ok=true;
    rooms.forEach(function(r){if(rx<r.x+r.w+2&&rx+rw+2>r.x&&ry<r.y+r.h+2&&ry+rh+2>r.y)ok=false});if(ok)rooms.push({x:rx,y:ry,w:rw,h:rh})}
  if(rooms.length<2){rooms=[{x:2,y:2,w:Math.min(6,w-4),h:Math.min(5,h-4)},{x:Math.max(3,w-8),y:Math.max(3,h-7),w:Math.min(6,w-4),h:Math.min(5,h-4)}]}
  rooms.sort(function(a,b){return a.x-b.x});
  function carve(x,y,fl2){if(x<1||y<1||x>=w-1||y>=h-1)return;var k=y*w+x;Wl.data[k]=0;if(!F.data[k])F.data[k]=fl2}
  var fls=[33,33,33,34,35,36];
  rooms.forEach(function(r){var f=fls[ri(0,fls.length-1)];for(var y=r.y;y<r.y+r.h;y++)for(var x=r.x;x<r.x+r.w;x++)carve(x,y,f);r.cx=r.x+(r.w>>1);r.cy=r.y+(r.h>>1)});
  for(i=1;i<rooms.length;i++){var a=rooms[i-1],b=rooms[i],x=a.cx,y=a.cy,sx=b.cx>x?1:-1,sy=b.cy>y?1:-1;if(Math.random()<.5){while(x!==b.cx){carve(x,y,33);x+=sx}while(y!==b.cy){carve(x,y,33);y+=sy}}else{while(y!==b.cy){carve(x,y,33);y+=sy}while(x!==b.cx){carve(x,y,33);x+=sx}}carve(x,y,33)}
  for(var yy=1;yy<h-1;yy++)for(var xx=1;xx<w-1;xx++){var k=yy*w+xx;if(Wl.data[k]===37&&yy<h-1&&F.data[(yy+1)*w+xx]&&Math.random()<.12)Wl.data[k]=38}
  M.objs=[];oid=1;function ob(t,x,y,n){M.objs.push({id:oid++,type:t,name:n||'',x:x,y:y,w:1,h:1,props:{}})}
  var first=rooms[0],last=rooms[rooms.length-1];ob('player',first.cx,first.cy,'Player');ob('goal',last.cx,last.cy,'Stairs');Dc.data[last.cy*w+last.cx]=39;
  if(rooms.length>3){var m=rooms[rooms.length>>1];ob('checkpoint',m.cx,m.cy,'Checkpoint')}
  rooms.forEach(function(r,idx){
    for(var n=ri(1,3);n>0;n--)if(!(idx===0&&0))ob('coin',ri(r.x,r.x+r.w-1),ri(r.y,r.y+r.h-1));
    if(idx>0&&idx<rooms.length-1||rooms.length===2&&idx===1)for(var e=ri(1,2);e>0;e--)ob('enemy',ri(r.x+1,r.x+r.w-2),ri(r.y+1,r.y+r.h-2));
    if(Math.random()<.5)Dc.data[ri(r.y,r.y+r.h-1)*w+ri(r.x,r.x+r.w-1)]=40});
  M.objs=M.objs.filter(function(o){return !(o.type==='coin'&&o.x===first.cx&&o.y===first.cy)});
  cur=1;selObj=0;selectTile(37);
}

/* ---------- sample level ---------- */
function sample(){
  var W=64,H=22;newMap(W,H,16);M.name="Sample level";
  var B=M.layers[0],G=M.layers[1],F=M.layers[2];function s(L,x,y,i){if(x>=0&&y>=0&&x<W&&y<H)L.data[y*W+x]=i}
  var GR=1,DI=2,ST=3,SB=4,SA=5,PL=7,RB=9,LV=11,WA=12,SP=13,LA=14,PF=15,CL=17,BU=18,FL=19,TR=20,LE=21,WI=22,TO=23,SG=24,CR=25,GM=28,DB=29;
  for(var x=0;x<W;x++){
    var pit=x>=22&&x<=24,pond=x>=52&&x<=55;
    if(pit){s(G,x,20,LV);s(G,x,21,DI);continue}
    if(pond){s(G,x,17,WA);s(G,x,18,WA);s(G,x,19,SA);s(G,x,20,SA);s(G,x,21,SA);continue}
    s(G,x,17,GR);for(var y=18;y<H;y++)s(G,x,y,DI);
  }
  for(x=28;x<=34;x++){s(G,x,15,GR);s(G,x,16,DI)}
  for(x=29;x<=33;x++)s(G,x,14,0);
  s(G,27,16,GR);s(G,35,16,GR);
  for(x=8;x<=11;x++)s(G,x,14,PL);
  s(G,15,16,CR);s(G,16,16,CR);s(G,16,15,CR);
  for(x=36;x<=38;x++)s(G,x,13,PF);
  for(x=44;x<=47;x++)for(y=10;y<=16;y++)s(G,x,y,(y===10?ST:SB));
  for(x=43;x<=48;x++)s(G,x,9,GR);
  for(y=9;y<=16;y++)s(G,43,y,LA);s(G,43,9,LA);
  s(G,50,16,SP);s(G,51,16,SP);
  s(G,58,16,GM);s(G,59,15,GM);s(G,59,16,GM);s(G,60,14,GM);s(G,60,15,GM);s(G,60,16,GM);
  for(var i=0;i<6;i++)s(B,2+i*11,3+(i%3),CL);
  for(i=0;i<4;i++)for(y=12;y<=14;y++)if(i<4)s(B,4+i*0,y,0);
  s(B,6,14,TR);s(B,6,15,TR);s(B,6,16,TR);for(x=5;x<=7;x++){s(B,x,13,LE);s(B,x,12,LE)}s(B,6,11,LE);
  s(B,19,16,TR);s(B,19,15,TR);s(B,19,14,TR);for(x=18;x<=20;x++){s(B,x,13,LE);s(B,x,12,LE)}
  s(B,54,13,0);for(y=10;y<=16;y++){s(B,45,y,DB)}
  s(F,5,16,BU);s(F,12,16,BU);s(F,26,16,BU);s(F,3,16,FL);s(F,9,16,FL);s(F,10,16,FL);s(F,31,14,FL);s(F,41,16,FL);s(F,2,16,SG);s(F,42,16,TO);s(F,49,16,TO);
  function ob(t,x,y,n,w,h){M.objs.push({id:oid++,type:t,name:n||'',x:x,y:y,w:w||1,h:h||1,props:{}})}
  oid=1;M.objs=[];
  ob('player',2,16,'Player');ob('checkpoint',30,14,'Checkpoint 1');ob('goal',62,16,'Goal');
  ob('enemy',12,16);ob('enemy',31,14);ob('enemy',47,8);ob('enemy',57,13);
  [[9,13],[10,13],[11,13],[16,14],[37,12],[38,12],[13,16],[20,16],[23,13],[36,12],[44,8],[46,8],[56,15],[58,12]].forEach(function(c){ob('coin',c[0],c[1],'')});
  ob('spring',39,16,'Spring');
  cur=1;selObj=0;TS=mkBuiltin();
}

/* ---------- UI ---------- */
var TOOLS=[['pen','B','✎','Pencil'],['era','E','⌫','Eraser'],['fill','F','▨','Fill'],['rect','R','▭','Rectangle'],['line','L','╱','Line'],['pick','I','⌖','Picker'],['sel','M','⬚','Select'],['obj','O','◈','Objects'],['pan','H','✥','Pan']];
var tool='pen',stamp={w:1,h:1,d:[1]},pal={x:0,y:0,w:1,h:1},brush=1,pz=2,clip=null,sel=null;
var V={z:2,px:20,py:20},showGrid=true,showCol=false,dimOthers=false,snapOn=true,hover=null,space=false,over=false,playing=false;
root.innerHTML=
'<div class="lv">'+
'<div class="lv-bar">'+
 '<button type="button" class="ed-btn" id="bNew" title="New blank map">New</button>'+
 '<button type="button" class="ed-btn" id="bSample" title="Load the sample platformer level">Sample</button><button type="button" class="ed-btn" id="bDun" title="Generate a random enclosed dungeon">🏰 New dungeon</button>'+
 '<label class="ed-btn lv-file" title="Open a SkeleUtils JSON or Tiled TMJ file">Import<input type="file" id="fImp" accept=".json,.tmj,application/json" hidden></label>'+
 '<button type="button" class="ed-btn" id="bExp">Export…</button>'+
 '<span class="lv-sep"></span>'+
 '<button type="button" class="ed-btn" id="bUndo" title="Undo (Ctrl+Z)">↶ Undo</button>'+
 '<button type="button" class="ed-btn" id="bRedo" title="Redo (Ctrl+Y)">↷ Redo</button>'+
 '<span class="lv-sep"></span>'+
 '<button type="button" class="ed-btn" id="zOut" title="Zoom out (−)">−</button><span id="zTxt" class="lv-z">200%</span><button type="button" class="ed-btn" id="zIn" title="Zoom in (+)">+</button><button type="button" class="ed-btn" id="zFit" title="Fit map (0)">Fit</button>'+
 '<label class="lv-chk"><input type="checkbox" id="cGrid" checked> Grid <kbd>G</kbd></label>'+
 '<label class="lv-chk"><input type="checkbox" id="cCol"> Collision <kbd>C</kbd></label>'+
 '<label class="lv-chk"><input type="checkbox" id="cDim"> Dim other layers</label>'+
 '<button type="button" class="ed-btn pri" id="bPlay" title="Playtest (P)">▶ Playtest</button>'+
'</div>'+
'<div class="lv-main">'+
 '<div class="lv-tools" id="tools"></div>'+
 '<div class="lv-viewbox"><div class="lv-view" id="view"><canvas id="cv"></canvas><div class="lv-hud" id="hud"></div></div>'+
 '<div class="lv-opts"><label>Brush <select id="brush"><option>1</option><option>2</option><option>3</option><option>4</option></select></label><label class="lv-chk"><input type="checkbox" id="cSnap" checked> Snap objects to tiles</label><span class="note" id="tip"></span></div></div>'+
 '<div class="lv-side">'+
  '<details open class="lv-sec"><summary>Tiles</summary><div class="lv-palwrap"><canvas id="pal"></canvas></div>'+
   '<div class="lv-row"><span id="tinfo" class="note"></span></div>'+
   '<div class="lv-row" id="flags"></div>'+
   '<div class="lv-row"><label class="ed-btn lv-file">Use my tileset…<input type="file" id="fTs" accept="image/*" hidden></label><label>Tile px <input type="number" id="tsw" min="4" max="256" value="16" style="width:64px"></label></div>'+
   '<div class="lv-row"><button type="button" class="ed-btn" id="bTsReset">Built-in tiles</button><label>Zoom <input type="range" id="pzr" min="1" max="4" value="2" style="width:80px"></label></div></details>'+
  '<details open class="lv-sec"><summary>Layers</summary><div id="layers" class="lv-layers"></div>'+
   '<div class="lv-row"><button type="button" class="ed-btn" id="lAdd" title="Add layer">+</button><button type="button" class="ed-btn" id="lDup" title="Duplicate layer">⧉</button><button type="button" class="ed-btn" id="lUp" title="Move up">↑</button><button type="button" class="ed-btn" id="lDn" title="Move down">↓</button><button type="button" class="ed-btn" id="lDel" title="Delete layer">🗑</button></div>'+
   '<div class="lv-row"><input type="text" id="lName" aria-label="Layer name" style="width:120px"><label class="lv-chk"><input type="checkbox" id="lCol"> Collides</label></div>'+
   '<div class="lv-row"><label>Opacity <input type="range" id="lOp" min="0" max="100" value="100" style="width:110px"></label></div></details>'+
  '<details open class="lv-sec"><summary>Objects</summary><div class="lv-row"><select id="oType"></select><span class="note">Pick the Objects tool (O), click the map.</span></div><div id="oList" class="lv-layers"></div><div id="oProps"></div></details>'+
  '<details class="lv-sec"><summary>Map</summary>'+
   '<div class="lv-row"><label>Name <input type="text" id="mName" style="width:130px"></label></div>'+
   '<div class="lv-row"><label>Mode <select id="mMode"><option value="platform">Platformer (side view)</option><option value="dungeon">Dungeon (top-down)</option></select></label></div>'+
   '<div class="lv-row"><button type="button" class="ed-btn" id="mEnc" title="Draw a wall border around the whole map">Enclose with walls</button><button type="button" class="ed-btn" id="mGen" title="Replace the map with a random dungeon">Random dungeon</button></div>'+
   '<div class="lv-row"><label>W <input type="number" id="mW" min="1" max="512" style="width:64px"></label><label>H <input type="number" id="mH" min="1" max="512" style="width:64px"></label><label>Tile <input type="number" id="mT" min="4" max="256" style="width:64px"></label></div>'+
   '<div class="lv-row"><label>Anchor <select id="mA"><option value="0,0">top left</option><option value="1,0">top</option><option value="2,0">top right</option><option value="0,1">left</option><option value="1,1">center</option><option value="2,1">right</option><option value="0,2">bottom left</option><option value="1,2">bottom</option><option value="2,2">bottom right</option></select></label><label>Sky <input type="color" id="mBg" style="width:44px;height:30px"></label></div>'+
   '<div class="lv-row"><button type="button" class="ed-btn" id="mApply">Resize map</button><button type="button" class="ed-btn" id="mNew">New blank map</button></div></details>'+
 '</div></div>'+
 '<div class="lv-export ed-panel" id="expP" hidden>'+
  '<div class="ed-row"><b>Export</b><button type="button" class="ed-btn pri" id="eProj">Project (.json)</button><button type="button" class="ed-btn" id="eTmj">Tiled map (.tmj)</button><button type="button" class="ed-btn" id="eTs">Tileset (.png)</button><button type="button" class="ed-btn" id="ePng">Map image (.png)</button></div>'+
  '<div class="ed-row"><label>Layer <select id="eLay"></select></label><label>Format <select id="eFmt"><option value="csv">CSV</option><option value="js">JavaScript array</option><option value="json">JSON</option><option value="py">Python list</option><option value="gd">GDScript</option><option value="cs">C# int[,]</option><option value="c">C array</option><option value="lua">Lua table</option></select></label><label class="lv-chk"><input type="checkbox" id="eZero"> 0-based tile index, empty = -1</label></div>'+
  '<textarea id="eOut" rows="8" readonly spellcheck="false" style="width:100%;font-family:monospace;font-size:12px"></textarea>'+
  '<div class="ed-row"><button type="button" class="ed-btn" id="eCopy">Copy</button><button type="button" class="ed-btn" id="eDl">Download</button><span class="note">Tile ids: 0 = empty, 1 = first tile of the tileset (row by row). Objects are in the project and Tiled files.</span></div>'+
 '</div>'+
 '<p class="note" id="msg" aria-live="polite"></p>'+
'</div>';
var cv=$('#cv'),g=cv.getContext('2d'),view=$('#view'),palc=$('#pal'),pg=palc.getContext('2d'),dpr=1;

function msg(t){$('#msg').textContent=t||''}
/* tools */
var th='';TOOLS.forEach(function(t){th+='<button type="button" class="lv-t" data-t="'+t[0]+'" title="'+t[3]+' ('+t[1]+')"><span>'+t[2]+'</span><small>'+t[3]+'</small></button>'});$('#tools').innerHTML=th;
function setTool(t){tool=t;[].forEach.call(root.querySelectorAll('.lv-t'),function(b){b.setAttribute('aria-pressed',b.getAttribute('data-t')===t?'true':'false')});cv.style.cursor=t==='pan'?'grab':t==='pick'?'copy':'crosshair';
  var tips={pen:'Click or drag to paint. Right-click picks a tile.',era:'Drag to erase tiles on the active layer.',fill:'Click to flood fill (uses the selected tiles as a pattern).',rect:'Drag a rectangle. Hold Shift for an outline.',line:'Drag to draw a line.',pick:'Click a tile to pick it.',sel:'Drag to select. Drag inside to move (Alt = copy). Ctrl+C / X / V.',obj:'Click to place, drag to move, Delete or right-click to remove.',pan:'Drag to pan. Space + drag also pans.'};$('#tip').textContent=tips[t]||'';draw()}
root.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.lv-t');if(b)setTool(b.getAttribute('data-t'))});

/* palette */
function palSize(){return TS.tw*pz}
function drawPal(){
  var pw=TS.cols*palSize(),rows=Math.ceil(TS.count/TS.cols),ph=Math.max(1,rows)*palSize();
  palc.width=pw;palc.height=ph;palc.style.width=pw+'px';palc.style.height=ph+'px';
  pg.imageSmoothingEnabled=false;pg.clearRect(0,0,pw,ph);
  pg.fillStyle='rgba(128,128,128,.18)';for(var y=0;y<rows;y++)for(var x=0;x<TS.cols;x++)if((x+y)%2)pg.fillRect(x*palSize(),y*palSize(),palSize(),palSize());
  pg.drawImage(TS.img,0,0,TS.cols*TS.tw,rows*TS.tw,0,0,pw,ph);
  var s=palSize();
  for(var i=0;i<TS.count;i++){var f=TS.flags[i]|0;if(!f)continue;var px=(i%TS.cols)*s,py=Math.floor(i/TS.cols)*s,k=0;for(var j=0;j<5;j++)if(f&FB[j]){pg.fillStyle=FC[j];pg.fillRect(px+1+k*4,py+1,3,3);k++}}
  pg.strokeStyle='rgba(255,255,255,.9)';pg.lineWidth=2;pg.strokeRect(pal.x*s+1,pal.y*s+1,pal.w*s-2,pal.h*s-2);
  pg.strokeStyle='rgba(0,0,0,.7)';pg.lineWidth=1;pg.strokeRect(pal.x*s+2.5,pal.y*s+2.5,pal.w*s-5,pal.h*s-5);
  var id=stamp.d[0]||0;$('#tinfo').textContent=(stamp.w*stamp.h>1?stamp.w+'×'+stamp.h+' tiles selected':id?tname(id)+' (id '+id+')':'Eraser / empty');
  var fh='';FN.forEach(function(n,j){fh+='<label class="lv-chk" title="Tile property: '+n+'"><input type="checkbox" data-fl="'+j+'"'+(id&&(fl(id)&FB[j])?' checked':'')+'> <i style="background:'+FC[j]+'"></i>'+n+'</label>'});$('#flags').innerHTML=fh;
}
function setStampFromPal(){var d=[];for(var y=0;y<pal.h;y++)for(var x=0;x<pal.w;x++){var i=(pal.y+y)*TS.cols+pal.x+x;d.push(i<TS.count?i+1:0)}stamp={w:pal.w,h:pal.h,d:d}}
var pdrag=null;
function ptile(e){var r=palc.getBoundingClientRect(),s=palSize();return [clamp(Math.floor((e.clientX-r.left)/s),0,TS.cols-1),clamp(Math.floor((e.clientY-r.top)/s),0,Math.max(0,Math.ceil(TS.count/TS.cols)-1))]}
palc.addEventListener('pointerdown',function(e){e.preventDefault();palc.setPointerCapture(e.pointerId);var t=ptile(e);pdrag=t;pal={x:t[0],y:t[1],w:1,h:1};if(tool!=='pen'&&tool!=='fill'&&tool!=='rect'&&tool!=='line')setTool('pen');setStampFromPal();drawPal()});
palc.addEventListener('pointermove',function(e){if(!pdrag)return;var t=ptile(e);pal={x:Math.min(pdrag[0],t[0]),y:Math.min(pdrag[1],t[1]),w:Math.abs(t[0]-pdrag[0])+1,h:Math.abs(t[1]-pdrag[1])+1};setStampFromPal();drawPal()});
palc.addEventListener('pointerup',function(){pdrag=null});
$('#flags').addEventListener('change',function(e){var j=e.target.getAttribute('data-fl');if(j==null)return;j=+j;stamp.d.forEach(function(id){if(!id)return;var f=TS.flags[id-1]|0;TS.flags[id-1]=e.target.checked?(f|FB[j]):(f&~FB[j])});for(var i=0;i<TS.count;i++)if(TS.flags[i]==null)TS.flags[i]=0;drawPal();draw();touched()});
$('#pzr').oninput=function(){pz=+this.value;drawPal()};
$('#fTs').onchange=function(){var f=this.files[0];this.value='';if(!f)return;var fr=new FileReader();fr.onload=function(){var im=new Image();im.onload=function(){var tw=clamp(parseInt($('#tsw').value)||16,4,256);TS={kind:'custom',tw:tw,cols:Math.max(1,Math.floor(im.width/tw)),count:0,flags:[],img:im,url:fr.result};TS.count=TS.cols*Math.floor(im.height/tw);if(TS.count<1){msg('That image is smaller than one tile. Lower the tile size.');TS=mkBuiltin();return}M.ts=tw;pal={x:0,y:0,w:1,h:1};stamp={w:1,h:1,d:[1]};pz=clamp(Math.floor(260/(TS.cols*tw)),1,4);$('#pzr').value=pz;refresh();msg('Tileset loaded: '+TS.count+' tiles ('+TS.cols+' columns). Set tile flags (solid, hazard…) in the Tiles panel.')};im.onerror=function(){msg('Could not read that image.')};im.src=fr.result};fr.readAsDataURL(f)};
$('#tsw').onchange=function(){if(TS.kind!=='custom')return;var tw=clamp(parseInt(this.value)||16,4,256);TS.tw=tw;TS.cols=Math.max(1,Math.floor(TS.img.width/tw));TS.count=TS.cols*Math.floor(TS.img.height/tw);M.ts=tw;refresh()};
$('#bTsReset').onclick=function(){TS=mkBuiltin();pal={x:0,y:0,w:1,h:1};stamp={w:1,h:1,d:[1]};pz=2;$('#pzr').value=2;$('#tsw').value=16;refresh()};

/* layers / objects / map panels */
function drawLayers(){
  var h='';for(var i=M.layers.length-1;i>=0;i--){var L=M.layers[i];h+='<div class="lv-lr'+(i===cur?' on':'')+'" data-i="'+i+'"><button type="button" class="lv-eye" data-eye="'+i+'" title="Show / hide">'+(L.vis?'◉':'○')+'</button><span>'+esc(L.name)+'</span>'+(L.col?'<em>solid</em>':'')+'</div>'}
  $('#layers').innerHTML=h;var L=layer();$('#lName').value=L.name;$('#lCol').checked=L.col;$('#lOp').value=Math.round(L.op*100);
  var o='';M.layers.forEach(function(l,i){o+='<option value="'+i+'">'+esc(l.name)+'</option>'});var ev=$('#eLay').value;$('#eLay').innerHTML=o;$('#eLay').value=ev!==''&&M.layers[ev]?ev:cur;
}
$('#layers').addEventListener('click',function(e){var eye=e.target.getAttribute('data-eye');if(eye!=null){var L=M.layers[+eye];L.vis=!L.vis;drawLayers();draw();touched();return}var r=e.target.closest('.lv-lr');if(r){cur=+r.getAttribute('data-i');sel=null;drawLayers();draw()}});
$('#lName').onchange=function(){var v=this.value.trim()||'Layer';op(function(){layer().name=v})};
$('#lCol').onchange=function(){var v=this.checked;op(function(){layer().col=v})};
$('#lOp').oninput=function(){layer().op=this.value/100;draw();touched()};
$('#lAdd').onclick=function(){op(function(){var n=mkLayer('Layer '+(M.layers.length+1),M.w,M.h,true);M.layers.splice(cur+1,0,n);cur++})};
$('#lDup').onclick=function(){op(function(){var s=layer(),n=mkLayer(s.name+' copy',M.w,M.h,s.col);n.data.set(s.data);n.op=s.op;M.layers.splice(cur+1,0,n);cur++})};
$('#lUp').onclick=function(){if(cur<M.layers.length-1)op(function(){var t=M.layers[cur];M.layers[cur]=M.layers[cur+1];M.layers[cur+1]=t;cur++})};
$('#lDn').onclick=function(){if(cur>0)op(function(){var t=M.layers[cur];M.layers[cur]=M.layers[cur-1];M.layers[cur-1]=t;cur--})};
$('#lDel').onclick=function(){if(M.layers.length<2){msg('A map needs at least one layer.');return}op(function(){M.layers.splice(cur,1);cur=Math.max(0,cur-1)})};
var ot='';for(var k in OT)ot+='<option value="'+k+'">'+OT[k].n+'</option>';$('#oType').innerHTML=ot;
function oById(id){for(var i=0;i<M.objs.length;i++)if(M.objs[i].id===id)return M.objs[i]}
function drawObjs(){
  var h='';M.objs.forEach(function(o){h+='<div class="lv-lr'+(o.id===selObj?' on':'')+'" data-o="'+o.id+'"><i class="lv-dot" style="background:'+OT[o.type].c+'"></i><span>'+esc(o.name||OT[o.type].n)+'</span><em>'+o.x+','+o.y+'</em></div>'});
  $('#oList').innerHTML=h||'<p class="note" style="margin:4px 0">No objects yet.</p>';
  var o=oById(selObj),p=$('#oProps');
  if(!o){p.innerHTML='';return}
  var pr='';for(var k in o.props)pr+=k+'='+o.props[k]+'\n';
  p.innerHTML='<div class="lv-row"><label>Name <input type="text" id="opN" value="'+esc(o.name)+'" style="width:110px"></label></div><div class="lv-row"><label>Type <select id="opT">'+Object.keys(OT).map(function(k){return '<option value="'+k+'"'+(k===o.type?' selected':'')+'>'+OT[k].n+'</option>'}).join('')+'</select></label></div>'+
   '<div class="lv-row"><label>X <input type="number" id="opX" step="0.25" value="'+o.x+'" style="width:60px"></label><label>Y <input type="number" id="opY" step="0.25" value="'+o.y+'" style="width:60px"></label></div><div class="lv-row"><label>W <input type="number" id="opW" min="1" step="1" value="'+o.w+'" style="width:60px"></label><label>H <input type="number" id="opH" min="1" step="1" value="'+o.h+'" style="width:60px"></label></div>'+
   '<label class="note" for="opP">Custom properties (key=value per line)</label><textarea id="opP" rows="3" style="width:100%;font-family:monospace;font-size:12px" spellcheck="false">'+esc(pr)+'</textarea><div class="lv-row"><button type="button" class="ed-btn" id="opDel">Delete object</button></div>';
}
$('#oList').addEventListener('click',function(e){var r=e.target.closest('.lv-lr');if(r){selObj=+r.getAttribute('data-o');drawObjs();draw()}});
$('#oProps').addEventListener('change',function(e){var o=oById(selObj);if(!o)return;var id=e.target.id;
  op(function(){if(id==='opN')o.name=e.target.value;else if(id==='opT')o.type=e.target.value;else if(id==='opX')o.x=+e.target.value||0;else if(id==='opY')o.y=+e.target.value||0;else if(id==='opW')o.w=Math.max(1,+e.target.value||1);else if(id==='opH')o.h=Math.max(1,+e.target.value||1);
    else if(id==='opP'){var pr={};e.target.value.split('\n').forEach(function(l){var i=l.indexOf('=');if(i>0)pr[l.slice(0,i).trim()]=l.slice(i+1).trim()});o.props=pr}})});
$('#oProps').addEventListener('click',function(e){if(e.target.id==='opDel')delObj(selObj)});
function delObj(id){if(!oById(id))return;op(function(){M.objs=M.objs.filter(function(o){return o.id!==id});selObj=0})}
function mapPanel(){$('#mMode').value=M.mode;$('#mName').value=M.name;$('#mW').value=M.w;$('#mH').value=M.h;$('#mT').value=M.ts;$('#mBg').value=M.bg}
$('#mMode').onchange=function(){var v=this.value;op(function(){M.mode=v;if(v==='dungeon'&&M.bg==='#8fd3ff')M.bg='#14161c';if(v==='platform'&&M.bg==='#14161c')M.bg='#8fd3ff'});msg(v==='dungeon'?'Dungeon mode: the playtest is top-down with torchlight. Use "Enclose with walls" to seal the map edge.':'Platformer mode.')};
$('#mEnc').onclick=function(){op(function(){enclose()});msg('Walls added around the edge of the map (on the first solid layer).')};
function newDungeon(w,h){op(function(){var nm=M.name;genDungeon(w,h);sel=null});fit();msg('Random dungeon generated. Press ▶ Playtest, or click again for another.')}
$('#mGen').onclick=function(){newDungeon(clamp(parseInt($('#mW').value)||40,20,200),clamp(parseInt($('#mH').value)||30,16,200))};
$('#bDun').onclick=function(){newDungeon(40,28)};
$('#mName').onchange=function(){var v=this.value.trim()||'My Level';op(function(){M.name=v})};
$('#mBg').oninput=function(){M.bg=this.value;draw();touched()};
$('#mApply').onclick=function(){
  var nw=clamp(parseInt($('#mW').value)||M.w,1,512),nh=clamp(parseInt($('#mH').value)||M.h,1,512),nt=clamp(parseInt($('#mT').value)||M.ts,4,256),a=$('#mA').value.split(',').map(Number);
  op(function(){var ow=M.w,oh=M.h,dx=a[0]===0?0:a[0]===1?Math.floor((nw-ow)/2):nw-ow,dy=a[1]===0?0:a[1]===1?Math.floor((nh-oh)/2):nh-oh;
    M.layers.forEach(function(L){var d=new Int32Array(nw*nh);for(var y=0;y<oh;y++)for(var x=0;x<ow;x++){var X=x+dx,Y=y+dy;if(X>=0&&Y>=0&&X<nw&&Y<nh)d[Y*nw+X]=L.data[y*ow+x]}L.data=d});
    M.objs.forEach(function(o){o.x+=dx;o.y+=dy});M.objs=M.objs.filter(function(o){return o.x>=0&&o.y>=0&&o.x<nw&&o.y<nh});M.w=nw;M.h=nh;M.ts=nt;sel=null});fit();msg('Map is now '+nw+'×'+nh+' tiles.')};
$('#mNew').onclick=function(){if(!confirm('Start a new blank map? The current map is replaced (you can still undo once).'))return;
  var nw=clamp(parseInt($('#mW').value)||40,1,512),nh=clamp(parseInt($('#mH').value)||20,1,512),nt=clamp(parseInt($('#mT').value)||16,4,256);
  op(function(){var nm=M.name,md=M.mode;newMap(nw,nh,nt,md);if(md==='dungeon')selectTile(37);M.name=nm;sel=null});fit()};
$('#bNew').onclick=function(){$('#mNew').onclick()};
$('#bSample').onclick=function(){if(!confirm('Load the sample level? The current map is replaced (you can still undo once).'))return;op(function(){sample();sel=null});fit()};

function refresh(){drawLayers();drawObjs();mapPanel();drawPal();$('#tsw').value=TS.tw;$('#bUndo').disabled=hp===0;$('#bRedo').disabled=hp>=hist.length;draw();if(!$('#expP').hidden)expOut()}

/* ---------- rendering ---------- */
function resize(){var r=view.getBoundingClientRect();dpr=window.devicePixelRatio||1;cv.width=Math.max(1,Math.round(r.width*dpr));cv.height=Math.max(1,Math.round(r.height*dpr));draw()}
function fit(){var w=view.clientWidth,h=view.clientHeight,z=Math.min((w-24)/(M.w*M.ts),(h-24)/(M.h*M.ts));V.z=clamp(z,.1,16);V.px=Math.round((w-M.w*M.ts*V.z)/2);V.py=Math.round((h-M.h*M.ts*V.z)/2);draw()}
function tileDraw(c,id,dx,dy,dw,dh){var i=id-1;c.drawImage(TS.img,(i%TS.cols)*TS.tw,Math.floor(i/TS.cols)*TS.tw,TS.tw,TS.tw,dx,dy,dw,dh)}
function paintLayer(c,L,s,ox,oy,x0,x1,y0,y1){
  for(var y=y0;y<y1;y++){var dy=Math.floor(oy+y*s),dh=Math.floor(oy+(y+1)*s)-dy;for(var x=x0;x<x1;x++){var id=L.data[y*M.w+x];if(id>0&&id<=TS.count){var dx=Math.floor(ox+x*s);tileDraw(c,id,dx,dy,Math.floor(ox+(x+1)*s)-dx,dh)}}}
}
function gline(x1,y1,x2,y2){g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()}
function draw(){
  if(playing)return;
  var w=view.clientWidth,h=view.clientHeight,s=M.ts*V.z;
  g.setTransform(dpr,0,0,dpr,0,0);g.imageSmoothingEnabled=false;g.clearRect(0,0,w,h);
  g.fillStyle=getComputedStyle(root).getPropertyValue('--lvbg')||'#1d2430';g.fillStyle='#1d2430';g.fillRect(0,0,w,h);
  g.fillStyle=M.bg;g.fillRect(V.px,V.py,M.w*s,M.h*s);
  var x0=Math.max(0,Math.floor(-V.px/s)),x1=Math.min(M.w,Math.ceil((w-V.px)/s)),y0=Math.max(0,Math.floor(-V.py/s)),y1=Math.min(M.h,Math.ceil((h-V.py)/s));
  M.layers.forEach(function(L,i){if(!L.vis)return;g.globalAlpha=L.op*(dimOthers&&i!==cur?.3:1);paintLayer(g,L,s,V.px,V.py,x0,x1,y0,y1)});g.globalAlpha=1;
  if(showCol){M.layers.forEach(function(L){if(!L.vis||!L.col)return;for(var y=y0;y<y1;y++)for(var x=x0;x<x1;x++){var id=L.data[y*M.w+x];if(!id)continue;var f=fl(id);if(!f)continue;var dx=V.px+x*s,dy=V.py+y*s;
    if(f&1){g.fillStyle='rgba(239,68,68,.38)';g.fillRect(dx,dy,s,s)}if(f&2){g.fillStyle='rgba(217,70,239,.5)';g.fillRect(dx,dy,s,s)}if(f&16){g.fillStyle='rgba(59,130,246,.35)';g.fillRect(dx,dy,s,s)}if(f&8){g.fillStyle='rgba(34,211,238,.4)';g.fillRect(dx+s*.35,dy,s*.3,s)}if(f&4){g.fillStyle='rgba(250,204,21,.8)';g.fillRect(dx,dy,s,Math.max(2,s*.2))}}})}
  if(showGrid&&s>=6){g.strokeStyle='rgba(255,255,255,.2)';g.lineWidth=1;var gx0=V.px,gy0=V.py,gw=M.w*s,gh=M.h*s;
    for(var x=x0;x<=x1;x++)gline(Math.round(gx0+x*s)+.5,Math.max(gy0,0),Math.round(gx0+x*s)+.5,Math.min(gy0+gh,h));
    for(var y=y0;y<=y1;y++)gline(Math.max(gx0,0),Math.round(gy0+y*s)+.5,Math.min(gx0+gw,w),Math.round(gy0+y*s)+.5)}
  g.strokeStyle='rgba(255,255,255,.7)';g.lineWidth=2;g.strokeRect(V.px-1,V.py-1,M.w*s+2,M.h*s+2);
  /* objects */
  M.objs.forEach(function(o){var t=OT[o.type],dx=V.px+o.x*s,dy=V.py+o.y*s,ow=o.w*s,oh=o.h*s;g.globalAlpha=.85;g.fillStyle=t.c;if(o.type==='trigger'){g.globalAlpha=.3;g.fillRect(dx,dy,ow,oh);g.globalAlpha=1;g.strokeStyle=t.c;g.lineWidth=2;g.strokeRect(dx+1,dy+1,ow-2,oh-2)}else{g.beginPath();var r=Math.min(ow,oh)*.5;if(o.type==='coin'){g.arc(dx+ow/2,dy+oh/2,r*.6,0,7)}else{g.rect(dx+s*.1,dy+s*.1,ow-s*.2,oh-s*.2)}g.fill();g.globalAlpha=1}
    if(s>=10){g.fillStyle=o.type==='coin'?'#6b4e00':'#fff';g.font='bold '+Math.round(s*.5)+'px sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t.s,dx+ow/2,dy+oh/2+1)}
    if(o.id===selObj){g.strokeStyle='#fff';g.lineWidth=2;g.setLineDash([5,3]);g.strokeRect(dx-1,dy-1,ow+2,oh+2);g.setLineDash([])}g.globalAlpha=1});
  /* selection + previews */
  if(sel){var sx=V.px+sel.x*s,sy=V.py+sel.y*s;if(drag&&drag.mode==='move'){var ox=drag.dx*s,oy=drag.dy*s;g.globalAlpha=.8;for(var yy=0;yy<sel.h;yy++)for(var xx=0;xx<sel.w;xx++){var id=drag.buf[yy*sel.w+xx];if(id>0&&id<=TS.count)tileDraw(g,id,Math.round(sx+ox+xx*s),Math.round(sy+oy+yy*s),Math.ceil(s),Math.ceil(s))}g.globalAlpha=1;sx+=ox;sy+=oy}
    g.strokeStyle='#fff';g.lineWidth=2;g.setLineDash([6,4]);g.strokeRect(sx,sy,sel.w*s,sel.h*s);g.strokeStyle='#000';g.lineDashOffset=5;g.strokeRect(sx,sy,sel.w*s,sel.h*s);g.setLineDash([]);g.lineDashOffset=0}
  if(drag&&drag.ghost){g.globalAlpha=.65;drag.ghost.forEach(function(p){if(p[2]>0&&p[2]<=TS.count)tileDraw(g,p[2],Math.round(V.px+p[0]*s),Math.round(V.py+p[1]*s),Math.ceil(s),Math.ceil(s))});g.globalAlpha=1}
  else if(hover&&over&&!drag){var hx=hover[0],hy=hover[1];
    if(tool==='pen'||tool==='fill'){g.globalAlpha=.6;var st=stamp,bs=(st.w*st.h===1&&tool==='pen')?brush:1,off=Math.floor(bs/2);
      if(bs>1){for(var a=0;a<bs;a++)for(var b=0;b<bs;b++)if(stamp.d[0])tileDraw(g,stamp.d[0],Math.round(V.px+(hx-off+a)*s),Math.round(V.py+(hy-off+b)*s),Math.ceil(s),Math.ceil(s))}
      else for(var b2=0;b2<st.h;b2++)for(var a2=0;a2<st.w;a2++){var id2=st.d[b2*st.w+a2];if(id2>0&&id2<=TS.count)tileDraw(g,id2,Math.round(V.px+(hx+a2)*s),Math.round(V.py+(hy+b2)*s),Math.ceil(s),Math.ceil(s))}g.globalAlpha=1}
    var hw=(tool==='pen'&&stamp.w*stamp.h===1)?brush:(tool==='pen'||tool==='fill')&&stamp.w*stamp.h>1?0:tool==='era'?brush:1,ho=(tool==='pen'||tool==='era')&&stamp.w*stamp.h===1||tool==='era'?Math.floor(hw/2):0;
    g.strokeStyle='#fff';g.lineWidth=1.5;if(tool==='pen'&&stamp.w*stamp.h>1)g.strokeRect(V.px+hx*s,V.py+hy*s,stamp.w*s,stamp.h*s);else g.strokeRect(V.px+(hx-ho)*s,V.py+(hy-ho)*s,(hw||1)*s,(hw||1)*s)}
  var tx=hover?hover[0]+','+hover[1]:'';$('#hud').textContent=(hover&&hover[0]>=0&&hover[1]>=0&&hover[0]<M.w&&hover[1]<M.h?'x '+tx+' · ':'')+M.w+'×'+M.h+' · '+layer().name;
  $('#zTxt').textContent=Math.round(V.z*100)+'%';
}

/* ---------- interaction ---------- */
var drag=null,ptrs={},pinch=null;
function tp(e){var r=cv.getBoundingClientRect(),s=M.ts*V.z;return [Math.floor((e.clientX-r.left-V.px)/s),Math.floor((e.clientY-r.top-V.py)/s)]}
function fp(e){var r=cv.getBoundingClientRect(),s=M.ts*V.z;return [(e.clientX-r.left-V.px)/s,(e.clientY-r.top-V.py)/s]}
function inb(x,y){return x>=0&&y>=0&&x<M.w&&y<M.h}
function stampAt(x,y){var L=layer(),bs=(stamp.w*stamp.h===1)?brush:1;
  if(bs>1||stamp.w*stamp.h===1){var off=Math.floor(bs/2);for(var a=0;a<bs;a++)for(var b=0;b<bs;b++)put(L,x-off+a,y-off+b,stamp.d[0]|0)}
  else for(var j=0;j<stamp.h;j++)for(var i=0;i<stamp.w;i++){var id=stamp.d[j*stamp.w+i];if(id)put(L,x+i,y+j,id)}}
function eraseAt(x,y){var L=layer(),off=Math.floor(brush/2);for(var a=0;a<brush;a++)for(var b=0;b<brush;b++)put(L,x-off+a,y-off+b,0)}
function lineTiles(x0,y0,x1,y1,fn){var dx=Math.abs(x1-x0),dy=Math.abs(y1-y0),sx=x0<x1?1:-1,sy=y0<y1?1:-1,er=dx-dy,n=0;while(n++<5000){fn(x0,y0);if(x0===x1&&y0===y1)break;var e2=2*er;if(e2>-dy){er-=dy;x0+=sx}if(e2<dx){er+=dx;y0+=sy}}}
function patId(x,y,ox,oy){var w=stamp.w,h=stamp.h;return stamp.d[(((y-oy)%h+h)%h)*w+(((x-ox)%w+w)%w)]|0}
function flood(x,y){
  var L=layer();if(!inb(x,y))return;var t=L.data[y*M.w+x],seen=new Uint8Array(M.w*M.h),st=[[x,y]],n=0;
  if(stamp.w*stamp.h===1&&(stamp.d[0]|0)===t)return;
  var inS=sel&&x>=sel.x&&y>=sel.y&&x<sel.x+sel.w&&y<sel.y+sel.h;
  begin();
  while(st.length&&n++<300000){var p=st.pop(),px=p[0],py=p[1];if(!inb(px,py))continue;var i=py*M.w+px;if(seen[i]||L.data[i]!==t)continue;if(inS&&!(px>=sel.x&&py>=sel.y&&px<sel.x+sel.w&&py<sel.y+sel.h))continue;seen[i]=1;put(L,px,py,patId(px,py,x,y));st.push([px+1,py],[px-1,py],[px,py+1],[px,py-1])}
  commit();
}
function copySel(){if(!sel)return null;var L=layer(),d=[];for(var y=0;y<sel.h;y++)for(var x=0;x<sel.w;x++)d.push(L.data[(sel.y+y)*M.w+sel.x+x]);return d}
function clearSel(){if(!sel)return;var L=layer();begin();for(var y=0;y<sel.h;y++)for(var x=0;x<sel.w;x++)put(L,sel.x+x,sel.y+y,0);commit();draw()}
function objAt(fx,fy){for(var i=M.objs.length-1;i>=0;i--){var o=M.objs[i];if(fx>=o.x&&fx<o.x+o.w&&fy>=o.y&&fy<o.y+o.h)return o}return null}
function pickAt(x,y){if(!inb(x,y))return;var L=layer(),id=L.data[y*M.w+x];if(!id){for(var i=M.layers.length-1;i>=0;i--){if(M.layers[i].data[y*M.w+x]){id=M.layers[i].data[y*M.w+x];break}}}if(!id)return;stamp={w:1,h:1,d:[id]};pal={x:(id-1)%TS.cols,y:Math.floor((id-1)/TS.cols),w:1,h:1};drawPal()}
cv.addEventListener('contextmenu',function(e){e.preventDefault()});
cv.addEventListener('pointerdown',function(e){
  cv.setPointerCapture(e.pointerId);ptrs[e.pointerId]={x:e.clientX,y:e.clientY};
  if(Object.keys(ptrs).length===2){if(drag&&stroke)commit();drag=null;var k=Object.keys(ptrs),a=ptrs[k[0]],b=ptrs[k[1]];pinch={d:Math.hypot(a.x-b.x,a.y-b.y),cx:(a.x+b.x)/2,cy:(a.y+b.y)/2};return}
  var t=tp(e),f=fp(e);
  if(e.button===1||space||tool==='pan'){drag={mode:'pan',sx:e.clientX,sy:e.clientY,px:V.px,py:V.py};cv.style.cursor='grabbing';return}
  if(e.button===2){if(tool==='obj'){var ob=objAt(f[0],f[1]);if(ob)delObj(ob.id)}else pickAt(t[0],t[1]);return}
  if(e.button!==0)return;
  if(tool==='pen'||tool==='era'){begin();drag={mode:'paint',last:t};if(tool==='pen')stampAt(t[0],t[1]);else eraseAt(t[0],t[1]);draw()}
  else if(tool==='fill'){flood(t[0],t[1]);draw()}
  else if(tool==='rect'||tool==='line'){drag={mode:tool,a:t,b:t,ghost:[]};ghostUpd(e.shiftKey)}
  else if(tool==='pick'){pickAt(t[0],t[1]);setTool('pen')}
  else if(tool==='sel'){if(sel&&t[0]>=sel.x&&t[1]>=sel.y&&t[0]<sel.x+sel.w&&t[1]<sel.y+sel.h)drag={mode:'move',a:t,dx:0,dy:0,buf:copySel(),copy:e.altKey||e.ctrlKey};else{sel={x:clamp(t[0],0,M.w-1),y:clamp(t[1],0,M.h-1),w:1,h:1};drag={mode:'newsel',a:[sel.x,sel.y]}}draw()}
  else if(tool==='obj'){var ob2=objAt(f[0],f[1]);if(ob2){selObj=ob2.id;drag={mode:'omove',o:ob2,before:snap(),ox:ob2.x,oy:ob2.y,fx:f[0],fy:f[1],moved:false};drawObjs();draw()}else if(inb(t[0],t[1])){var ty=$('#oType').value;op(function(){if(ty==='player')M.objs=M.objs.filter(function(o){return o.type!=='player'});var n={id:oid++,type:ty,name:'',x:t[0],y:t[1],w:1,h:1,props:{}};M.objs.push(n);selObj=n.id})}}
});
function ghostUpd(shift){
  var d=drag,x0=Math.min(d.a[0],d.b[0]),x1=Math.max(d.a[0],d.b[0]),y0=Math.min(d.a[1],d.b[1]),y1=Math.max(d.a[1],d.b[1]);d.ghost=[];
  if(d.mode==='rect'){for(var y=y0;y<=y1;y++)for(var x=x0;x<=x1;x++){if(shift&&x>x0&&x<x1&&y>y0&&y<y1)continue;if(inb(x,y))d.ghost.push([x,y,patId(x,y,x0,y0)])}}
  else lineTiles(d.a[0],d.a[1],d.b[0],d.b[1],function(x,y){if(inb(x,y))d.ghost.push([x,y,patId(x,y,d.a[0],d.a[1])])});
  draw()}
cv.addEventListener('pointermove',function(e){
  if(ptrs[e.pointerId]){var pv=ptrs[e.pointerId];ptrs[e.pointerId]={x:e.clientX,y:e.clientY};
    if(pinch&&Object.keys(ptrs).length>=2){var k=Object.keys(ptrs),a=ptrs[k[0]],b=ptrs[k[1]],nd=Math.hypot(a.x-b.x,a.y-b.y),cx=(a.x+b.x)/2,cy=(a.y+b.y)/2,r=cv.getBoundingClientRect(),nz=clamp(V.z*nd/pinch.d,.1,16),mx=cx-r.left,my=cy-r.top;
      V.px=mx-(mx-V.px)*nz/V.z+(cx-pinch.cx);V.py=my-(my-V.py)*nz/V.z+(cy-pinch.cy);V.z=nz;pinch={d:nd,cx:cx,cy:cy};draw();return}}
  var t=tp(e),f=fp(e);hover=t;
  if(!drag){draw();return}
  if(drag.mode==='pan'){V.px=drag.px+e.clientX-drag.sx;V.py=drag.py+e.clientY-drag.sy;draw()}
  else if(drag.mode==='paint'){if(t[0]!==drag.last[0]||t[1]!==drag.last[1]){lineTiles(drag.last[0],drag.last[1],t[0],t[1],function(x,y){if(tool==='pen')stampAt(x,y);else eraseAt(x,y)});drag.last=t;draw()}}
  else if(drag.mode==='rect'||drag.mode==='line'){drag.b=t;ghostUpd(e.shiftKey)}
  else if(drag.mode==='newsel'){var x0=clamp(Math.min(drag.a[0],t[0]),0,M.w-1),x1=clamp(Math.max(drag.a[0],t[0]),0,M.w-1),y0=clamp(Math.min(drag.a[1],t[1]),0,M.h-1),y1=clamp(Math.max(drag.a[1],t[1]),0,M.h-1);sel={x:x0,y:y0,w:x1-x0+1,h:y1-y0+1};draw()}
  else if(drag.mode==='move'){drag.dx=t[0]-drag.a[0];drag.dy=t[1]-drag.a[1];draw()}
  else if(drag.mode==='omove'){var o=drag.o,nx=drag.ox+(f[0]-drag.fx),ny=drag.oy+(f[1]-drag.fy);if(snapOn){nx=Math.round(nx);ny=Math.round(ny)}else{nx=Math.round(nx*M.ts)/M.ts;ny=Math.round(ny*M.ts)/M.ts}if(nx!==o.x||ny!==o.y){o.x=nx;o.y=ny;drag.moved=true;draw()}}
});
function endPtr(e){
  delete ptrs[e.pointerId];if(Object.keys(ptrs).length<2)pinch=null;
  var d=drag;drag=null;if(!d)return;cv.style.cursor=tool==='pan'?'grab':'crosshair';
  if(d.mode==='paint')commit();
  else if(d.mode==='rect'||d.mode==='line'){begin();var L=layer();d.ghost.forEach(function(p){put(L,p[0],p[1],p[2])});commit()}
  else if(d.mode==='move'){if(d.dx||d.dy){var L2=layer(),bw=sel.w,bh=sel.h;begin();if(!d.copy)for(var y=0;y<bh;y++)for(var x=0;x<bw;x++)put(L2,sel.x+x,sel.y+y,0);for(y=0;y<bh;y++)for(x=0;x<bw;x++){var id=d.buf[y*bw+x];if(id)put(L2,sel.x+d.dx+x,sel.y+d.dy+y,id)}commit();sel={x:sel.x+d.dx,y:sel.y+d.dy,w:bw,h:bh}}}
  else if(d.mode==='omove'){if(d.moved){var a=snap(),b=d.before;push({u:function(){restore(b)},r:function(){restore(a)}});drawObjs()}}
  draw();refreshBtns();
}
cv.addEventListener('pointerup',endPtr);cv.addEventListener('pointercancel',endPtr);
cv.addEventListener('pointerleave',function(){hover=null;draw()});
cv.addEventListener('pointerenter',function(){over=true});cv.addEventListener('pointerleave',function(){over=false});
cv.addEventListener('wheel',function(e){e.preventDefault();var r=cv.getBoundingClientRect(),mx=e.clientX-r.left,my=e.clientY-r.top,nz=clamp(V.z*(e.deltaY<0?1.15:1/1.15),.1,16);V.px=mx-(mx-V.px)*nz/V.z;V.py=my-(my-V.py)*nz/V.z;V.z=nz;draw()},{passive:false});
function zoomBy(k){var w=view.clientWidth/2,h=view.clientHeight/2,nz=clamp(V.z*k,.1,16);V.px=w-(w-V.px)*nz/V.z;V.py=h-(h-V.py)*nz/V.z;V.z=nz;draw()}
function refreshBtns(){$('#bUndo').disabled=hp===0;$('#bRedo').disabled=hp>=hist.length}
var _push=push;push=function(c){_push(c);refreshBtns()};
var _undo=undo,_redo=redo;
$('#bUndo').onclick=function(){undo()};$('#bRedo').onclick=function(){redo()};
$('#zIn').onclick=function(){zoomBy(1.25)};$('#zOut').onclick=function(){zoomBy(.8)};$('#zFit').onclick=fit;
$('#cGrid').onchange=function(){showGrid=this.checked;draw()};$('#cCol').onchange=function(){showCol=this.checked;draw()};$('#cDim').onchange=function(){dimOthers=this.checked;draw()};$('#cSnap').onchange=function(){snapOn=this.checked};
$('#brush').onchange=function(){brush=+this.value;draw()};
function chk(id,v){$(id).checked=v}

/* keyboard */
function typing(t){return t&&(t.tagName==='INPUT'&&t.type!=='checkbox'&&t.type!=='range'||t.tagName==='TEXTAREA'||t.tagName==='SELECT'||t.isContentEditable)}
D.addEventListener('keydown',function(e){
  if(playing){playKey(e,true);return}
  if(typing(e.target))return;
  var k=e.key,c=e.ctrlKey||e.metaKey;
  if(c){var kl=k.toLowerCase();
    if(kl==='z'){e.preventDefault();e.shiftKey?redo():undo()}else if(kl==='y'){e.preventDefault();redo()}
    else if(kl==='c'&&sel){e.preventDefault();clip={w:sel.w,h:sel.h,d:copySel()};msg('Copied '+sel.w+'×'+sel.h+' tiles. Ctrl+V to paste as a stamp.')}
    else if(kl==='x'&&sel){e.preventDefault();clip={w:sel.w,h:sel.h,d:copySel()};clearSel();msg('Cut '+sel.w+'×'+sel.h+' tiles.')}
    else if(kl==='v'&&clip){e.preventDefault();stamp={w:clip.w,h:clip.h,d:clip.d.slice()};setTool('pen');msg('Pasted selection is now your stamp. Click the map to place it.')}
    else if(kl==='a'&&(over||D.activeElement===cv)){e.preventDefault();setTool('sel');sel={x:0,y:0,w:M.w,h:M.h};draw()}
    return}
  if(e.altKey)return;
  var m={b:'pen',e:'era',f:'fill',r:'rect',l:'line',i:'pick',m:'sel',o:'obj',h:'pan'}[k.toLowerCase()];
  if(m){setTool(m);return}
  if(k===' '){if(over){space=true;e.preventDefault()}}
  else if(k==='g'||k==='G'){showGrid=!showGrid;chk('#cGrid',showGrid);draw()}
  else if(k==='c'||k==='C'){showCol=!showCol;chk('#cCol',showCol);draw()}
  else if(k==='p'||k==='P'){playtest()}
  else if(k==='+'||k==='='){zoomBy(1.25)}else if(k==='-'||k==='_'){zoomBy(.8)}else if(k==='0'){fit()}
  else if(k==='['){if(cur>0){cur--;drawLayers();draw()}}else if(k===']'){if(cur<M.layers.length-1){cur++;drawLayers();draw()}}
  else if(k==='Escape'){sel=null;draw()}
  else if(k==='Delete'||k==='Backspace'){if(tool==='obj'&&selObj){e.preventDefault();delObj(selObj)}else if(sel){e.preventDefault();clearSel()}}
});
D.addEventListener('keyup',function(e){if(playing){playKey(e,false);return}if(e.key===' ')space=false});

/* ---------- export / import ---------- */
function dl(name,blob){var a=el('a');a.href=URL.createObjectURL(blob);a.download=name;D.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)}
function fname(ext){return (M.name||'level').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')+ext}
function rows(L,zero){var r=[];for(var y=0;y<M.h;y++){var a=[];for(var x=0;x<M.w;x++){var v=L.data[y*M.w+x];a.push(zero?v-1:v)}r.push(a)}return r}
function codeOf(fmt,L,zero){var r=rows(L,zero),W=M.w,H=M.h;function j(a){return a.join(', ')}
  switch(fmt){
    case 'csv':return r.map(function(a){return a.join(',')}).join('\n');
    case 'js':return 'const level = {\n  width: '+W+', height: '+H+', tileSize: '+M.ts+',\n  data: [\n'+r.map(function(a){return '    ['+j(a)+']'}).join(',\n')+'\n  ]\n};';
    case 'json':return JSON.stringify({width:W,height:H,tileSize:M.ts,data:[].concat.apply([],r)});
    case 'py':return 'WIDTH, HEIGHT, TILE_SIZE = '+W+', '+H+', '+M.ts+'\nlevel = [\n'+r.map(function(a){return '    ['+j(a)+']'}).join(',\n')+',\n]';
    case 'gd':return 'const WIDTH = '+W+'\nconst HEIGHT = '+H+'\nconst TILE_SIZE = '+M.ts+'\n# row-major: index = y * WIDTH + x\nvar level := PackedInt32Array(['+j([].concat.apply([],r))+'])';
    case 'cs':return 'public const int Width = '+W+', Height = '+H+', TileSize = '+M.ts+';\npublic static readonly int[,] Level = new int['+H+', '+W+'] {\n'+r.map(function(a){return '    { '+j(a)+' }'}).join(',\n')+'\n};';
    case 'c':return '#define LEVEL_W '+W+'\n#define LEVEL_H '+H+'\n#define TILE_SIZE '+M.ts+'\nstatic const int level[LEVEL_H][LEVEL_W] = {\n'+r.map(function(a){return '    { '+j(a)+' }'}).join(',\n')+'\n};';
    case 'lua':return 'level = {\n  width = '+W+', height = '+H+', tileSize = '+M.ts+',\n  data = {\n'+r.map(function(a){return '    { '+j(a)+' }'}).join(',\n')+'\n  }\n}'}
}
var EXT={csv:'.csv',js:'.js',json:'.json',py:'.py',gd:'.gd',cs:'.cs',c:'.h',lua:'.lua'};
function expOut(){var L=M.layers[+$('#eLay').value]||layer();$('#eOut').value=codeOf($('#eFmt').value,L,$('#eZero').checked)}
$('#bExp').onclick=function(){var p=$('#expP');p.hidden=!p.hidden;if(!p.hidden){drawLayers();expOut();p.scrollIntoView({block:'nearest'})}};
['#eLay','#eFmt','#eZero'].forEach(function(s){$(s).onchange=expOut});
$('#eCopy').onclick=function(){var t=$('#eOut');t.select();var ok=false;try{ok=D.execCommand('copy')}catch(e){}if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t.value).then(function(){msg('Copied.')},function(){msg(ok?'Copied.':'Press Ctrl+C to copy.')});else msg(ok?'Copied.':'Press Ctrl+C to copy.')};
$('#eDl').onclick=function(){dl(fname('-'+($('#eLay').selectedOptions[0]||{textContent:'layer'}).textContent.toLowerCase().replace(/[^a-z0-9]+/g,'')+EXT[$('#eFmt').value]),new Blob([$('#eOut').value],{type:'text/plain'}))};
$('#eProj').onclick=function(){dl(fname('.skeleutils-level.json'),new Blob([JSON.stringify(project())],{type:'application/json'}));msg('Project saved. Re-open it any time with Import.')};
$('#eTmj').onclick=function(){dl(fname('.tmj'),new Blob([JSON.stringify(tiledOut(),null,1)],{type:'application/json'}));msg('Tiled map saved. Download the tileset PNG too and keep both files in the same folder (the map refers to tileset.png).')};
function tilesetCanvas(){var rows=Math.ceil(TS.count/TS.cols),c=el('canvas');c.width=TS.cols*TS.tw;c.height=rows*TS.tw;var x=c.getContext('2d');x.imageSmoothingEnabled=false;x.drawImage(TS.img,0,0,c.width,c.height,0,0,c.width,c.height);return c}
$('#eTs').onclick=function(){tilesetCanvas().toBlob(function(b){dl('tileset.png',b)})};
$('#ePng').onclick=function(){var c=el('canvas');c.width=M.w*M.ts;c.height=M.h*M.ts;var x=c.getContext('2d');x.imageSmoothingEnabled=false;x.fillStyle=M.bg;x.fillRect(0,0,c.width,c.height);
  var save=M.w;M.layers.forEach(function(L){if(!L.vis)return;x.globalAlpha=L.op;paintLayer(x,L,M.ts,0,0,0,M.w,0,M.h)});x.globalAlpha=1;c.toBlob(function(b){dl(fname('.png'),b)})};
$('#fImp').onchange=function(){var f=this.files[0];this.value='';if(!f)return;var fr=new FileReader();fr.onload=function(){try{var o=JSON.parse(fr.result);op(function(){if(o.format==='skeleutils-level')loadProject(o);else if(o.type==='map'&&o.layers)fromTiled(o);else throw new Error('Unrecognised file. Use a SkeleUtils project (.json) or a Tiled JSON map (.tmj/.json).');sel=null});fit();msg('Imported "'+M.name+'" ('+M.w+'×'+M.h+').')}catch(err){msg('Import failed: '+err.message)}};fr.readAsText(f)};

/* ---------- playtest ---------- */
var pt=null;
function playtest(){
  if(playing)return;
  playing=true;var ov=el('div',{class:'lv-play'});view.appendChild(ov);
  ov.innerHTML='<canvas></canvas><div class="lv-phud"></div><button type="button" class="ed-btn lv-pexit">✕ Exit (Esc)</button><div class="lv-pad"><button type="button" data-k="left">◀</button><button type="button" data-k="right">▶</button><button type="button" data-k="jump" class="j">▲</button></div>';
  var pc=$('canvas',ov),c=pc.getContext('2d'),hud=$('.lv-phud',ov),W=M.w,H=M.h,ts=M.ts;
  var cf=new Uint8Array(W*H);M.layers.forEach(function(L){if(!L.col)return;for(var i=0;i<W*H;i++)cf[i]|=fl(L.data[i])});
  function F(x,y){if(x<0||x>=W)return 1;if(y<0||y>=H)return 0;return cf[y*W+x]}
  var keys={left:0,right:0,up:0,down:0,jump:0},jp=false,coins=[],enemies=[],springs=[],goals=[],cps=[],doors=[],total=0,got=0,deaths=0,t0=performance.now(),won=false,spawn={x:1,y:1},raf=0,last=0,inv=0,cam={x:0,y:0},tpx=32;
  var dun=M.mode==='dungeon',pl={x:0,y:0,w:.7,h:dun?.7:.9,vx:0,vy:0,on:false,dir:1,coy:0,buf:0,climb:false};
  function setup(){
    coins=[];enemies=[];springs=[];goals=[];cps=[];doors=[];var sp=null;
    M.objs.forEach(function(o){var t=o.type;
      if(t==='player')sp=o;else if(t==='coin')coins.push({x:o.x+.5,y:o.y+.5,got:false});
      else if(t==='enemy')enemies.push({x:o.x+.15,y:o.y+.15,w:.7,h:.7,vx:-2.2,vy:0,on:false,dead:false,dx:Math.random()<.5?1:0,dy:0});
      else if(t==='spring')springs.push({x:o.x,y:o.y+.5,w:o.w,h:.5,t:0});else if(t==='goal')goals.push({x:o.x,y:o.y,w:o.w,h:o.h});
      else if(t==='checkpoint')cps.push({x:o.x,y:o.y,w:o.w,h:o.h,on:false});else if(t==='door')doors.push(o)});
    total=coins.length;got=0;spawn=sp?{x:sp.x+(1-pl.w)/2,y:sp.y+(dun?(1-pl.h)/2:1-pl.h)}:{x:1,y:1};respawn();won=false;deaths=0;t0=performance.now()}
  function respawn(){pl.x=spawn.x;pl.y=spawn.y;pl.vx=pl.vy=0;pl.climb=false;inv=.6}
  function ov2(a,b){return a.x<b.x+b.w&&a.x+a.w>b.x&&a.y<b.y+b.h&&a.y+a.h>b.y}
  function tilesIn(b,fn,ins){ins=ins||0;var x0=Math.floor(b.x+ins),x1=Math.floor(b.x+b.w-ins-1e-6),y0=Math.floor(b.y+ins),y1=Math.floor(b.y+b.h-ins-1e-6);for(var y=y0;y<=y1;y++)for(var x=x0;x<=x1;x++)if(fn(x,y,F(x,y)))return true;return false}
  function move(b,dt,down){
    var hit=false;b.x+=b.vx*dt;
    for(var y=Math.floor(b.y);y<=Math.floor(b.y+b.h-1e-6);y++)for(var x=Math.floor(b.x);x<=Math.floor(b.x+b.w-1e-6);x++){if(F(x,y)&1){hit=true;if(b.vx>0)b.x=x-b.w-1e-4;else if(b.vx<0)b.x=x+1+1e-4;b.vx=b.vx>0||b.vx<0?0:0}}
    var pb=b.y+b.h;b.y+=b.vy*dt;b.on=false;
    for(y=Math.floor(b.y);y<=Math.floor(b.y+b.h-1e-6);y++)for(x=Math.floor(b.x);x<=Math.floor(b.x+b.w-1e-6);x++){var f=F(x,y);
      if(f&1){if(b.vy>0){b.y=y-b.h-1e-4;b.on=true;b.vy=0}else if(b.vy<0){b.y=y+1+1e-4;b.vy=0}}
      else if((f&4)&&b.vy>=0&&pb<=y+.02&&!down){b.y=y-b.h-1e-4;b.on=true;b.vy=0}}
    return hit}
  function die(){deaths++;respawn()}
  function update(dt){
    if(won)return;
    if(dun)return updateDun(dt);
    var ax=keys.right-keys.left,wet=tilesIn({x:pl.x,y:pl.y+pl.h*.5,w:pl.w,h:.2},function(x,y,f){return f&16}),lad=tilesIn({x:pl.x+pl.w*.25,y:pl.y,w:pl.w*.5,h:pl.h},function(x,y,f){return f&8});
    var tgt=ax*(wet?4:7),acc=pl.on?70:40;pl.vx+=clamp(tgt-pl.vx,-acc*dt,acc*dt);if(ax)pl.dir=ax;
    var jumpEdge=keys.jump&&!jp;jp=!!keys.jump;
    if(lad&&(keys.up||keys.down))pl.climb=true;if(!lad)pl.climb=false;
    if(pl.climb){pl.vy=(keys.down-keys.up)*4.5;if(jumpEdge){pl.climb=false;pl.vy=-13}}
    else{pl.vy=Math.min(pl.vy+(wet?16:55)*dt,wet?5:22)}
    pl.coy=pl.on?.1:pl.coy-dt;pl.buf=jumpEdge?.12:pl.buf-dt;
    if(wet&&jumpEdge){pl.vy=-6.5;pl.buf=0}
    else if(pl.buf>0&&pl.coy>0&&!pl.climb){pl.vy=-16.5;pl.buf=0;pl.coy=0;pl.on=false}
    if(!keys.jump&&pl.vy<-5&&!pl.climb)pl.vy+=80*dt;
    move(pl,dt,keys.down);
    if(pl.y>H+2)die();
    if(inv>0)inv-=dt;
    else if(tilesIn(pl,function(x,y,f){return f&2},.18))die();
    coins.forEach(function(k){if(!k.got&&ov2(pl,{x:k.x-.3,y:k.y-.3,w:.6,h:.6})){k.got=true;got++}});
    cps.forEach(function(k){if(ov2(pl,k)){k.on=true;spawn={x:k.x+(1-pl.w)/2,y:k.y+1-pl.h}}});
    springs.forEach(function(k){if(ov2(pl,k)&&pl.vy>=0){pl.vy=-25;k.t=.2}if(k.t>0)k.t-=dt});
    goals.forEach(function(k){if(ov2(pl,k))won=true});
    enemies.forEach(function(en){if(en.dead)return;
      var dirx=en.vx>=0?1:-1;en.vy=Math.min(en.vy+55*dt,22);var sp=2.2*dirx;en.vx=sp;var hit=move(en,dt,false);
      if(hit){en.vx=-sp}else if(en.on){var fx=Math.floor(en.x+(dirx>0?en.w+.05:-.05)),fy=Math.floor(en.y+en.h+.1);if(!(F(fx,fy)&5)){en.vx=-sp;en.x+=-dirx*.06}}
      if(en.vx===0)en.vx=-sp;
      if(inv<=0&&ov2(pl,en)){if(pl.vy>0&&pl.y+pl.h-en.y<.55){en.dead=true;pl.vy=-11}else die()}});
  }
  var dark=true;
  function dirPick(en){var d=[[1,0],[-1,0],[0,1],[0,-1]][Math.floor(Math.random()*4)];en.dx=d[0];en.dy=d[1]}
  function updateDun(dt){
    var ax=keys.right-keys.left,ay=keys.down-keys.up,wet=tilesIn({x:pl.x,y:pl.y,w:pl.w,h:pl.h},function(x,y,f){return f&16}),sp=wet?3:5.5,len=Math.hypot(ax,ay)||1;
    pl.vx=ax/len*sp;pl.vy=ay/len*sp;if(ax)pl.dir=ax;move(pl,dt,true);if(inv>0)inv-=dt;else if(tilesIn(pl,function(x,y,f){return f&2},.18))die();
    coins.forEach(function(k){if(!k.got&&ov2(pl,{x:k.x-.3,y:k.y-.3,w:.6,h:.6})){k.got=true;got++}});
    cps.forEach(function(k){if(ov2(pl,k)){k.on=true;spawn={x:k.x+(1-pl.w)/2,y:k.y+(1-pl.h)/2}}});
    goals.forEach(function(k){if(ov2(pl,k))won=true});
    enemies.forEach(function(en){if(en.dead)return;if(!en.dx&&!en.dy)dirPick(en);var hadY=en.dy;en.vx=en.dx*2;en.vy=en.dy*2;var hx=move(en,dt,true);
      if(hx||(hadY&&en.vy===0)||Math.random()<.006)dirPick(en);
      if(inv<=0&&ov2(pl,en))die()})}
  function render(){
    var w=view.clientWidth,h=view.clientHeight,dp=window.devicePixelRatio||1;if(pc.width!==Math.round(w*dp)||pc.height!==Math.round(h*dp)){pc.width=Math.round(w*dp);pc.height=Math.round(h*dp)}
    c.setTransform(dp,0,0,dp,0,0);c.imageSmoothingEnabled=false;tpx=Math.max(14,Math.round(h/13));var vw=w/tpx,vh=h/tpx;
    var tx=pl.x+pl.w/2-vw/2,ty=pl.y+pl.h/2-vh/2;tx=W<=vw?(W-vw)/2:clamp(tx,0,W-vw);ty=H<=vh?(H-vh)/2:clamp(ty,0,H-vh);cam.x+=(tx-cam.x)*.2;cam.y+=(ty-cam.y)*.2;
    var ox=-cam.x*tpx,oy=-cam.y*tpx;c.fillStyle=M.bg;c.fillRect(0,0,w,h);
    var x0=Math.max(0,Math.floor(cam.x)),x1=Math.min(W,Math.ceil(cam.x+vw)+1),y0=Math.max(0,Math.floor(cam.y)),y1=Math.min(H,Math.ceil(cam.y+vh)+1);
    function ent(){
      goals.forEach(function(k){var X=ox+k.x*tpx,Y=oy+k.y*tpx;c.fillStyle='#6b4e2a';c.fillRect(X+tpx*.2,Y,tpx*.1,tpx*k.h);c.fillStyle=won?'#facc15':'#22c55e';c.beginPath();c.moveTo(X+tpx*.3,Y+tpx*.1);c.lineTo(X+tpx*.9,Y+tpx*.35);c.lineTo(X+tpx*.3,Y+tpx*.6);c.fill()});
      cps.forEach(function(k){var X=ox+k.x*tpx,Y=oy+k.y*tpx;c.fillStyle='#6b4e2a';c.fillRect(X+tpx*.2,Y+tpx*.1,tpx*.1,tpx*.9);c.fillStyle=k.on?'#facc15':'#a78bfa';c.fillRect(X+tpx*.3,Y+tpx*.1,tpx*.5,tpx*.35)});
      doors.forEach(function(o){c.fillStyle='#8a5a1e';c.fillRect(ox+o.x*tpx+tpx*.15,oy+o.y*tpx+tpx*.05,tpx*.7*o.w,tpx*.95*o.h);c.fillStyle='#ffd23f';c.fillRect(ox+(o.x+o.w)*tpx-tpx*.35,oy+(o.y+o.h/2)*tpx,tpx*.1,tpx*.1)});
      springs.forEach(function(k){var X=ox+k.x*tpx,Y=oy+(k.y-.5)*tpx,sq=k.t>0?.45:.8;c.fillStyle='#9aa3ad';c.fillRect(X+tpx*.15,Y+tpx*(1-.25),tpx*.7*k.w,tpx*.25);c.fillStyle='#fb923c';c.fillRect(X+tpx*.1,Y+tpx*(1-.25-sq*.5),tpx*.8*k.w,tpx*sq*.5)});
      var tm=performance.now()/1000;coins.forEach(function(k){if(k.got)return;var bob=Math.sin(tm*4+k.x)*.06,sc=Math.abs(Math.cos(tm*3+k.x));c.fillStyle='#facc15';c.beginPath();c.ellipse(ox+k.x*tpx,oy+(k.y+bob)*tpx,tpx*.26*(.3+.7*sc),tpx*.26,0,0,7);c.fill();c.strokeStyle='#b7900a';c.lineWidth=2;c.stroke()});
      enemies.forEach(function(en){if(en.dead)return;var X=ox+en.x*tpx,Y=oy+en.y*tpx;c.fillStyle='#ef4444';c.beginPath();c.roundRect?c.roundRect(X,Y,en.w*tpx,en.h*tpx,tpx*.2):c.rect(X,Y,en.w*tpx,en.h*tpx);c.fill();c.fillStyle='#fff';c.fillRect(X+en.w*tpx*.2,Y+en.h*tpx*.25,tpx*.18,tpx*.22);c.fillRect(X+en.w*tpx*.6,Y+en.h*tpx*.25,tpx*.18,tpx*.22);c.fillStyle='#111';c.fillRect(X+en.w*tpx*(en.vx>0?.32:.2),Y+en.h*tpx*.33,tpx*.08,tpx*.12);c.fillRect(X+en.w*tpx*(en.vx>0?.72:.6),Y+en.h*tpx*.33,tpx*.08,tpx*.12)});
      if(inv>0&&Math.floor(inv*20)%2)return;
      var X=ox+pl.x*tpx,Y=oy+pl.y*tpx,pw=pl.w*tpx,ph=pl.h*tpx;c.fillStyle='#38bdf8';c.beginPath();c.roundRect?c.roundRect(X,Y,pw,ph,tpx*.18):c.rect(X,Y,pw,ph);c.fill();c.fillStyle='#fff';var ex=pl.dir>0?.5:.12;c.fillRect(X+pw*ex,Y+ph*.2,pw*.22,ph*.2);c.fillRect(X+pw*(ex+.26),Y+ph*.2,pw*.22,ph*.2);c.fillStyle='#111';var px=pl.dir>0?.64:.12;c.fillRect(X+pw*px,Y+ph*.26,pw*.1,ph*.1);c.fillRect(X+pw*(px+.26),Y+ph*.26,pw*.1,ph*.1)}
    M.layers.forEach(function(L,i){if(!L.vis)return;c.globalAlpha=L.op;paintLayer(c,L,tpx,ox,oy,x0,x1,y0,y1);c.globalAlpha=1;
      if(i===lastColLayer())ent()});
    if(lastColLayer()<0)ent();
    if(dun&&dark){var pxs=ox+(pl.x+pl.w/2)*tpx,pys=oy+(pl.y+pl.h/2)*tpx,gr=c.createRadialGradient(pxs,pys,tpx*2.5,pxs,pys,tpx*7.5);gr.addColorStop(0,'rgba(0,0,0,0)');gr.addColorStop(1,'rgba(4,5,10,.93)');c.fillStyle=gr;c.fillRect(0,0,w,h)}
    var secs=((performance.now()-t0)/1000).toFixed(1);hud.textContent='● '+got+'/'+total+'   ☠ '+deaths+'   ⏱ '+secs+'s'+(won?'   ★ LEVEL COMPLETE – press R to play again':dun?'   (L = torchlight)':'')
  }
  function lastColLayer(){var r=-1;M.layers.forEach(function(L,i){if(L.col)r=i});return r}
  function loop(ts2){if(!playing)return;var dt=Math.min(.05,(ts2-last)/1000||0);last=ts2;var n=2;for(var i=0;i<n;i++)update(dt/n);render();raf=requestAnimationFrame(loop)}
  pt={key:function(e,dn){var k=e.key,v=dn?1:0,u=true;
      if(k==='ArrowLeft'||k==='a'||k==='A')keys.left=v;else if(k==='ArrowRight'||k==='d'||k==='D')keys.right=v;
      else if(k==='ArrowUp'||k==='w'||k==='W'){keys.up=v;keys.jump=v}else if(k==='ArrowDown'||k==='s'||k==='S')keys.down=v;
      else if(k===' '||k==='z'||k==='Z'||k==='x'||k==='X')keys.jump=v;
      else if((k==='l'||k==='L')&&dn)dark=!dark;else if((k==='r'||k==='R')&&dn)setup();else if(k==='Escape'&&dn)stop();else u=false;
      if(u)e.preventDefault()},
    stop:function(){cancelAnimationFrame(raf);playing=false;ov.remove();pt=null;draw()}};
  function stop(){pt.stop()}
  $('.lv-pexit',ov).onclick=stop;
  [].forEach.call(ov.querySelectorAll('.lv-pad button'),function(b){var k=b.getAttribute('data-k');b.addEventListener('pointerdown',function(e){e.preventDefault();keys[k]=1;if(k==='jump')keys.up=0});b.addEventListener('pointerup',function(){keys[k]=0});b.addEventListener('pointerleave',function(){keys[k]=0});b.addEventListener('contextmenu',function(e){e.preventDefault()})});
  setup();cam.x=pl.x-5;cam.y=pl.y-6;raf=requestAnimationFrame(loop);view.scrollIntoView({block:'nearest'});
}
function playKey(e,dn){if(pt)pt.key(e,dn)}
$('#bPlay').onclick=playtest;

/* ---------- init ---------- */
var loaded=false;try{var sv=localStorage.getItem(LS);if(sv){loadProject(JSON.parse(sv));loaded=true}}catch(e){loaded=false}
if(!loaded)sample();
setTool('pen');
if(window.ResizeObserver)new ResizeObserver(function(){if(!playing)resize()}).observe(view);window.addEventListener('resize',function(){if(!playing)resize()});
resize();refresh();fit();
msg(loaded?'Restored your last session from this browser.':'Sample level loaded – press ▶ Playtest, or start drawing.');
})();
