# Godot and Unity tutorial series. Loaded by generate.py after more_gamedev.py.
# Content lives in tut_godot.py and tut_unity.py (loaded below); this file renders pages, hubs and the Unity vs Godot guide.
import re as _tre
GODOT_T = []; UNITY_T = []; RENPY_T = []; FNF_T = []; GUIDE_T = []; CODENAME_T = []; HK_T = []; SILK_T = []; MC_T = []
TUT_NOTE = {"godot": "Written for <b>Godot 4</b> (GDScript). Engine details change between releases, so keep the <a href='https://docs.godotengine.org/' rel='noopener nofollow'>official docs</a> open for the exact version you use.",
            "unity": "Written for <b>Unity 6</b> (6000.x, C#) with the Input System package. Menu names move between versions, so keep the <a href='https://docs.unity3d.com/' rel='noopener nofollow'>official manual</a> open for the exact version you use."}
ENG = {"godot": ("Godot", "/godot-tutorials/", GODOT_T), "unity": ("Unity", "/unity-tutorials/", UNITY_T), "renpy": ("Ren'Py", "/renpy-tutorials/", RENPY_T), "fnf": ("FNF V-Slice (Base Game)", "/fnf-modding/", FNF_T), "codename": ("Codename Engine", "/codename-engine/", CODENAME_T), "hk": ("Hollow Knight", "/hollow-knight-modding/", HK_T), "mc": ("Minecraft", "/minecraft-modding/", MC_T), "silksong": ("Hollow Knight: Silksong", "/silksong-modding/", SILK_T), "guides": ("How-to guides", "/guides/", GUIDE_T)}
TUT_NOTE["guides"] = "Every tool linked in this guide runs in your browser. Your files are processed on your device and are not uploaded."
TUT_NOTE["fnf"] = "Written for <b>Friday Night Funkin' V-Slice</b>, the <b>base game</b> (the 0.3 and later versions, built on Polymod). The game updates often, so keep the <a href='https://funkincrew.github.io/funkin-modding-docs/' rel='noopener nofollow'>official modding docs</a> open and match your <code>api_version</code> to the version you run. This site is not affiliated with the Funkin' Crew."

TUT_NOTE["renpy"] = "Written for <b>Ren'Py 8</b> (Python 3). Ren'Py is free and open source and runs on Windows, Mac, Linux, Android and the web. Keep the <a href='https://www.renpy.org/doc/html/' rel='noopener nofollow'>official documentation</a> open for the exact version you use."
ENG_LABEL = {"godot": "Godot 4 · GDScript", "unity": "Unity 6 · C#", "renpy": "Ren'Py 8 · Python"}
ENG_LANG = {"godot": "GDScript", "unity": "C#", "renpy": "Ren'Py"}
ENG_LABEL["fnf"] = "FNF V-Slice (Base Game) · JSON and HScript"; ENG_LANG["fnf"] = "JSON"
TUT_NOTE["codename"] = "Written for <b>Codename Engine</b>, a community Friday Night Funkin' engine with its own XML data and HScript-style scripting (not the V-Slice base game). The engine changes, so keep the <a href='https://codename-engine.com/' rel='noopener nofollow'>official Codename Engine site and wiki</a> open. This site is not affiliated with the Codename Engine team."
ENG_LABEL["codename"] = "Codename Engine · XML and HScript"; ENG_LANG["codename"] = "XML"
TUT_NOTE["hk"] = "Written for <b>Hollow Knight</b> on PC (Steam, GOG or Humble), modded through the community <b>Modding API</b> in C#. Console versions cannot be modded this way. Mod tools change, so keep the <a href='https://prashantmohta.github.io/ModdingDocs/' rel='noopener nofollow'>Hollow Knight Modding Docs</a> open. This site is not affiliated with Team Cherry."
TUT_NOTE["silksong"] = "Written for <b>Hollow Knight: Silksong</b> on PC, modded with <b>BepInEx</b> plugins in C#. Silksong is a new game and its modding tools change often, so expect small differences and check the community docs and each tool's page. This site is not affiliated with Team Cherry."
TUT_NOTE["mc"] = "Written for <b>Minecraft: Java Edition</b>. Minecraft changes a lot between versions (file formats, folder names and mod APIs), so every page says what to check. Keep the <a href='https://minecraft.wiki/' rel='noopener nofollow'>Minecraft Wiki</a> and the <a href='https://docs.fabricmc.net/' rel='noopener nofollow'>Fabric</a> or <a href='https://docs.neoforged.net/' rel='noopener nofollow'>NeoForge</a> docs open for your exact version. This site is not affiliated with Mojang or Microsoft."
ENG_LABEL["mc"] = "Minecraft · data packs, resource packs, mods"; ENG_LANG["mc"] = "JSON"
ENG_LABEL["hk"] = "Hollow Knight · C# Modding API"; ENG_LANG["hk"] = "C#"
ENG_LABEL["silksong"] = "Silksong · C# BepInEx"; ENG_LANG["silksong"] = "C#"
ENG_LABEL["guides"] = "How-to guide"; ENG_LANG["guides"] = "text"
TRACKS = ["Start here", "Data packs", "Resource packs", "Mod development", "Server plugins", "Reference", "Migration", "Release and share", "Story and characters", "Choices and systems", "Custom content", "Port from Psych Engine", "Scripting", "PDF tools", "Image tools", "Video and audio", "Developer tools", "QR codes and security", "Game design maths", "Game art and audio", "Build a 2D platformer", "Core systems", "Game mechanics", "Visual novels", "Visual effects and feel", "3D", "Fix and optimise", "Polish and ship", "Your level editor in the engine"]

def _inl(s):
    s = esc(s)
    s = _tre.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = _tre.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    s = _tre.sub(r"\[([^\]]+)\]\((/[^)\s]*)\)", lambda m: '<a href="%s%s">%s</a>' % (PREFIX, m.group(2), m.group(1)), s)
    s = _tre.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" rel="noopener nofollow">\1</a>', s)
    return s
def md(t):
    out = []
    for blk in _tre.split(r"\n\s*\n", t.strip()):
        ls = [l for l in blk.split("\n") if l.strip()]
        if ls and all(l.lstrip().startswith("- ") for l in ls): out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % _inl(l.lstrip()[2:]) for l in ls))
        elif ls and all(_tre.match(r"\d+\. ", l.lstrip()) for l in ls): out.append("<ol>%s</ol>" % "".join("<li>%s</li>" % _inl(_tre.sub(r"^\d+\. ", "", l.lstrip())) for l in ls))
        elif ls and ls[0].startswith("> "): out.append("<p class='tip'>%s</p>" % _inl(" ".join(l[2:] if l.startswith("> ") else l for l in ls)))
        else: out.append("<p>%s</p>" % _inl(" ".join(ls)))
    return "".join(out)
def code(c, lang="", name=""):
    return ("<div class='code'><div class='code-h'><span>%s</span><button type='button' class='cp' data-cp>Copy</button></div><pre><code>%s</code></pre></div>"
            % (esc(name or lang), esc(c.strip("\n"))))

def _T(eng, slug, title, track, level, mins, summary, learn, steps, fix=None, faq=None, done=None):
    lst = ENG[eng][2]
    lst.append(dict(eng=eng, slug=slug, title=title, track=track, level=level, mins=mins, summary=summary, learn=learn, steps=steps, fix=fix or [], faq=faq or [], done=done or ""))
def G(*a, **k): _T("godot", *a, **k)
def U(*a, **k): _T("unity", *a, **k)
def R(*a, **k): _T("renpy", *a, **k)
def FN(*a, **k): _T("fnf", *a, **k)
def CN(*a, **k): _T("codename", *a, **k)
def HK(*a, **k): _T("hk", *a, **k)
def MC(*a, **k): _T("mc", *a, **k)
def SK(*a, **k): _T("silksong", *a, **k)
def GU(*a, **k): _T("guides", *a, **k)

for _tf in ("tut_godot.py", "tut_unity.py", "tut_godot2.py", "tut_unity2.py", "tut_renpy.py", "tut_renpy2.py", "tut_renpy3.py", "tut_unity4.py", "tut_godot4.py", "tut_fnf.py", "tut_fnf2.py", "tut_fnf3.py", "tut_fnf4.py", "tut_fnf5.py", "tut_fnf6.py", "tut_codename.py", "tut_hk.py", "tut_mc1.py", "tut_mc2.py", "tut_silksong.py", "tut_guides1.py", "tut_guides2.py", "tut_guides3.py", "tut_godot3.py", "tut_unity3.py"):
    if os.path.exists(os.path.join(ROOT, _tf)): exec(compile(open(os.path.join(ROOT, _tf), encoding="utf-8").read(), _tf, "exec"), globals())

def tpath(t): return "%s%s/" % (ENG[t["eng"]][1], t["slug"])
TUT_LINKS_G = [(t["title"], tpath(t)) for t in GODOT_T]; TUT_LINKS_U = [(t["title"], tpath(t)) for t in UNITY_T]
GODOT_LINKS = TUT_LINKS_G; UNITY_LINKS = TUT_LINKS_U
RENPY_LINKS = [(t["title"], tpath(t)) for t in RENPY_T]; FNF_LINKS = [(t["title"], tpath(t)) for t in FNF_T]; CODENAME_LINKS = [(t["title"], tpath(t)) for t in CODENAME_T]; HK_LINKS = [(t["title"], tpath(t)) for t in HK_T]; SILK_LINKS = [(t["title"], tpath(t)) for t in SILK_T]; MC_LINKS = [(t["title"], tpath(t)) for t in MC_T]; GUIDES_LINKS = [(t["title"], tpath(t)) for t in GUIDE_T]
def _lvl(l): return {"Beginner": "🟢 Beginner", "Intermediate": "🟡 Intermediate", "Advanced": "🔴 Advanced"}.get(l, l)
def _card(t):
    return "<a class='tcard' href='%s%s'><b>%s</b><small>%s</small><span>%s · %s min</span></a>" % (PREFIX, tpath(t), esc(t["title"]), esc(t["summary"]), _lvl(t["level"]), t["mins"])

def _page(t, i):
    en, hub, lst = ENG[t["eng"]]; prv = lst[i - 1] if i > 0 else None; nxt = lst[i + 1] if i + 1 < len(lst) else None
    h = "<p class='tmeta'>%s · about %d min · %s</p>" % (_lvl(t["level"]), t["mins"], ENG_LABEL[t["eng"]])
    h += "<p class='note'>%s</p>" % TUT_NOTE[t["eng"]]
    if t["learn"]: h += "<div class='box learn'><b>What you will learn</b><ul>%s</ul></div>" % "".join("<li>%s</li>" % _inl(x) for x in t["learn"])
    h += ad()
    for n, st in enumerate(t["steps"], 1):
        h += "<h2>%d. %s</h2>" % (n, esc(st[0])) + md(st[1])
        if len(st) > 2 and st[2]: h += code(st[2], st[3] if len(st) > 3 and st[3] else ENG_LANG[t["eng"]])
        if len(st) > 4 and st[4]: h += md(st[4])
    if t["done"]: h += "<h2>You now have</h2>" + md(t["done"])
    if t["fix"]: h += "<h2>Common problems</h2>" + "".join("<h3>%s</h3>%s" % (esc(q), md(a)) for q, a in t["fix"])
    nav = "<nav class='tnav'>%s%s</nav>" % (("<a class='prev' href='%s%s'><small>Previous</small><b>%s</b></a>" % (PREFIX, tpath(prv), esc(prv["title"]))) if prv else "<span></span>",
                                         ("<a class='next' href='%s%s'><small>Next</small><b>%s</b></a>" % (PREFIX, tpath(nxt), esc(nxt["title"]))) if nxt else "")
    h += nav
    ser = "<h2>All %s tutorials</h2><ol class='tseries'>%s</ol>" % (en, "".join("<li%s><a href='%s%s'>%s</a></li>" % (" class='on'" if x is t else "", PREFIX, tpath(x), esc(x["title"])) for x in lst))
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "TechArticle", "headline": t["title"], "description": t["summary"], "proficiencyLevel": t["level"],
        "about": en, "inLanguage": "en", "isPartOf": {"@type": "CreativeWorkSeries", "name": "%s tutorials" % en}}) + "</script>"
    faq = t["faq"] or [(("Which browsers does this work in?" if t["eng"] == "guides" else "Which %s version is this for?" % en), {"mc": "the Minecraft Java Edition version named on that page. Minecraft updates often, so check the wiki for yours.", "hk": "Hollow Knight on PC with the community Modding API. Mods can break when the API updates.", "silksong": "Hollow Knight: Silksong on PC with BepInEx. Plugins may need updating after game patches.", "codename": "Codename Engine (the current public release). Mods can break between engine versions, so check the wiki.", "fnf": "V-Slice, the base game (Friday Night Funkin' 0.3 and later). Always match the api_version in your mod to the game version.", "godot": "Godot 4.x. Most of it also works across 4.x releases.", "unity": "Unity 6 (6000.x). Most of it works in Unity 2022 LTS too, with small API name differences noted in the text.", "renpy": "Ren'Py 8.x. Almost everything also works in Ren'Py 7.x.", "guides": "Any modern desktop or mobile browser. No sign-up or install is needed."}[t["eng"]])]
    rel = "".join("<a href='%s%s'>%s</a>" % (PREFIX, tpath(x), esc(x["title"])) for x in lst if x is not t and x["track"] == t["track"])[:4000]
    relh = ("<h2>More in this track</h2><div class='links'>%s</div>" % rel) if rel else ""
    tool_shell(tpath(t), "%s – %s Tutorial" % (t["title"], en), t["title"], t["summary"], h + ser + relh, "", faq=faq, rel="", head=ld)

for _eng in ("godot", "unity", "renpy", "fnf", "codename", "hk", "silksong", "mc", "guides"):
    for _i, _t in enumerate(ENG[_eng][2]): _page(_t, _i)

def _hub(eng):
    en, hub, lst = ENG[eng]; other = ENG["unity" if eng == "godot" else "godot"]; isr = eng in ("renpy", "fnf", "codename", "hk", "silksong", "mc")
    h = "<p class='note'>%s</p>" % TUT_NOTE[eng] + "<p><b>%d free tutorials</b>, written as projects you build step by step. Every tutorial has copy-paste code, an explanation of why it works, and a list of the mistakes people hit most. No sign-up.</p>" % len(lst)
    if eng == "mc": h += "<p><a href='%s/game-tutorials/'>← All game dev tutorials</a> · <a href='%s/gaming-tools/'>Gaming tools</a> · <a href='https://minecraft.wiki/' rel='noopener nofollow'>Minecraft Wiki</a></p>" % (PREFIX, PREFIX)
    elif eng in ("hk", "silksong"): h += "<p><a href='%s/game-tutorials/'>← All game dev tutorials</a> · <a href='%s%s'>%s modding tutorials</a></p>" % (PREFIX, PREFIX, ENG["silksong" if eng == "hk" else "hk"][1], ENG["silksong" if eng == "hk" else "hk"][0])
    elif eng == "codename": h += "<p><a href='%s/game-tutorials/'>← All game dev tutorials</a> · <a href='%s/fnf-modding/'>V-Slice (base game) tutorials</a> · <a href='https://codename-engine.com/' rel='noopener nofollow'>Official site</a></p>" % (PREFIX, PREFIX)
    elif eng == "fnf": h += "<p><a href='%s/game-tutorials/'>← All game dev tutorials</a> · <a href='%s/codename-engine/'>Codename Engine tutorials</a> · <a href='https://funkincrew.github.io/funkin-modding-docs/' rel='noopener nofollow'>Official modding docs</a></p>" % (PREFIX, PREFIX)
    elif isr: h += "<p><a href='%s/game-tutorials/'>← All game dev tutorials</a> · <a href='%s/visual-novel-tutorials/'>Visual novel hub</a> · <a href='%s/visual-novel-script-converter/'>Script converter tool</a></p>" % (PREFIX, PREFIX, PREFIX)
    else: h += "<p><a href='%s/game-tutorials/'>← All game dev tutorials</a> · <a href='%s%s'>%s tutorials</a> · <a href='%s/unity-vs-godot/'>Unity or Godot?</a> · <a href='%s/level-editor/'>Free level editor</a></p>" % (PREFIX, PREFIX, other[1], other[0], PREFIX, PREFIX)
    if lst: h += "<h2>Start with this one</h2><div class='tcards'>%s</div>" % _card(lst[0])
    for tr in TRACKS:
        items = [t for t in lst if t["track"] == tr]
        if items: h += "<h2>%s</h2><div class='tcards'>%s</div>" % (esc(tr), "".join(_card(t) for t in items))
    if eng == "mc": h += ad() + "<h2>Related</h2><div class='links'><a href='%s/game-tutorials/'>All game tutorials</a><a href='%s/json-formatter/'>JSON formatter</a><a href='%s/gaming-tools/'>Gaming tools</a></div>" % (PREFIX, PREFIX, PREFIX)
    elif eng in ("hk", "silksong"): h += ad() + "<h2>Related</h2><div class='links'><a href='%s/game-tutorials/'>All game tutorials</a><a href='%s%s'>%s modding tutorials</a><a href='%s/unity-tutorials/'>Unity tutorials</a></div>" % (PREFIX, PREFIX, ENG["silksong" if eng == "hk" else "hk"][1], ENG["silksong" if eng == "hk" else "hk"][0], PREFIX)
    elif eng == "codename": h += ad() + "<h2>Related</h2><div class='links'><a href='%s/game-tutorials/'>All game tutorials</a><a href='%s/fnf-modding/'>V-Slice (base game) tutorials</a><a href='%s/json-formatter/'>JSON formatter</a></div>" % (PREFIX, PREFIX, PREFIX)
    elif eng == "fnf": h += ad() + "<h2>Related</h2><div class='links'><a href='%s/game-tutorials/'>All game tutorials</a><a href='%s/psych-to-vslice-character-converter/'>Psych to V-Slice character converter</a><a href='%s/psych-to-vslice-chart-converter/'>Psych to V-Slice chart converter</a><a href='%s/psych-to-vslice-week-converter/'>Psych week to V-Slice level converter</a><a href='%s/json-formatter/'>JSON formatter</a></div>" % (PREFIX, PREFIX, PREFIX, PREFIX, PREFIX)
    elif isr: h += ad() + "<h2>Related</h2><div class='links'><a href='%s/visual-novel-tutorials/'>Visual novels in Godot and Unity</a><a href='%s/visual-novel-script-converter/'>Visual novel script converter</a><a href='%s/game-tutorials/'>All game tutorials</a></div>" % (PREFIX, PREFIX, PREFIX)
    else:
        h += ad() + "<h2>Quick references</h2><div class='links'><a href='%s/unity-to-godot-cheat-sheet/'>Unity → Godot cheat sheet</a><a href='%s/godot-node-callbacks/'>Godot node callbacks</a><a href='%s/unity-lifecycle-order/'>Unity lifecycle order</a><a href='%s/game-dev-tools/'>Game dev calculators</a></div>" % (PREFIX, PREFIX, PREFIX, PREFIX)
    dpage(hub, ("Minecraft Modding Tutorials – Data Packs, Resource Packs, Fabric, NeoForge and Plugins" if eng == "mc" else "Hollow Knight Modding Tutorials – Your First Mod, Hooks, FSMs and Items" if eng == "hk" else "Silksong Modding Tutorials – BepInEx Plugins, Harmony Patches and Config" if eng == "silksong" else "Codename Engine Modding Tutorials – Songs, Characters, Stages and Scripts" if eng == "codename" else "FNF V-Slice (Base Game) Modding Tutorials – Songs, Characters, Stages and HScript" if eng == "fnf" else "%s Tutorials for Beginners – Free Step-by-Step %s Guides" % (en, en)), ("Minecraft Modding Tutorials" if eng == "mc" else "Hollow Knight Modding Tutorials" if eng == "hk" else "Silksong Modding Tutorials" if eng == "silksong" else "Codename Engine Tutorials" if eng == "codename" else "FNF V-Slice (Base Game) Tutorials" if eng == "fnf" else "%s Tutorials" % en),
          ("Free step-by-step Minecraft Java modding tutorials: data packs, resource packs, Fabric and NeoForge mods and Paper plugins, with working examples." if eng == "mc" else "Free step-by-step Hollow Knight modding tutorials: install the Modding API, make your first C# mod, use hooks, save data and share it." if eng == "hk" else "Free step-by-step Hollow Knight Silksong modding tutorials: install BepInEx, make a plugin, patch the game with Harmony and add settings." if eng == "silksong" else "Free step-by-step Codename Engine modding tutorials: install, folder structure, songs, characters, stages, weeks, scripts and events." if eng == "codename" else "Free step-by-step Friday Night Funkin V-Slice (base game) modding tutorials: your first mod, custom songs, characters, stages, note styles, HScript and fixing errors." if eng == "fnf" else "Free step-by-step Ren'Py tutorials: your first visual novel, characters, choices, variables, save screens, music and releasing on PC, Android and web." if isr else "Free step-by-step %s tutorials: first project, 2D platformer, UI, saving, 3D, audio and exporting. Copy-paste code and fixes for common errors." % en), h,
          faq=[("Are these %s tutorials free?" % en, "Yes. Everything is free to read with no account."), ("Do I need programming experience?", "No. The beginner track starts from installing the engine and explains each line of code."), ("Which version do the tutorials use?", _tre.sub("<[^>]+>", "", TUT_NOTE[eng]))])
_hub("godot"); _hub("unity"); _hub("renpy"); _hub("fnf"); _hub("codename"); _hub("hk"); _hub("silksong"); _hub("mc")

# ---------------- Unity or Godot
_cmp = [("Cost and licence", "Free and open source (MIT licence). No fees, no revenue limits, you own everything.", "Free Unity Personal plan below a revenue/funding threshold, paid plans above it. Not open source. Check <a href='https://unity.com/pricing' rel='noopener nofollow'>unity.com</a> for current terms."),
        ("Languages", "GDScript (Python-like, built into the editor). C# is supported with the .NET build. C++ via GDExtension.", "C#. Also visual scripting packages."),
        ("Download size / startup", "Editor is a small single executable, opens in seconds.", "Hub plus a large editor install; projects take longer to open and compile."),
        ("2D games", "Dedicated 2D engine with real pixels, nodes and TileMapLayer. Very strong for 2D.", "2D works well (Tilemap, 2D physics, URP 2D lights) on top of a 3D engine."),
        ("3D games", "Good and improving, fewer high-end features and a smaller 3D ecosystem.", "Mature 3D pipelines (URP, HDRP), huge asset ecosystem, Shader Graph, many AAA-style tools."),
        ("Asset store and plugins", "Smaller library, growing community add-ons.", "The biggest game-dev asset store and the most third-party plugins."),
        ("Mobile and console", "Android and iOS export. Console export needs third-party porting services.", "Very wide platform support and well-trodden console and mobile paths."),
        ("Web export", "Web export for GDScript projects. The C# version has had limits on web, so check the docs.", "WebGL export is supported; builds can be large."),
        ("Learning curve", "Small node and scene model, easy to hold in your head, fast iteration.", "More concepts (GameObjects, components, packages, render pipelines) but the most tutorials and answers online."),
        ("Jobs and teams", "Fewer job listings, popular with indies and jam developers.", "Most common engine in game job listings, mobile studios and indie teams.")]
_ch = "<p>Short answer: <b>choose Godot</b> if you want a fast, free, lightweight engine for 2D or small 3D games and like a simple node-and-scene model. <b>Choose Unity</b> if you want the largest asset store, the most learning material and job market, mobile and console reach, or a mature 3D pipeline. Both ship real commercial games, and the skills (scenes, physics, input, state machines) transfer between them.</p>"
_ch += "<h2>Side by side</h2>" + tbl(["", "Godot 4", "Unity 6"], [(("<b>%s</b>" % a), b, c) for a, b, c in _cmp])
_ch += "<h2>Pick by what you are making</h2><ul><li><b>Pixel-art or 2D platformer, jam game, puzzle game:</b> Godot is usually the quickest path.</li><li><b>Mobile game with ads and in-app purchases, or a team project:</b> Unity has the most mature tooling and plugins.</li><li><b>Stylised or realistic 3D:</b> Unity has the deeper ecosystem; Godot is fine for stylised and small 3D.</li><li><b>You want a job in games:</b> learn Unity or Unreal, and use Godot to learn fundamentals fast.</li><li><b>You hate big installs and long import times:</b> Godot.</li></ul>"
_ch += "<h2>Already know one?</h2><p>The concepts map almost one to one. Use the <a href='%s/unity-to-godot-cheat-sheet/'>Unity to Godot cheat sheet</a> to translate, and follow the same project in both: the <a href='%s/godot-tutorials/'>Godot tutorials</a> and <a href='%s/unity-tutorials/'>Unity tutorials</a> build the same platformer step by step so you can compare them directly.</p>" % (PREFIX, PREFIX, PREFIX)
_ch += "<p class='note'>Licensing, pricing and platform support change. This page gives the general picture; confirm details on the official sites before you commit to a commercial project.</p>"
dpage("/unity-vs-godot/", "Unity or Godot? Honest Comparison for Beginners (2026)", "Unity or Godot?", "Which engine should you learn first? A plain comparison of cost, languages, 2D and 3D, platforms and learning curve.", _ch + ad(),
      faq=[("Is Godot better than Unity?", "Neither is better for everything. Godot is lighter, free and excellent for 2D. Unity has the biggest ecosystem and job market, and a mature 3D pipeline."),
           ("Is Godot easier than Unity for beginners?", "Many beginners find Godot's node and scene system and GDScript quicker to learn, while Unity has far more tutorials and answers online."),
           ("Can I switch from Unity to Godot later?", "Yes. Concepts transfer, and the Unity to Godot cheat sheet on this site maps the terms."),
           ("Is Unity still free?", "Unity has a free Personal plan below a revenue and funding threshold. Check unity.com for the current terms.")])

# ---------------- top hub
_gp = ""
for eng in ("godot", "unity"):
    en, hub, lst = ENG[eng]
    first = [t for t in lst if t["level"] == "Beginner"][:10]
    _gp += "<h2>%s learning path</h2><ol class='tseries big'>%s</ol><p><a href='%s%s'>See all %d %s tutorials →</a></p>" % (en, "".join("<li><a href='%s%s'><b>%s</b><small>%s</small></a></li>" % (PREFIX, tpath(t), esc(t["title"]), esc(t["summary"])) for t in first), PREFIX, hub, len(lst), en)
_gp = "<div class='tcards'><a class='tcard pick' href='%s/godot-tutorials/'><b>Godot tutorials</b><small>Free, light and fast. GDScript, nodes and scenes.</small><span>%d tutorials</span></a><a class='tcard pick' href='%s/unity-tutorials/'><b>Unity tutorials</b><small>The big ecosystem. C#, components and prefabs.</small><span>%d tutorials</span></a><a class='tcard pick' href='%s/unity-vs-godot/'><b>Unity or Godot?</b><small>Not sure which to learn? Start here.</small><span>Comparison</span></a></div>" % (PREFIX, len(GODOT_T), PREFIX, len(UNITY_T), PREFIX) + _gp
_gp += "<h2>Visual novels</h2><p>Make a story game: <a href='%s/renpy-tutorials/'>Ren\'Py tutorials</a>, or build your own engine in Godot or Unity. <a href='%s/visual-novel-tutorials/'>Visual novel hub →</a></p>" % (PREFIX, PREFIX)
_gp += "<h2>Friday Night Funkin' modding</h2><p>Make custom songs, characters, stages and scripts for V-Slice (the base game): <a href='%s/fnf-modding/'>FNF V-Slice modding tutorials →</a> Or for the community engine: <a href='%s/codename-engine/'>Codename Engine tutorials →</a></p>" % (PREFIX, PREFIX)
_gp += "<h2>Hollow Knight and Silksong modding</h2><p>C# mods for Team Cherry's games: <a href='%s/hollow-knight-modding/'>Hollow Knight modding tutorials →</a> · <a href='%s/silksong-modding/'>Silksong modding tutorials →</a> · <a href='%s/minecraft-modding/'>Minecraft modding tutorials →</a></p>" % (PREFIX, PREFIX, PREFIX)
_gp += "<h2>Game mechanics</h2><p>Dialogue, buttons, doors, checkpoints, dash, shooting, inventory and more, each for both engines: <a href='%s/game-mechanics/'>browse the mechanics tutorials →</a></p>" % PREFIX
_gp += "<h2>Tools that go with the tutorials</h2><div class='links'><a href='%s/level-editor/'>Tile map &amp; dungeon level editor</a><a href='%s/unity-to-godot-cheat-sheet/'>Unity to Godot cheat sheet</a><a href='%s/game-dev-tools/'>Game dev calculators</a><a href='%s/jump-physics-calculator/'>Jump physics calculator</a><a href='%s/tilemap-size-calculator/'>Tilemap size calculator</a><a href='%s/godot-unity-color-converter/'>Godot/Unity color converter</a></div>" % ((PREFIX,) * 6)
dpage("/game-tutorials/", "Game Dev Tutorials – Free Godot & Unity Courses for Beginners", "Game Dev Tutorials", "Learn to make games with free step-by-step Godot and Unity tutorials: first project, platformer, UI, saving, 3D and publishing.", _gp + ad(),
      faq=[("Where should a beginner start?", "Pick an engine (the comparison page helps) and follow its Start here track in order. Each tutorial builds on the last."), ("Do I need to pay for anything?", "No. The tutorials and the tools on this site are free, and both engines have free versions.")])

# ---------------- mechanics hub: every mechanic that exists in both engines
_MECH_INFO = {"dialogue-system": "Dialogue system with typewriter text and choices", "ui-buttons-and-settings": "Buttons, hover effects and a settings menu", "doors-keys-and-switches": "Doors, keys and pressure plates", "checkpoints-and-respawn": "Checkpoints, hazards and respawning",
    "moving-platforms": "Moving platforms the player can ride", "double-jump-dash-wall-jump": "Double jump, dash and wall jump", "shooting-projectiles": "Shooting and projectiles", "timer-and-high-score": "Countdown timer, stopwatch and high score",
    "top-down-movement-and-aiming": "Top-down movement and mouse aiming", "enemy-chase-ai": "Enemy chase AI and line of sight", "inventory-hotbar-ui": "Inventory hotbar UI", "pickups-and-power-ups": "Pickups and timed power-ups"}
_gm = {t["slug"]: t for t in GODOT_T if t["track"] == "Game mechanics"}; _um = {t["slug"]: t for t in UNITY_T if t["track"] == "Game mechanics"}
_mh = "<p>Almost every game is built from the same small set of mechanics. Each one below has a step-by-step tutorial for <b>Godot 4</b> and for <b>Unity 6</b>, so you can pick your engine or compare them side by side.</p><div class='tcards'>"
for _k in sorted(set(_gm) | set(_um), key=lambda k: list(_MECH_INFO).index(k) if k in _MECH_INFO else 99):
    _a = _gm.get(_k) or _um.get(_k)
    _mh += "<div class='tcard'><b>%s</b><small>%s</small><span>%s%s%s</span></div>" % (esc(_MECH_INFO.get(_k, _a["title"])), esc(_a["summary"]),
        ("<a href='%s%s'>Godot</a>" % (PREFIX, tpath(_gm[_k]))) if _k in _gm else "", " · " if _k in _gm and _k in _um else "", ("<a href='%s%s'>Unity</a>" % (PREFIX, tpath(_um[_k]))) if _k in _um else "")
_mh += "</div><p>New to an engine? Start with the <a href='%s/game-tutorials/'>beginner learning paths</a> first.</p>" % PREFIX
if _gm or _um:
    dpage("/game-mechanics/", "Game Mechanics Tutorials – Dialogue, Buttons, Inventory, Dash and More", "Game Mechanics Tutorials", "Copy-paste tutorials for the mechanics every game needs, written for both Godot 4 and Unity 6.", _mh + ad(),
          faq=[("Do the mechanics tutorials work for both engines?", "Yes. Every mechanic has a Godot 4 (GDScript) and a Unity 6 (C#) version that do the same thing."), ("What should I learn first?", "Dialogue, buttons and a player controller cover most games. Follow the beginner path first if you have never used the engine.")])
    CR_extra = ("/game-mechanics/", [("Game tutorials", "/game-tutorials/")])
