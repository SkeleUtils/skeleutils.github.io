# How-to guides hub. Guides themselves are registered with GU(...) in tut_guides*.py (see more_tutorials.py).
_gh = "<p class='note'>%s</p>" % TUT_NOTE["guides"]
_gh += "<p><b>%d free how-to guides</b> for the tools on this site: short, step by step, with the common problems and how to fix them. No sign-up, no watermark.</p>" % len(GUIDE_T)
_gh += "<form onsubmit='return false' style='margin:12px 0'><input id='gq' type='search' placeholder='Search the guides' aria-label='Search the guides' style='width:100%;max-width:420px;padding:10px;font-size:16px'></form>"
for _tr in TRACKS:
    _it = [t for t in GUIDE_T if t["track"] == _tr]
    if _it: _gh += "<section class='gsec'><h2>%s</h2><div class='tcards'>%s</div></section>" % (esc(_tr), "".join(_card(t) for t in _it))
_gh += ad() + "<h2>More</h2><div class='links'><a href='%s/all-tools/'>All free tools</a><a href='%s/game-tutorials/'>Game dev tutorials</a><a href='%s/glossary/'>Glossary</a></div>" % (PREFIX, PREFIX, PREFIX)
_gh += """<script>(function(){var q=document.getElementById('gq');if(!q)return;q.addEventListener('input',function(){var v=q.value.toLowerCase().trim();document.querySelectorAll('.gsec').forEach(function(s){var any=false;s.querySelectorAll('.tcard').forEach(function(c){var m=!v||c.textContent.toLowerCase().indexOf(v)>-1;c.style.display=m?'':'none';if(m)any=true});s.style.display=any?'':'none'})})})();</script>"""
dpage("/guides/", "How-To Guides – Merge PDFs, Compress Images, Trim Video, Make QR Codes", "How-To Guides",
      "Free step-by-step guides for PDFs, images, video, QR codes, developer tools and game design maths, using private tools that run in your browser.", _gh,
      faq=[("Are these guides free?", "Yes. All guides and the tools they use are free, with no sign-up and no watermark."),
           ("Are my files uploaded when I follow a guide?", "No. The tools run in your browser, so files stay on your device."),
           ("Do the guides work on a phone?", "Most do. Video and screen recording features depend on what your phone's browser supports.")])
