# QR, PDF and gaming tools. Loaded by generate.py (shares its namespace). Everything runs client-side.
import shutil
ASSET = PREFIX + "/assets"

def _ld(faq):
    if not faq: return ""
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}) + "</script>"

def _rel(lst):
    return "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in lst)

def fld(id_, label, typ="number", default="", opts=None, ph="", extra=""):
    st = 'style="display:flex;flex-direction:column;gap:4px;flex:1 1 150px"'
    if opts:
        o = "".join('<option value="%s"%s>%s</option>' % (esc(v), " selected" if str(v) == str(default) else "", esc(t)) for v, t in opts)
        return '<label %s>%s<select id="%s" data-f %s>%s</select></label>' % (st, esc(label), id_, extra, o)
    if typ == "textarea":
        return '<label %s>%s<textarea id="%s" data-f rows="3" placeholder="%s" style="font:inherit;padding:10px;border:1px solid var(--bd);border-radius:8px;background:var(--bg);color:var(--fg)">%s</textarea></label>' % (st, esc(label), id_, esc(ph), esc(default))
    stp = ' step="any"' if typ == "number" else ""
    return '<label %s>%s<input id="%s" data-f type="%s" value="%s" placeholder="%s"%s %s></label>' % (st, esc(label), id_, typ, esc(default), esc(ph), stp, extra)

def tool_shell(path, title, h1, intro, inner, script, extra="", faq=None, rel="", head=""):
    body = ("<h1>%s</h1><p>%s</p>" % (esc(h1), esc(intro)) + inner + ad() + extra +
            "".join("<h3>%s</h3><p>%s</p>" % (esc(q), esc(a)) for q, a in (faq or [])) +
            ('<h2>More tools</h2><div class="links">%s</div>' % rel if rel else "") + script)
    write(path, page(title, intro, path, body, extra_head=head, ld=_ld(faq))); urls.append(path)

BTN = 'style="padding:10px 16px;border-radius:8px;border:1px solid var(--acc);background:var(--acc);color:#fff;font:inherit;cursor:pointer"'
PRIVACY_FAQ = ("Are my files uploaded anywhere?", "No. Everything runs inside your browser, so your files never leave your device.")

# =====================================================================  QR TOOLS
QR_SPECS = [
 ("qr-code-generator", "QR Code Generator", "Free QR Code Generator – No Sign-up, Never Expires", "Create a QR code for any text or link. Static codes: free forever, no tracking, no expiry.",
  [fld("t", "Text or URL", "textarea", "", ph="https://example.com")], "return (v.t||'').trim()"),
 ("url-qr-code-generator", "URL QR Code Generator", "URL QR Code Generator – Link to QR Code (Free)", "Turn any website link into a QR code you can download as PNG or SVG.",
  [fld("t", "Website link", "text", "", ph="example.com")], "var u=(v.t||'').trim();if(u&&!/^[a-z][a-z0-9+.-]*:/i.test(u))u='https://'+u;return u"),
 ("text-qr-code-generator", "Text QR Code Generator", "Text to QR Code Generator – Free & Private", "Convert any text or message into a QR code.",
  [fld("t", "Your text", "textarea", "", ph="Type anything")], "return (v.t||'')"),
 ("wifi-qr-code-generator", "WiFi QR Code Generator", "WiFi QR Code Generator – Share Your WiFi Password", "Guests scan the code to join your WiFi without typing the password. Nothing is sent to any server.",
  [fld("ssid", "Network name (SSID)", "text"), fld("pw", "Password", "text"), fld("sec", "Security", opts=[("WPA", "WPA/WPA2/WPA3"), ("WEP", "WEP"), ("nopass", "No password")], default="WPA"), fld("hid", "Hidden network", opts=[("0", "No"), ("1", "Yes")], default="0")],
  r"""function e(s){return s.replace(/([\\;,:"])/g,'\\$1')}if(!v.ssid)return '';return 'WIFI:T:'+v.sec+';S:'+e(v.ssid)+';'+(v.sec==='nopass'?'':'P:'+e(v.pw||'')+';')+(v.hid==='1'?'H:true;':'')+';'"""),
 ("email-qr-code-generator", "Email QR Code Generator", "Email QR Code Generator – Pre-filled Message", "Scanning opens a new email with the address, subject and message already filled in.",
  [fld("to", "Email address", "email"), fld("sub", "Subject", "text"), fld("body", "Message", "textarea")],
  "if(!v.to)return '';var p=[];if(v.sub)p.push('subject='+encodeURIComponent(v.sub));if(v.body)p.push('body='+encodeURIComponent(v.body));return 'mailto:'+v.to+(p.length?'?'+p.join('&'):'')"),
 ("phone-number-qr-code-generator", "Phone Number QR Code Generator", "Phone Number QR Code Generator", "Scanning the code offers to call your number.",
  [fld("ph", "Phone number (with country code)", "tel", "", ph="+20 100 000 0000")], "return v.ph?'tel:'+v.ph.replace(/[^+\\d]/g,''):''"),
 ("sms-qr-code-generator", "SMS QR Code Generator", "SMS QR Code Generator – Pre-written Text Message", "Scanning opens a text message with your number and message ready to send.",
  [fld("ph", "Phone number", "tel"), fld("sm", "Message", "textarea")], "return v.ph?'SMSTO:'+v.ph.replace(/[^+\\d]/g,'')+':'+(v.sm||''):''"),
 ("whatsapp-qr-code-generator", "WhatsApp QR Code Generator", "WhatsApp QR Code Generator – Chat Link", "Scanning opens a WhatsApp chat with your number, with an optional first message.",
  [fld("ph", "WhatsApp number (with country code)", "tel", "", ph="201000000000"), fld("wm", "First message (optional)", "text")],
  "var n=(v.ph||'').replace(/\\D/g,'');return n?'https://wa.me/'+n+(v.wm?'?text='+encodeURIComponent(v.wm):''):''"),
 ("vcard-qr-code-generator", "vCard QR Code Generator", "vCard QR Code Generator – Digital Business Card", "Scanning adds your contact details straight into the phone's address book.",
  [fld("fn", "First name", "text"), fld("ln", "Last name", "text"), fld("org", "Company", "text"), fld("ph", "Phone", "tel"), fld("em", "Email", "email"), fld("url", "Website", "text")],
  "if(!v.fn&&!v.ln)return '';return ['BEGIN:VCARD','VERSION:3.0','N:'+(v.ln||'')+';'+(v.fn||'')+';;;','FN:'+((v.fn||'')+' '+(v.ln||'')).trim(),v.org?'ORG:'+v.org:'',v.ph?'TEL:'+v.ph:'',v.em?'EMAIL:'+v.em:'',v.url?'URL:'+v.url:'','END:VCARD'].filter(Boolean).join('\\n')"),
]
QR_LINKS = [(s[1], "/%s/" % s[0]) for s in QR_SPECS] + [("QR Code Scanner (from image)", "/qr-code-scanner/")]
QR_REL = _rel(QR_LINKS)
QR_TPL = r"""<script src="__A__/qrcode.js"></script><script>(function(){
var $=function(i){return document.getElementById(i)};
function build(v){__BUILD__}
var cv=$('cv'),ec=$('ec'),sz=$('sz'),fg=$('fg'),bg=$('bg'),qm=$('qmsg'),last=null;
function vals(){var o={};document.querySelectorAll('[data-f]').forEach(function(e){o[e.id]=e.value});return o}
function make(){var s;try{s=build(vals())}catch(e){s=''}
 if(!s){cv.style.display='none';qm.textContent='Fill in the fields to generate your QR code.';last=null;return}
 var q;try{qrcode.stringToBytes=qrcode.stringToBytesFuncs['UTF-8'];q=qrcode(0,ec.value);q.addData(s);q.make()}catch(e){cv.style.display='none';qm.textContent='Too much data for one QR code. Shorten it or lower the error correction.';last=null;return}
 var n=q.getModuleCount(),m=4,size=parseInt(sz.value,10),cell=size/(n+2*m);cv.width=cv.height=size;var x=cv.getContext('2d');x.fillStyle=bg.value;x.fillRect(0,0,size,size);x.fillStyle=fg.value;
 var svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 '+(n+2*m)+' '+(n+2*m)+'" width="'+size+'" height="'+size+'" shape-rendering="crispEdges"><rect width="100%" height="100%" fill="'+bg.value+'"/><path fill="'+fg.value+'" d="'];
 for(var r=0;r<n;r++)for(var c=0;c<n;c++)if(q.isDark(r,c)){x.fillRect(Math.round((m+c)*cell),Math.round((m+r)*cell),Math.ceil(cell),Math.ceil(cell));svg.push('M'+(m+c)+' '+(m+r)+'h1v1h-1z')}
 svg.push('"/></svg>');last=svg.join('');cv.style.display='block';qm.textContent=''}
$('dpng').onclick=function(){if(!last)return;cv.toBlob(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='qrcode.png';a.click()})};
$('dsvg').onclick=function(){if(!last)return;var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([last],{type:'image/svg+xml'}));a.download='qrcode.svg';a.click()};
document.querySelectorAll('[data-f],#ec,#sz,#fg,#bg').forEach(function(e){e.addEventListener('input',make)});make()})();</script>"""
QR_FAQ = [("Is this QR code generator really free?", "Yes. There are no limits, no sign-up and no watermark. The codes are static, so they never expire and nothing is tracked."),
          ("Can I download the QR code?", "Yes, as a PNG image or as an SVG vector file that prints sharply at any size."),
          ("What error correction level should I pick?", "M (15%) suits most uses. Choose Q or H if the code will be printed on something that may get scuffed or if you add a logo."),
          PRIVACY_FAQ]
for slug_, name, title, intro, fields, build in QR_SPECS:
    inner = ('<div class="box"><div class="row">%s</div></div>' % "".join(fields) +
             '<div class="box"><div class="row"><label>Size <select id="sz"><option value="256">256 px</option><option value="512" selected>512 px</option><option value="1024">1024 px</option></select></label>'
             '<label>Error correction <select id="ec"><option value="L">L (7%)</option><option value="M" selected>M (15%)</option><option value="Q">Q (25%)</option><option value="H">H (30%)</option></select></label>'
             '<label>Color <input id="fg" type="color" value="#000000" style="padding:2px;min-width:50px;flex:0 0 50px"></label><label>Background <input id="bg" type="color" value="#ffffff" style="padding:2px;min-width:50px;flex:0 0 50px"></label></div>'
             '<p id="qmsg" style="color:var(--mut)"></p><canvas id="cv" style="max-width:100%;height:auto;border:1px solid var(--bd);border-radius:8px;display:none"></canvas>'
             '<p><button id="dpng" type="button" __B__>Download PNG</button> <button id="dsvg" type="button" __B__>Download SVG</button></p></div>').replace('__B__', BTN)
    tool_shell("/%s/" % slug_, title, name, intro, inner, QR_TPL.replace("__A__", ASSET).replace("__BUILD__", build),
               extra="<h2>How to make a %s</h2><ol><li>Fill in the fields above.</li><li>Your QR code appears instantly.</li><li>Download it as PNG or SVG and print or share it.</li></ol><p>Tip: keep strong contrast (dark code on a light background) and test-scan with your phone before printing.</p>" % esc(name.replace(" Generator", "")),
               faq=QR_FAQ, rel=QR_REL)
tool_shell("/qr-code-scanner/", "QR Code Scanner – Read a QR Code from an Image", "QR Code Scanner (from image)", "Upload or drop a screenshot or photo of a QR code and read what is inside. Private: nothing is uploaded.",
           '<div class="box"><input id="sf" type="file" accept="image/*"><div id="sres" style="margin-top:12px"></div></div>',
           '<script src="%s/jsQR.js"></script><script>(function(){var f=document.getElementById("sf"),r=document.getElementById("sres");function show(file){var u=URL.createObjectURL(file),im=new Image();im.onload=function(){var c=document.createElement("canvas");c.width=im.naturalWidth;c.height=im.naturalHeight;var x=c.getContext("2d");x.drawImage(im,0,0);var d=x.getImageData(0,0,c.width,c.height);var code=jsQR(d.data,d.width,d.height,{inversionAttempts:"attemptBoth"});r.textContent="";if(!code){r.textContent="No QR code found. Try a sharper, closer image.";return}var p=document.createElement("pre");p.style.whiteSpace="pre-wrap";p.style.wordBreak="break-all";p.textContent=code.data;r.appendChild(p);if(/^https?:\\/\\//i.test(code.data)){var a=document.createElement("a");a.href=code.data;a.rel="noopener noreferrer nofollow";a.textContent="Open link (check it looks safe first)";r.appendChild(a)}};im.onerror=function(){r.textContent="Could not read that image."};im.src=u}f.onchange=function(){if(f.files[0])show(f.files[0])};document.body.addEventListener("dragover",function(e){e.preventDefault()});document.body.addEventListener("drop",function(e){e.preventDefault();if(e.dataTransfer.files[0])show(e.dataTransfer.files[0])})})();</script>' % ASSET,
           faq=[("Can it scan with the camera?", "This version reads images and screenshots. For live scanning, your phone's built-in camera app already reads QR codes."), PRIVACY_FAQ], rel=QR_REL)
write("/qr-tools/", page("Free QR Code Tools – Generator & Scanner", "Create QR codes for links, WiFi, email, phone and more, or scan one from an image.", "/qr-tools/",
      "<h1>QR Code Tools</h1><p>All free, no sign-up, nothing uploaded.</p>" + ad() + '<div class="links">%s</div>' % QR_REL)); urls.append("/qr-tools/")
for t_, p_ in QR_LINKS[:6]: popular.append((t_, p_))

# =====================================================================  PDF TOOLS
PDF_PRE = r"""var $=function(i){return document.getElementById(i)},out=$('pout');
function link(bytes,name,type){var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([bytes],{type:type||'application/pdf'}));a.download=name;a.textContent='Download '+name;var d=document.createElement('div');d.className='box';d.appendChild(a);out.appendChild(d)}
function busy(t){out.innerHTML='<div class="box">'+t+'</div>'}
function fail(e){out.innerHTML='<div class="box">Sorry, this file could not be processed ('+((e&&e.message)||e)+'). It may be encrypted or damaged.</div>'}
function ranges(str,total){str=(str||'').trim().toLowerCase();var set=[];if(!str||str==='all'){for(var i=0;i<total;i++)set.push(i);return set}
str.split(',').forEach(function(p){p=p.trim();var m=p.match(/^(\d*)\s*-\s*(\d*)$/),a,b;if(m&&(m[1]||m[2])){a=m[1]?+m[1]:1;b=m[2]?+m[2]:total}else if(/^\d+$/.test(p)){a=b=+p}else return;if(a>b){var t=a;a=b;b=t}for(var i=a;i<=b;i++)if(i>=1&&i<=total&&set.indexOf(i-1)<0)set.push(i-1)});return set.sort(function(a,b){return a-b})}
function load(f){return f.arrayBuffer().then(function(b){return PDFLib.PDFDocument.load(b,{ignoreEncryption:true})})}"""
LIST_JS = r"""var files=[],ul=$('flist');
function draw(){ul.innerHTML='';files.forEach(function(f,i){var li=document.createElement('li');li.textContent=f.name+' ';[['↑',-1],['↓',1],['✕',0]].forEach(function(b){var bt=document.createElement('button');bt.textContent=b[0];bt.type='button';bt.style.margin='0 2px';bt.onclick=function(){if(b[1]===0)files.splice(i,1);else{var j=i+b[1];if(j<0||j>=files.length)return;var t=files[i];files[i]=files[j];files[j]=t}draw()};li.appendChild(bt)});ul.appendChild(li)})}
$('fi').onchange=function(){files=files.concat(Array.prototype.slice.call(this.files));this.value='';draw()};"""
ONE_JS = "var file=null;$('fi').onchange=function(){file=this.files[0];};"
NEEDFILE = "if(!file){out.innerHTML='<div class=\"box\">Choose a PDF first.</div>';return}"
PDF_JS = {
 "merge": LIST_JS + r"""$('go').onclick=async function(){if(files.length<2){out.innerHTML='<div class="box">Add at least two PDF files.</div>';return}busy('Merging…');try{var o=await PDFLib.PDFDocument.create();for(var f of files){var s=await load(f);var pg=await o.copyPages(s,s.getPageIndices());pg.forEach(function(p){o.addPage(p)})}out.innerHTML='';link(await o.save(),'merged.pdf')}catch(e){fail(e)}};""",
 "split": ONE_JS + r"""$('go').onclick=async function(){""" + NEEDFILE + r"""busy('Working…');try{var s=await load(file),n=s.getPageCount(),idx=ranges($('rg').value,n);if(!idx.length){out.innerHTML='<div class="box">No valid pages. This file has '+n+' pages.</div>';return}out.innerHTML='';
if($('mode').value==='each'){for(var i of idx){var o=await PDFLib.PDFDocument.create();var r=await o.copyPages(s,[i]);o.addPage(r[0]);link(await o.save(),'page-'+(i+1)+'.pdf')}}else{var o2=await PDFLib.PDFDocument.create();(await o2.copyPages(s,idx)).forEach(function(p){o2.addPage(p)});link(await o2.save(),'extracted-pages.pdf')}}catch(e){fail(e)}};""",
 "delete": ONE_JS + r"""$('go').onclick=async function(){""" + NEEDFILE + r"""busy('Working…');try{var s=await load(file),n=s.getPageCount(),rm=ranges($('rg').value,n);if(!$('rg').value.trim()||!rm.length){out.innerHTML='<div class="box">Enter pages to delete, e.g. 2,4-6. This file has '+n+' pages.</div>';return}var keep=[];for(var i=0;i<n;i++)if(rm.indexOf(i)<0)keep.push(i);if(!keep.length){out.innerHTML='<div class="box">You cannot delete every page.</div>';return}var o=await PDFLib.PDFDocument.create();(await o.copyPages(s,keep)).forEach(function(p){o.addPage(p)});out.innerHTML='';link(await o.save(),'pages-removed.pdf')}catch(e){fail(e)}};""",
 "rotate": ONE_JS + r"""$('go').onclick=async function(){""" + NEEDFILE + r"""busy('Working…');try{var s=await load(file),n=s.getPageCount(),idx=ranges($('rg').value,n),a=parseInt($('ang').value,10),pgs=s.getPages();idx.forEach(function(i){pgs[i].setRotation(PDFLib.degrees((pgs[i].getRotation().angle+a)%360))});out.innerHTML='';link(await s.save(),'rotated.pdf')}catch(e){fail(e)}};""",
 "numbers": ONE_JS + r"""$('go').onclick=async function(){""" + NEEDFILE + r"""busy('Working…');try{var s=await load(file),font=await s.embedFont(PDFLib.StandardFonts.Helvetica),pgs=s.getPages(),n=pgs.length,al=$('al').value,fm=$('fm').value;pgs.forEach(function(p,i){var t=fm==='of'?'Page '+(i+1)+' of '+n:String(i+1),sz=10,w=font.widthOfTextAtSize(t,sz),W=p.getWidth(),x=al==='left'?36:al==='right'?W-36-w:(W-w)/2;p.drawText(t,{x:x,y:22,size:sz,font:font})});out.innerHTML='';link(await s.save(),'numbered.pdf')}catch(e){fail(e)}};""",
 "img2pdf": LIST_JS + r"""function toPng(f){return new Promise(function(ok,no){var u=URL.createObjectURL(f),im=new Image();im.onload=function(){var c=document.createElement('canvas');c.width=im.naturalWidth;c.height=im.naturalHeight;c.getContext('2d').drawImage(im,0,0);c.toBlob(function(b){b.arrayBuffer().then(ok)},'image/png')};im.onerror=no;im.src=u})}
$('go').onclick=async function(){if(!files.length){out.innerHTML='<div class="box">Add at least one image.</div>';return}busy('Building PDF…');try{var o=await PDFLib.PDFDocument.create(),fit=$('ps').value==='fit';for(var f of files){var buf=await f.arrayBuffer(),img;try{img=f.type==='image/jpeg'?await o.embedJpg(buf):f.type==='image/png'?await o.embedPng(buf):await o.embedPng(await toPng(f))}catch(e){img=await o.embedPng(await toPng(f))}
var pg;if(fit){pg=o.addPage([img.width,img.height]);pg.drawImage(img,{x:0,y:0,width:img.width,height:img.height})}else{var W=595.28,H=841.89,m=24,sc=Math.min((W-2*m)/img.width,(H-2*m)/img.height),w=img.width*sc,h=img.height*sc;pg=o.addPage([W,H]);pg.drawImage(img,{x:(W-w)/2,y:(H-h)/2,width:w,height:h})}}out.innerHTML='';link(await o.save(),'images.pdf')}catch(e){fail(e)}};""",
}
PDF_RANGE = fld("rg", "Pages (e.g. 1-3,5,8-)", "text", "", ph="all pages")
def pdf_inner(kind, opts=""):
    if kind in ("merge", "img2pdf"):
        accept = "application/pdf" if kind == "merge" else "image/*"
        pick = '<p><input id="fi" type="file" accept="%s" multiple> <span style="color:var(--mut)">Add files in the order you want; use the arrows to reorder.</span></p><ol id="flist"></ol>' % accept
    else:
        pick = '<p><input id="fi" type="file" accept="application/pdf"></p>'
    return ('<div class="box">%s<div class="row">%s</div><p><button id="go" type="button" %s>Go</button></p></div><div id="pout"></div>' % (pick, opts, BTN))
def pdf_script(kind):
    return '<script src="%s/pdf-lib.min.js"></script><script>(function(){%s\n%s})();</script>' % (ASSET, PDF_PRE, PDF_JS[kind])
PDF_FAQ = [PRIVACY_FAQ, ("Is there a file size or page limit?", "No fixed limit. Very large files depend on your device's memory because processing happens locally."),
           ("Does it work with password-protected PDFs?", "Files that need a password to open can't be processed. Remove the password first.")]
PDFLINKS = [("Merge PDF", "/merge-pdf/"), ("Split PDF", "/split-pdf/"), ("Delete PDF Pages", "/delete-pdf-pages/"), ("Rotate PDF", "/rotate-pdf/"),
            ("Add Page Numbers to PDF", "/add-page-numbers-to-pdf/"), ("JPG to PDF", "/jpg-to-pdf/"), ("PNG to PDF", "/png-to-pdf/"), ("Images to PDF", "/images-to-pdf/"),
            ("PDF to JPG", "/pdf-to-jpg/"), ("PDF to PNG", "/pdf-to-png/"), ("PDF to Text", "/pdf-to-text/")]
PDF_REL = _rel(PDFLINKS)
def pdf_page(slug_, kind, title, h1, intro, opts="", extra=""):
    tool_shell("/%s/" % slug_, title, h1, intro, pdf_inner(kind, opts), pdf_script(kind), extra=extra, faq=PDF_FAQ, rel=PDF_REL)
pdf_page("merge-pdf", "merge", "Merge PDF Files – Combine PDFs Free, No Upload", "Merge PDF", "Combine several PDF files into one document, in the order you choose. Private: files never leave your device.",
         extra="<h2>How to merge PDFs</h2><ol><li>Add your PDF files.</li><li>Reorder with the arrows.</li><li>Click Go and download the merged PDF.</li></ol>")
pdf_page("split-pdf", "split", "Split PDF – Extract Pages from a PDF Free", "Split PDF", "Extract chosen pages into a new PDF, or save every page as its own file. Private: nothing is uploaded.",
         opts=PDF_RANGE + fld("mode", "Output", opts=[("one", "One PDF with these pages"), ("each", "A separate PDF per page")], default="one"),
         extra="<h2>How to split a PDF</h2><p>Enter pages like <code>1-3,5,8-</code> (a dash with no end means 'to the last page'). Leave it empty to use all pages.</p>")
pdf_page("delete-pdf-pages", "delete", "Delete Pages from a PDF – Remove PDF Pages Free", "Delete PDF Pages", "Remove unwanted pages from a PDF. Private: nothing is uploaded.",
         opts=PDF_RANGE.replace('placeholder="all pages"', 'placeholder="e.g. 2,4-6"'))
pdf_page("rotate-pdf", "rotate", "Rotate PDF Pages – Turn PDF Sideways or Upside Down", "Rotate PDF", "Rotate all or selected pages of a PDF by 90°, 180° or 270° and save the result.",
         opts=PDF_RANGE + fld("ang", "Rotate", opts=[("90", "90° clockwise"), ("180", "180°"), ("270", "90° counter-clockwise")], default="90"))
pdf_page("add-page-numbers-to-pdf", "numbers", "Add Page Numbers to PDF Free Online", "Add Page Numbers to PDF", "Stamp page numbers on every page of a PDF. Private: nothing is uploaded.",
         opts=fld("al", "Position", opts=[("center", "Bottom center"), ("left", "Bottom left"), ("right", "Bottom right")], default="center") + fld("fm", "Format", opts=[("n", "1, 2, 3"), ("of", "Page 1 of N")], default="n"))
for sl_, nm in (("jpg-to-pdf", "JPG"), ("png-to-pdf", "PNG"), ("images-to-pdf", "Images")):
    pdf_page(sl_, "img2pdf", "%s to PDF Converter – Free, No Upload" % nm, "%s to PDF" % nm, "Turn %s files into one PDF, one image per page. Private: nothing is uploaded." % ("images" if nm == "Images" else nm),
             opts=fld("ps", "Page size", opts=[("fit", "Same as image"), ("a4", "A4 (fit & center)")], default="a4"))
# --- pdf.js based tools (module script)
PDFJS_TPL = r"""<script type="module">import * as P from "__A__/pdfjs.js";P.GlobalWorkerOptions.workerSrc="__A__/pdfjs.worker.js";(function(){__PRE__
var file=null;$('fi').onchange=function(){file=this.files[0]};
$('go').onclick=async function(){__NEED__busy('Working…');try{var doc=await P.getDocument({data:await file.arrayBuffer()}).promise,n=doc.numPages,idx=ranges($('rg').value,n);out.innerHTML='';__BODY__}catch(e){fail(e)}};})();</script>"""
IMG_BODY = r"""var sc=parseFloat($('sc').value);for(var k=0;k<idx.length;k++){var pg=await doc.getPage(idx[k]+1),vp=pg.getViewport({scale:sc}),c=document.createElement('canvas');c.width=Math.ceil(vp.width);c.height=Math.ceil(vp.height);var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);await pg.render({canvasContext:x,viewport:vp}).promise;
var b=await new Promise(function(ok){c.toBlob(ok,'__MIME__',0.92)});link(b,'page-'+(idx[k]+1)+'.__EXT__','__MIME__')}"""
TXT_BODY = r"""var all=[];for(var k=0;k<idx.length;k++){var pg=await doc.getPage(idx[k]+1),tc=await pg.getTextContent(),t='';tc.items.forEach(function(it){t+=it.str+(it.hasEOL?'\n':' ')});all.push(t.trim())}var txt=all.join('\n\n--- page break ---\n\n');var ta=document.createElement('textarea');ta.value=txt;ta.rows=14;ta.style.cssText='width:100%;font:13px monospace;padding:8px;border:1px solid var(--bd);border-radius:8px;background:var(--bg);color:var(--fg)';out.appendChild(ta);if(!txt.replace(/[\s-]|page break/g,'').length){var m=document.createElement('p');m.textContent='No text found. This PDF may be a scan (images of text), which needs OCR.';out.appendChild(m)}link(new TextEncoder().encode(txt),'text.txt','text/plain')"""
def pdfjs_page(slug_, title, h1, intro, body, opts):
    scr = PDFJS_TPL.replace("__A__", ASSET).replace("__PRE__", PDF_PRE).replace("__NEED__", NEEDFILE).replace("__BODY__", body)
    tool_shell("/%s/" % slug_, title, h1, intro, pdf_inner("one", opts), scr, faq=PDF_FAQ, rel=PDF_REL)
SCALE = fld("sc", "Quality", opts=[("1", "Standard"), ("1.5", "High"), ("2.5", "Very high")], default="1.5")
pdfjs_page("pdf-to-jpg", "PDF to JPG Converter – Free, No Upload", "PDF to JPG", "Save each page of a PDF as a JPG image. Private: nothing is uploaded.", IMG_BODY.replace("__MIME__", "image/jpeg").replace("__EXT__", "jpg"), PDF_RANGE + SCALE)
pdfjs_page("pdf-to-png", "PDF to PNG Converter – Free, No Upload", "PDF to PNG", "Save each page of a PDF as a PNG image. Private: nothing is uploaded.", IMG_BODY.replace("__MIME__", "image/png").replace("__EXT__", "png"), PDF_RANGE + SCALE)
pdfjs_page("pdf-to-text", "PDF to Text Converter – Extract Text from PDF Free", "PDF to Text", "Extract the text from a PDF and copy or download it. Private: nothing is uploaded.", TXT_BODY, PDF_RANGE)
write("/pdf-tools/", page("Free PDF Tools – Merge, Split, Convert", "Merge, split, rotate and convert PDFs privately in your browser.", "/pdf-tools/",
      "<h1>PDF Tools</h1><p>All free, no sign-up, and your files never leave your device.</p>" + ad() + '<div class="links">%s</div>' % PDF_REL)); urls.append("/pdf-tools/")
for t_, p_ in PDFLINKS[:6]: popular.append((t_, p_))

# =====================================================================  GAMING TOOLS
GAMES = {"cs2": ("CS2", 0.022), "valorant": ("Valorant", 0.07), "apex": ("Apex Legends", 0.022),
         "ow2": ("Overwatch 2", 0.0066), "cod": ("Call of Duty", 0.0066), "quake": ("Quake Champions", 0.022)}
SAMPLE = {"cs2": [0.5, 0.8, 1, 1.2, 1.5, 2, 2.5, 3], "valorant": [0.2, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6, 0.8], "apex": [1, 1.5, 2, 2.5, 3, 4, 5],
          "ow2": [3, 4, 5, 6, 8, 10, 12], "cod": [3, 4, 5, 6, 8, 10], "quake": [1, 1.5, 2, 2.5, 3]}
CALC_TPL = r"""<script>(function(){var $=function(i){return document.getElementById(i)};
function f(x){if(!isFinite(x))return'—';var a=Math.abs(x);if(a===0)return'0';var d=a>=100?1:a>=10?2:a>=1?3:5;return Number(x.toFixed(d)).toLocaleString('en-US',{maximumFractionDigits:d})}
function V(){var o={};document.querySelectorAll('[data-f]').forEach(function(e){o[e.id]=e.type==='number'?parseFloat(e.value):e.value});return o}
__EXTRA__
function compute(v){__COMPUTE__}
var o=$('o');function go(){var v=V();try{o.innerHTML=compute(v)}catch(e){o.textContent=''}}
document.querySelectorAll('[data-f]').forEach(function(e){e.addEventListener('input',go);e.addEventListener('change',go)});go()})();</script>"""
def calc_page(slug_, title, h1, intro, fields, compute, extra_js="", extra="", faq=None, rel=""):
    inner = '<div class="box"><div class="row">%s</div><div id="o" style="margin-top:12px"></div></div>' % "".join(fields)
    tool_shell("/%s/" % slug_, title, h1, intro, inner, CALC_TPL.replace("__EXTRA__", extra_js).replace("__COMPUTE__", compute), extra=extra, faq=faq, rel=rel)

GAMING_LINKS = []
for sk, (sn, sy) in GAMES.items():
    for tk, (tn, ty) in GAMES.items():
        if sk != tk: GAMING_LINKS.append(("%s to %s Sensitivity" % (sn, tn), "/%s-to-%s-sensitivity/" % (sk, tk)))
GAMING_LINKS += [("Mouse Sensitivity Converter (all games)", "/mouse-sensitivity-converter/"), ("cm/360 Calculator", "/cm-per-360-calculator/"), ("eDPI Calculator", "/edpi-calculator/"),
    ("FPS to ms Calculator", "/fps-to-ms-calculator/"), ("ms to FPS Calculator", "/ms-to-fps-calculator/"), ("PPI Calculator", "/ppi-calculator/"), ("Aspect Ratio Calculator", "/aspect-ratio-calculator/"),
    ("Game Download Time Calculator", "/game-download-time-calculator/"), ("Minecraft Nether Coordinates Calculator", "/minecraft-nether-coordinates-calculator/"),
    ("Minecraft Stacks Calculator", "/minecraft-stacks-calculator/"), ("Dice Roller", "/dice-roller/"), ("Coin Flip", "/coin-flip/")]
G_REL = _rel(GAMING_LINKS)
SENS_FAQ_NOTE = "Equivalent hip-fire sensitivity at default FOV. Scoped/ADS sensitivity and field-of-view settings differ per game, so fine-tune in the practice range."
for sk, (sn, sy) in GAMES.items():
    for tk, (tn, ty) in GAMES.items():
        if sk == tk: continue
        ratio = sy / ty
        rows = "".join("<tr><td>%s</td><td>%s</td></tr>" % (fmt(s), fmt(s * ratio)) for s in SAMPLE[sk])
        compute = ("var ys=%r,yt=%r;var cm=360*2.54/(v.sens*ys*v.dpi);var ts=360*2.54/(cm*v.dpi2*yt);"
                   "return '<div class=\"res\">'+f(ts)+' <small>%s sensitivity</small></div><p>cm/360: <b>'+f(cm)+' cm</b> ('+f(cm/2.54)+' in per 360°) · eDPI: '+f(v.sens*v.dpi)+' → '+f(ts*v.dpi2)+'</p>'" % (sy, ty, tn))
        faq = [("How do I convert %s sensitivity to %s?" % (sn, tn), "Multiply your %s sensitivity by %s when both games use the same mouse DPI. The calculator also handles different DPI values." % (sn, fmt(ratio))),
               ("Is it exact?", SENS_FAQ_NOTE)]
        calc_page("%s-to-%s-sensitivity" % (sk, tk), "%s to %s Sensitivity Converter (Same cm/360)" % (sn, tn),
                  "%s to %s Sensitivity Converter" % (sn, tn), "Convert your %s mouse sensitivity to %s so your aim feels identical. 1 %s sens = %s %s sens." % (sn, tn, sn, fmt(ratio), tn),
                  [fld("sens", "%s sensitivity" % sn, "number", SAMPLE[sk][2]), fld("dpi", "%s mouse DPI" % sn, "number", 800), fld("dpi2", "%s mouse DPI" % tn, "number", 800)], compute,
                  extra="<h2>%s to %s chart (same DPI)</h2><table><tr><th>%s</th><th>%s</th></tr>%s</table><p>%s</p>" % (esc(sn), esc(tn), esc(sn), esc(tn), rows, SENS_FAQ_NOTE), faq=faq, rel=G_REL)
GJSON = json.dumps({k: [v[0], v[1]] for k, v in GAMES.items()})
gopts = [(k, v[0]) for k, v in GAMES.items()]
calc_page("mouse-sensitivity-converter", "Mouse Sensitivity Converter – CS2, Valorant, Apex, Overwatch, CoD", "Mouse Sensitivity Converter",
          "Convert mouse sensitivity between CS2, Valorant, Apex Legends, Overwatch 2, Call of Duty and Quake while keeping the same cm/360.",
          [fld("g1", "From game", opts=gopts, default="valorant"), fld("sens", "Sensitivity", "number", 0.35), fld("dpi", "DPI", "number", 800), fld("g2", "To game", opts=gopts, default="cs2"), fld("dpi2", "Target DPI", "number", 800)],
          "var a=G[v.g1],b=G[v.g2];var cm=360*2.54/(v.sens*a[1]*v.dpi),ts=360*2.54/(cm*v.dpi2*b[1]);return '<div class=\"res\">'+f(ts)+' <small>'+b[0]+' sensitivity</small></div><p>cm/360: <b>'+f(cm)+' cm</b> ('+f(cm/2.54)+' in) · eDPI: '+f(v.sens*v.dpi)+' → '+f(ts*v.dpi2)+'</p>'",
          extra_js="var G=%s;" % GJSON, extra="<p>%s</p>" % SENS_FAQ_NOTE, rel=G_REL)
calc_page("cm-per-360-calculator", "cm/360 Calculator – How Far Does Your Mouse Travel per Turn?", "cm/360 Calculator",
          "Find your cm/360 for any game, or the sensitivity you need to hit a target cm/360.",
          [fld("g", "Game", opts=gopts, default="valorant"), fld("sens", "Sensitivity", "number", 0.35), fld("dpi", "DPI", "number", 800), fld("want", "Target cm/360 (optional)", "number", 30)],
          "var y=G[v.g][1],cm=360*2.54/(v.sens*y*v.dpi),h='<div class=\"res\">'+f(cm)+' <small>cm per 360°</small></div><p>'+f(cm/2.54)+' inches per 360° · eDPI '+f(v.sens*v.dpi)+'</p>';if(v.want>0)h+='<p>For '+f(v.want)+' cm/360 at '+f(v.dpi)+' DPI use sensitivity <b>'+f(360*2.54/(v.want*v.dpi*y))+'</b> in '+G[v.g][0]+'.</p>';return h",
          extra_js="var G=%s;" % GJSON, extra="<p>Most FPS players use between 25 cm and 50 cm per 360°; lower numbers mean faster turning.</p>", rel=G_REL)
calc_page("edpi-calculator", "eDPI Calculator – Effective DPI for Gaming", "eDPI Calculator", "Multiply your mouse DPI by in-game sensitivity to get your eDPI, the number pro players use to compare sensitivity.",
          [fld("dpi", "Mouse DPI", "number", 800), fld("sens", "In-game sensitivity", "number", 0.4)],
          "var e=v.dpi*v.sens;return '<div class=\"res\">'+f(e)+' <small>eDPI</small></div><p>Within one game, a lower eDPI is a slower, more precise aim.</p>'",
          extra="<p>eDPI can only be compared between players of the same game, because each game scales sensitivity differently. Use the sensitivity converter for cross-game comparisons.</p>", rel=G_REL)
FPS_ROWS = [30, 60, 75, 90, 120, 144, 165, 240, 360]
calc_page("fps-to-ms-calculator", "FPS to ms Calculator – Frame Time", "FPS to ms Calculator", "Convert frames per second to frame time in milliseconds.",
          [fld("n", "Frames per second", "number", 144)], "return '<div class=\"res\">'+f(1000/v.n)+' <small>ms per frame</small></div>'",
          extra="<h2>Common refresh rates</h2><table><tr><th>FPS</th><th>Frame time</th></tr>%s</table>" % "".join("<tr><td>%d</td><td>%s ms</td></tr>" % (n, fmt(1000 / n)) for n in FPS_ROWS), rel=G_REL)
calc_page("ms-to-fps-calculator", "ms to FPS Calculator – Frame Time to Frame Rate", "ms to FPS Calculator", "Convert frame time in milliseconds to frames per second.",
          [fld("n", "Frame time (ms)", "number", 6.94)], "return '<div class=\"res\">'+f(1000/v.n)+' <small>FPS</small></div>'",
          extra="<h2>Common frame times</h2><table><tr><th>Frame time</th><th>FPS</th></tr>%s</table>" % "".join("<tr><td>%s ms</td><td>%s</td></tr>" % (fmt(m), fmt(1000 / m)) for m in (33.33, 16.67, 8.33, 6.94, 4.17, 2.78)), rel=G_REL)
calc_page("ppi-calculator", "PPI Calculator – Monitor Pixel Density", "PPI Calculator", "Work out the pixel density (pixels per inch), dot pitch and physical size of any monitor or screen.",
          [fld("w", "Width (px)", "number", 2560), fld("h", "Height (px)", "number", 1440), fld("d", "Diagonal (inches)", "number", 27)],
          "var dg=Math.sqrt(v.w*v.w+v.h*v.h),p=dg/v.d,wi=v.d*v.w/dg,hi=v.d*v.h/dg;return '<div class=\"res\">'+f(p)+' <small>PPI</small></div><p>Dot pitch '+f(25.4/p)+' mm · size '+f(wi)+' × '+f(hi)+' in ('+f(wi*2.54)+' × '+f(hi*2.54)+' cm)</p>'",
          extra="<p>Around 110 PPI looks fine for desktop use; 140+ PPI looks very sharp. 27-inch 1440p is about 109 PPI, 27-inch 4K is about 163 PPI.</p>", rel=G_REL)
calc_page("aspect-ratio-calculator", "Aspect Ratio Calculator – Resize & Find Ratio", "Aspect Ratio Calculator", "Find the simplified aspect ratio of a resolution and calculate the matching height for any new width.",
          [fld("w", "Width", "number", 1920), fld("h", "Height", "number", 1080), fld("nw", "New width", "number", 1280)],
          "function g(a,b){return b?g(b,a%b):a}var d=g(Math.round(v.w),Math.round(v.h));return '<div class=\"res\">'+Math.round(v.w)/d+':'+Math.round(v.h)/d+'</div><p>New size: <b>'+f(v.nw)+' × '+f(v.nw*v.h/v.w)+'</b></p>'",
          extra="<p>Common ratios: 16:9 (1920×1080, 2560×1440, 3840×2160), 16:10 (1920×1200), 21:9 ultrawide (3440×1440), 4:3 (1024×768).</p>", rel=G_REL)
calc_page("game-download-time-calculator", "Game Download Time Calculator – How Long to Download?", "Game Download Time Calculator", "Estimate how long a game download or update will take from its size and your internet speed.",
          [fld("s", "File size", "number", 100), fld("su", "Size unit", opts=[("1", "MB"), ("1000", "GB"), ("1000000", "TB")], default="1000"), fld("sp", "Internet speed", "number", 100), fld("spu", "Speed unit", opts=[("0.125", "Mbps (megabits/s)"), ("1", "MB/s (megabytes/s)"), ("125", "Gbps")], default="0.125")],
          "var sec=(v.s*v.su)/(v.sp*v.spu);if(!isFinite(sec))return '';var h=Math.floor(sec/3600),m=Math.floor(sec%3600/60),s=Math.round(sec%60);return '<div class=\"res\">'+(h?h+' h ':'')+m+' min '+s+' s</div><p>Real speeds are usually 10–20% lower than your plan because of overhead and server limits.</p>'",
          extra="<p>Internet plans are sold in megabits per second (Mbps); download sizes are in megabytes. Divide Mbps by 8 to get MB/s.</p>", rel=G_REL)
calc_page("minecraft-nether-coordinates-calculator", "Minecraft Nether Coordinates Calculator – Overworld ↔ Nether", "Minecraft Nether Coordinates Calculator", "Convert Overworld coordinates to Nether coordinates (÷8) and back (×8) to build portals that link correctly.",
          [fld("ox", "Overworld X", "number", 800), fld("oz", "Overworld Z", "number", -400), fld("nx", "Nether X", "number", 100), fld("nz", "Nether Z", "number", -50)],
          "return '<p>Overworld → Nether: <b>X '+Math.floor(v.ox/8)+', Z '+Math.floor(v.oz/8)+'</b></p><p>Nether → Overworld: <b>X '+v.nx*8+', Z '+v.nz*8+'</b></p>'",
          extra="<p>One block in the Nether equals eight blocks in the Overworld horizontally. The Y (height) coordinate does not change. Build the portal as close as you can to the converted coordinates.</p>", rel=G_REL)
calc_page("minecraft-stacks-calculator", "Minecraft Stacks Calculator – Items to Stacks, Chests & Shulker Boxes", "Minecraft Stacks Calculator", "Convert an item count into stacks, chests and shulker boxes.",
          [fld("n", "Number of items", "number", 1000), fld("ss", "Stack size", opts=[("64", "64 (most items)"), ("16", "16 (ender pearls, signs…)"), ("1", "1 (tools, armor)")], default="64")],
          "var st=Math.floor(v.n/v.ss),r=v.n%v.ss,slots=Math.ceil(v.n/v.ss);return '<div class=\"res\">'+st+' <small>stacks + '+r+' items</small></div><p>Uses '+slots+' inventory slots = '+f(slots/27)+' single chests / shulker boxes, or '+f(slots/54)+' double chests.</p>'",
          extra="<p>A shulker box and a single chest hold 27 slots; a double chest holds 54.</p>", rel=G_REL)
# dice + coin (interactive, no inputs)
DICE_JS = r"""<script>(function(){var $=function(i){return document.getElementById(i)};function r(n){var a=new Uint32Array(1);var lim=Math.floor(4294967296/n)*n;do{crypto.getRandomValues(a)}while(a[0]>=lim);return a[0]%n+1}
$('roll').onclick=function(){var c=Math.max(1,Math.min(100,parseInt($('c').value,10)||1)),s=parseInt($('s').value,10),m=parseInt($('m').value,10)||0,t=[],sum=0;for(var i=0;i<c;i++){var x=r(s);t.push(x);sum+=x}$('o').innerHTML='<div class="res">'+(sum+m)+'</div><p>'+t.join(' + ')+(m?' '+(m>0?'+ ':'− ')+Math.abs(m):'')+'</p>'}})();</script>"""
tool_shell("/dice-roller/", "Dice Roller – Roll d4, d6, d8, d10, d12, d20 Online", "Dice Roller", "Roll any number of dice for D&D, board games and tabletop RPGs.",
           '<div class="box"><div class="row">%s%s%s<button id="roll" type="button" %s>Roll</button></div><div id="o" style="margin-top:12px"></div></div>' % (
               fld("c", "Number of dice", "number", 2), fld("s", "Sides", opts=[(n, "d%d" % n) for n in (4, 6, 8, 10, 12, 20, 100)], default=20), fld("m", "Modifier", "number", 0), BTN), DICE_JS,
           extra="<p>Rolls use your browser's cryptographic random generator, so results are fair and unbiased.</p>", rel=G_REL)
COIN_JS = r"""<script>(function(){var a=new Uint8Array(1),h=0,t=0,$=function(i){return document.getElementById(i)};$('flip').onclick=function(){crypto.getRandomValues(a);var heads=(a[0]&1)===1;heads?h++:t++;$('o').innerHTML='<div class="res">'+(heads?'Heads':'Tails')+'</div><p>Heads '+h+' · Tails '+t+'</p>'}})();</script>"""
tool_shell("/coin-flip/", "Coin Flip – Heads or Tails Online", "Coin Flip", "Flip a fair virtual coin.", '<div class="box"><button id="flip" type="button" %s>Flip the coin</button><div id="o" style="margin-top:12px"></div></div>' % BTN, COIN_JS, rel=G_REL)
write("/gaming-tools/", page("Gaming Tools & Calculators – Sensitivity, FPS, PPI, Minecraft", "Mouse sensitivity converters, FPS and PPI calculators, Minecraft tools and more.", "/gaming-tools/",
      "<h1>Gaming Tools & Calculators</h1><p>Free tools for PC gamers.</p>" + ad() + '<div class="links">%s</div>' % G_REL)); urls.append("/gaming-tools/")
for t_, p_ in GAMING_LINKS[:8] + GAMING_LINKS[-12:]: popular.append((t_, p_))

# ---- assets
shutil.copytree(os.path.join(ROOT, "vendor"), os.path.join(OUT, "assets"))
# pdf.js ESM files are served as .js for correct MIME types on static hosts
os.rename(os.path.join(OUT, "assets", "pdf.min.mjs"), os.path.join(OUT, "assets", "pdfjs.js"))
os.rename(os.path.join(OUT, "assets", "pdf.worker.min.mjs"), os.path.join(OUT, "assets", "pdfjs.worker.js"))
CATS_EXTRA += '<a href="%s/qr-tools/">QR tools</a><a href="%s/pdf-tools/">PDF tools</a><a href="%s/gaming-tools/">Gaming tools</a>' % (PREFIX, PREFIX, PREFIX)
