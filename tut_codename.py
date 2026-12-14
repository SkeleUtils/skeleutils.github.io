# Codename Engine tutorials. Based on the community Codename Engine wiki (codename-engine.com).
# CN = register tutorial. Details we could not confirm are hedged in the text.
A, B, C, D, E, R2 = "Start here", "Custom content", "Scripting", "Reference", "Charting", "Port from other engines"

CN("what-is-codename-engine", "What is Codename Engine? A beginner's guide to FNF's mod-friendly engine", A, "Beginner", 8,
  "What Codename Engine is, how it differs from the V-Slice base game and Psych Engine, and who it suits.",
  ["What Codename Engine is", "How it compares with V-Slice and Psych", "What you can make with it"],
  [("The short version", "Codename Engine is a community-made engine for Friday Night Funkin' mods. It is built for modders: it ships with its own editors (Chart Editor, Character Editor, Stage Editor and more) and uses **XML** for characters, stages and weeks, plus a scripting language similar to HScript."),
   ("Compared with V-Slice and Psych", "- **V-Slice** is the official base game. Mods are JSON files and `.hxc` HScript modules loaded by Polymod. See the [V-Slice tutorials](/fnf-modding/).\n- **Psych Engine** is a popular community engine that uses Lua and its own JSON formats.\n- **Codename Engine** uses XML data, HScript-style scripts (`.hx`) and built-in editors. It does **not** support Lua."),
   ("What you can make", "Full weeks with songs, custom characters and stages, custom menus, cutscenes, shaders and gameplay changes. Everything lives in a mod folder, so mods are easy to share and to switch on and off."),
   ("Where to get it", "Download it from the official Codename Engine site and wiki. This site is not affiliated with the team, and details change, so check the official pages for the latest version and install steps.")],
  fix=[], faq=[("Is Codename Engine free?", "The engine is free and open source. Check the official site for the license.")],
  done="Next: [install it and make your first mod](/codename-engine/install-codename-engine-and-first-mod/).")

CN("install-codename-engine-and-first-mod", "Install Codename Engine and make your first mod", A, "Beginner", 12,
  "Put a mod in the right folder and open the editors from the main menu.",
  ["Where mods go", "How to open the editors", "A minimal mod folder"],
  [("Download and extract", "Download the engine from its official page and extract it to a normal folder (not inside a zip). Run the executable to check it starts."),
   ("Where mods live", "Mods go in the `mods` folder as `mods/<yourmod>`. Mods placed in the `addons` folder are always on, which suits small tweaks you want everywhere."),
   ("A minimal structure", "A tiny mod looks like this. You only create the folders you use:", """mods/
  mymod/
    songs/<song>/
      song/        Inst.ogg and Voices.ogg
      charts/      one JSON per difficulty
      scripts/     per-song scripts
      meta.json
    data/
      characters/
      stages/
      states/
    images/
      characters/
      stages/
""", "text"),
   ("Open the editors", "From the Main Menu press **7** to open the editor menu. From there you can open the chart editor and the other editors."),
   ("Next", "Create a song in [make your first song in the Chart Editor](/codename-engine/make-a-song-in-the-codename-chart-editor/).")],
  fix=[("My mod is not listed", "Check it is in `mods/` (or `addons/`), the folder name has no odd characters, and you restarted the engine.")],
  faq=[("Do I need to code?", "No. Songs, characters and stages work with the editors and XML. Scripts are optional.")],
  done="A mod folder ready to fill. Read the [folder structure reference](/codename-engine/codename-mod-folder-structure/) next.")

CN("codename-mod-folder-structure", "Codename Engine mod folder structure reference", D, "Beginner", 7,
  "Every folder a Codename mod can use and what goes in it.",
  ["The minimal folders", "The extra folders", "Which formats go where"],
  [("Minimal", "- `songs/<song>/song/`, `charts/`, `scripts/` and `meta.json`: one folder per song.\n- `data/characters/`, `data/stages/`, `data/states/`: XML and scripts.\n- `images/characters/` and `images/stages/`: art."),
   ("Extra folders", "- `data/notes` and `data/splashes`: note and splash styles.\n- `data/dialogue`: dialogue.\n- `data/config`: configuration files.\n- `data/titlescreen`: title screen setup.\n- `data/weeks`: story weeks.\n- `fonts/`, `sounds/`, `music/`: assets (audio as OGG).\n- `shaders/`: OpenFL shader files.\n- `videos/`: MP4 or WebM.\n- `source/`: custom classes for advanced scripting."),
   ("Config files", "Inside `data/config/` the engine reads files such as `modpack.ini` (the modpack info, INI syntax), `discord.json` (Discord presence: `clientID` and `logoKey`), `credits.xml` and `options.xml`. See [modpack.ini](/codename-engine/modpack-ini-and-config-files/)."),
   ("Tip", "Add folders only when needed. An empty folder does nothing.")],
  fix=[("A file is ignored", "Check the folder and the extension. Characters and stages must be `.xml` in the right data folder.")],
  faq=[("Is it case sensitive?", "Use lowercase names to stay safe on every system.")],
  done="A map of the folders. Back to [your first mod](/codename-engine/install-codename-engine-and-first-mod/).")

CN("modpack-ini-and-config-files", "modpack.ini and config files in Codename Engine", D, "Beginner", 8,
  "What the config folder holds and why Developer Mode warns when modpack.ini is missing.",
  ["The files in data/config", "The syntax of modpack.ini", "Discord presence and credits"],
  [("Where the files are", "`data/config/` in your mod holds optional configuration."),
   ("modpack.ini", "This file describes the modpack, such as its name and description. It uses **INI** syntax: `key=value` lines. Developer Mode shows a warning if the file is missing, so create one early. Copy an example from the official wiki for the exact key names for your version."),
   ("discord.json", "Sets Discord Rich Presence with a `clientID` and a `logoKey`.", """{
  "clientID": "123456789012345678",
  "logoKey": "icon"
}
""", "JSON", "Use your own Discord application id."),
   ("credits.xml", "A list of credits with `<credit>`, `<github>` and `<menu>` nodes, which feed the credits menu."),
   ("options.xml", "Customises the options menu. See the wiki for the available nodes.")],
  fix=[("A warning about modpack.ini", "Create the file in `data/config/`.")],
  faq=[("Is modpack.ini required?", "The engine works without it but warns in Developer Mode.")],
  done="Config done. Next [songs in the Chart Editor](/codename-engine/make-a-song-in-the-codename-chart-editor/).")

CN("make-a-song-in-the-codename-chart-editor", "Make a song in the Codename Chart Editor", E, "Beginner", 20,
  "Create a song, add audio, set difficulties and place notes.",
  ["The New Song window", "Menu data and difficulties", "Placing notes", "What files are saved"],
  [("Open it", "Press **7** on the Main Menu and choose the chart editor, then **New Song**."),
   ("Fill in the song", "Give it a name, a BPM and time signature, and pick the **Inst** audio file. Add a `Voices.ogg` or split voice tracks like `Voices-bf` and `Voices-dad` if you have them. You can also use `Import from...` to bring in a Psych or legacy chart, or V-Slice files."),
   ("Menu data", "Set the **Display Name**, the **Icon**, **Modes Allowed** (Opponent and Co-op) and the **Difficulties** as a comma-separated list such as `easy,normal,hard`. Pick a **Color** for the Freeplay entry."),
   ("Place notes", "Press **Space** to play, **left-click** to place a note and **right-click** to delete one. Use *New Difficulty* to add a difficulty with its own stage and scroll speed, and *Add Variation* for variations."),
   ("What it saves", "The editor writes `<difficulty>.json` chart files, a global `events.json` and `meta.json` in the song folder.")],
  fix=[("My song is not in Freeplay", "The song needs to be in your mod's `songs/<song>/` folder with `meta.json`. See [songs list mode](/codename-engine/songs-list-override-append-prepend/)."),
       ("Voices are out of sync", "Export Inst and Voices from the same project at the same length and sample rate.")],
  faq=[("Can I import a Psych chart?", "Yes, `Import from...` supports Psych and legacy charts, plus V-Slice files.")],
  done="A playable song. Next: [song folder and meta.json](/codename-engine/song-folder-and-meta-json/).")

CN("song-folder-and-meta-json", "Codename song folder and meta.json explained", D, "Beginner", 8,
  "What every folder in a song does and what the menu data controls.",
  ["The song folders", "What meta.json holds"],
  [("The folder", "Each song is a folder in `songs/`:", """songs/
  mysong/
    song/      Inst.ogg, Voices.ogg
    charts/    easy.json, normal.json, hard.json
    scripts/   scripts that only run in this song
    meta.json  song info
""", "text"),
   ("meta.json", "It holds the data the menus need: the display name, icon, BPM, difficulties, allowed modes and color. The Chart Editor's *Menus Data* window edits it for you, so you rarely write it by hand."),
   ("Difficulty files", "Each difficulty is its own JSON file named after the difficulty, such as `hard.json`. Chart events are shared in `events.json`.")],
  fix=[("A difficulty is missing", "The name in the difficulties list must match a chart file name.")],
  faq=[("Can I edit meta.json by hand?", "Yes, but use the editor first and view the result.")],
  done="Next [add songs to Freeplay and Story](/codename-engine/songs-list-override-append-prepend/).")

CN("songs-list-override-append-prepend", "Codename songs list: override, append or prepend", B, "Intermediate", 8,
  "Stop your mod from hiding the base songs.",
  ["Why base songs disappear", "The three modes"],
  [("The problem", "When you add a song, the base game songs may disappear from Freeplay. The engine's songs list mode decides this."),
   ("The modes", "The setting is `SONGS_LIST_MOD_MODE`. The default is `override`, which replaces the base songs with yours. Change it to `append` to add your songs after the base ones, or `prepend` to put them before."),
   ("Where to set it", "It is a configuration value in your mod. The exact file and syntax are on the official wiki for your version, so look it up before changing it.")],
  fix=[("Base songs vanished", "Mode is still `override`.")],
  faq=[("Which is best for a small mod?", "`append`, so players keep the base songs.")],
  done="Back to [weeks](/codename-engine/make-a-week-in-codename-engine/).")

CN("make-a-week-in-codename-engine", "Make a Story Mode week in Codename Engine", B, "Intermediate", 12,
  "Write a week XML file with songs, characters and difficulties.",
  ["Where week files go", "The week XML", "Week order"],
  [("Location", "Week files go in `data/weeks/weeks/`. An optional `weeks.txt` in `data/weeks/` lists week file names in the order you want, one per line. A line starting with `#` is a comment."),
   ("The XML", "The `<week>` node has a `name` (shown in Story Mode), `chars` (opponent, boyfriend and girlfriend, comma separated, no spaces) and `sprite` (the week image in `menus/storymenu/weeks/`; if omitted the XML name is used). Songs are `<song>` child nodes and difficulties are optional `<difficulty>` nodes.", """<week name="MY WEEK" chars="dad,bf,gf" sprite="myweek">
    <song>My Song</song>
    <song>Second Song</song>
</week>
""", "XML", "Order of the song nodes is the play order. Custom difficulties need an image in `menus/storymenu/difficulties/` named in lowercase."),
   ("Order", "List the file in `weeks.txt` to control where it appears.")],
  fix=[("My week is missing", "Check the XML is closed correctly and the file is in `data/weeks/weeks/`.")],
  faq=[("Can I add custom difficulties?", "Yes, with `<difficulty name=\"...\"/>` nodes and a matching image.")],
  done="A Story Mode week. Next [characters](/codename-engine/make-a-character-in-codename-engine/).")

CN("make-a-character-in-codename-engine", "Make a character in Codename Engine (XML)", B, "Intermediate", 18,
  "Create a character XML file with animations from a Sparrow sprite sheet.",
  ["Where the files go", "The character node", "Animation nodes", "Test in the editor"],
  [("Files", "Put the XML in `data/characters/<name>.xml` and the sprite sheet (PNG and XML) in `images/characters/`. The sprite sheet uses the Sparrow format."),
   ("An example", "The `<character>` node holds settings and each animation is an `<anim>` child:", """<character isPlayer="false" flipX="false" holdTime="6.1" color="#AF66CE">
    <anim name="idle" anim="Dad idle dance" fps="24" loop="false" x="0" y="0"/>
    <anim name="singUP" anim="Dad Sing note UP" fps="24" loop="false" x="-6" y="50"/>
    <anim name="singLEFT" anim="dad sing note right" fps="24" loop="false" x="-10" y="10"/>
    <anim name="singRIGHT" anim="Dad Sing Note LEFT" fps="24" loop="false" x="0" y="27"/>
    <anim name="singDOWN" anim="Dad Sing Note DOWN" fps="24" loop="false" x="0" y="-30"/>
</character>
""", "XML", "Character attributes: `isPlayer`, `flipX`, `holdTime` (how long a sing pose is held) and `color` (the health bar color). Anim attributes: `name`, `anim` (the prefix in the sprite sheet), `fps`, `loop`, and `x` and `y` offsets. Copy the exact `anim` text from the sprite sheet XML."),
   ("Use the Character Editor", "Open the character editor (**7** on the main menu) to set offsets visually, which is quicker than guessing numbers."),
   ("Use it in a song", "Choose the character in the Chart Editor, or reference it from a stage and week.")],
  fix=[("The character is invisible", "The sprite sheet path or the `anim` prefix does not match."),
       ("The pose looks shifted", "Adjust each animation's `x` and `y` offset.")],
  faq=[("Is the animation name important?", "Yes. Names like `idle`, `singUP`, `singLEFT`, `singRIGHT` and `singDOWN` are what the game looks for.")],
  done="A working character. Next [stages](/codename-engine/make-a-stage-in-codename-engine/).")

CN("make-a-stage-in-codename-engine", "Make a stage in Codename Engine (XML)", B, "Intermediate", 18,
  "Build a stage from sprite nodes and place characters.",
  ["The stage node", "Sprites and layers", "Characters in a stage"],
  [("Location", "A stage is `data/stages/<name>.xml`. Its images go in the folder you name in the `folder` attribute, for example `stages/default/`."),
   ("The root node", "`zoom` is the default camera zoom, `name` is the name shown in the Chart Editor, `folder` is where sprites load from, and `startCamPosX` and `startCamPosY` set the camera's start position.", """<stage zoom="0.9" name="mystage" folder="stages/mystage/" startCamPosY="600" startCamPosX="1000">
    <sprite name="bg" x="-600" y="-200" sprite="stageback" scroll="0.9"/>
    <boyfriend x="770" y="100"/>
    <dad x="100" y="100"/>
    <girlfriend x="400" y="130"/>
</stage>
""", "XML", "Node order sets the layering, so nodes written later are drawn on top. Character nodes use `x`, `y`, `camxoffset`, `camyoffset` and `scroll`. The engine also accepts shorter tag names such as `bf` and `gf`."),
   ("Sprites", "`<sprite>` takes `name`, `x`, `y`, `sprite`, `scroll`, `scale`, `antialiasing`, `alpha`, `color` and more. Animated sprites have child `<anim>` nodes. A flat colored rectangle is `<solid>` (or `<box>` if shaders break `<solid>`)."),
   ("Scripts", "A script with the same name as the stage XML in `data/stages/` runs with the stage. See [stage and character scripts](/codename-engine/character-and-stage-scripts/).")],
  fix=[("The characters are in the wrong place", "Change the `x` and `y` on the character nodes."),
       ("A background hides characters", "Move that node earlier in the file.")],
  faq=[("Is there a visual editor?", "Yes, a stage editor is part of the engine's editor menu.")],
  done="A stage you can play on. Next [scripts](/codename-engine/codename-scripting-basics/).")

CN("codename-scripting-basics", "Codename Engine scripting basics (.hx scripts)", C, "Intermediate", 15,
  "Where scripts go, what the extensions are and how to debug with the F2 console.",
  ["Script file types and folders", "Your first script", "Debugging"],
  [("Languages", "Codename Engine scripts use an HScript-like language. Accepted extensions are `.hx`, `.hscript`, `.hsc` and `.hsx`. **Lua is not supported.**"),
   ("Where scripts go", "- `songs/` for global song scripts\n- `songs/<SONG>/scripts/` for one song\n- `data/global.hx` for a global script\n- `data/discord.hx` for Discord\n- `data/characters/<NAME>.hx` for a character\n- `data/events/<EVENT>.hx` for custom events\n- `data/stages/<STAGE>.hx` for a stage (same name as the stage XML)\n- `data/states/` for custom states\n- `source/` for custom classes"),
   ("Your first script", "Make `songs/mysong/scripts/hide.hx`:", """function create() {
    boyfriend.visible = false;
}
""", "haxe", "`create` runs when the song is created. In this scripting language you write `function create()` without `override` and you do not call `super.create()`."),
   ("Debug", "Press **F2** to open the console while scripting. Closing the console closes the engine, so do not close it unless you mean to."),
   ("More callbacks", "There are more functions than `create`, such as ones that run each beat or on note hits. The official wiki lists all script calls, so use that list for exact names and arguments.")],
  fix=[("Nothing happens", "Check the folder, the extension and the function name.")],
  faq=[("Can I use Lua scripts?", "No, Codename Engine does not support Lua.")],
  done="A working script. Next [character and stage scripts](/codename-engine/character-and-stage-scripts/).")

CN("character-and-stage-scripts", "Character and stage scripts in Codename Engine", C, "Advanced", 12,
  "Attach a script to a character or stage by naming it the same as the XML.",
  ["How scripts link to XML", "Examples"],
  [("Linking", "A script is linked by name. `data/characters/dad.hx` goes with `data/characters/dad.xml`, and `data/stages/mystage.hx` goes with `data/stages/mystage.xml`."),
   ("Example", "A stage script can use `create` like any other script:", """function create() {
    // runs when the stage is set up
}
""", "haxe", "Look up the object names available in that script type in the official wiki before using them."),
   ("Stage extensions", "A stage can also load extra scripts with `<use-extension>` nodes (`script`, `folder`, `isShortLived`, `importStageSprites`, `loadBefore`).")],
  fix=[("My script is ignored", "The name does not match the XML.")],
  faq=[("Do I need both?", "No. The script is optional.")],
  done="Next [custom events](/codename-engine/custom-events-in-codename-engine/).")

CN("custom-events-in-codename-engine", "Custom chart events in Codename Engine", C, "Advanced", 12,
  "Where custom events live and how they link to the Chart Editor.",
  ["Event files", "How they run"],
  [("Location", "Custom events are scripts at `data/events/<EVENT>.hx`. The event name matches the file name."),
   ("Use in a chart", "Events are placed in the Chart Editor and saved in the song's `events.json`. When the playhead reaches an event the engine runs the matching script."),
   ("Write it", "Check the official wiki for the exact function names the event script needs and the parameter types the chart editor can show. They vary by version.")],
  fix=[("The event does nothing", "The file name does not match the event name used in the chart.")],
  faq=[("Can events take parameters?", "Yes. The parameters are defined with the event. See the wiki.")],
  done="Custom behaviour per song. Back to [scripting basics](/codename-engine/codename-scripting-basics/).")

CN("import-vslice-and-psych-charts-into-codename", "Import V-Slice and Psych charts into Codename Engine", R2, "Beginner", 10,
  "Bring charts from other engines into the Codename Chart Editor.",
  ["What the import supports", "How to import", "What to check afterwards"],
  [("What it supports", "The chart editor's **Import from...** option reads Psych and legacy charts, and V-Slice and V-Slice Project files."),
   ("How", "In the chart editor choose **New Song**, then **Import from...** and select the chart file. Add the audio files."),
   ("Check", "Play the song and look for notes on the wrong side, missing events and wrong BPM. Fix them in the editor. Characters, stages and scripts do not convert automatically, so recreate them in XML and `.hx`.")],
  fix=[("Notes are on the wrong side", "Check the opponent and player lanes, then flip if needed.")],
  faq=[("Do Psych Lua scripts run?", "No. Lua is not supported, so rewrite them in HScript-style `.hx`.")],
  done="A ported chart. See the V-Slice side: [Psych to V-Slice](/fnf-modding/psych-engine-vs-vslice-modding/).")

CN("codename-vs-vslice-vs-psych", "Codename Engine vs V-Slice vs Psych Engine: which to mod?", A, "Beginner", 8,
  "A plain comparison so you can pick an engine before you start.",
  ["How each engine stores data", "Scripting languages", "Who each suits"],
  [("V-Slice (base game)", "The official game. JSON data files, `.hxc` HScript modules, Polymod, and an official modding guide. Best if you want your mod to work with the real game."),
   ("Codename Engine", "A community engine with built-in editors, XML data and `.hx` scripts. Best if you want editors and full control over menus and gameplay."),
   ("Psych Engine", "A very popular community engine that uses Lua and its own JSON formats. It has a huge library of existing mods."),
   ("How to choose", "- Want it to run on the official game? **V-Slice**.\n- Want editors and custom states? **Codename**.\n- Want to use existing Lua scripts and the biggest community? **Psych**."),
   ("Next steps", "Start with [V-Slice](/fnf-modding/make-your-first-vslice-mod/) or [Codename](/codename-engine/install-codename-engine-and-first-mod/).")],
  fix=[], faq=[("Can I move a mod between engines?", "Charts can be imported, but characters, stages and scripts need rewriting.")],
  done="Pick one and build a small mod first.")

CN("fix-common-codename-engine-mod-errors", "Fix common Codename Engine mod errors", D, "Beginner", 8,
  "The first things to check when a mod does not load, a song is missing or a script fails.",
  ["A short checklist"],
  [("Mod not loaded", "- Is it in `mods/<name>` (or `addons/`)?\n- Did you restart?\n- Is the folder structure right?"),
   ("Song missing", "- Check `songs/<song>/` has `meta.json`, `charts` and `song`.\n- Check the songs list mode (`override` hides base songs)."),
   ("Character or stage missing", "- XML must be well formed: every tag closed and attribute values in quotes.\n- File in `data/characters` or `data/stages`."),
   ("Script not running", "- Extension must be `.hx`, `.hscript`, `.hsc` or `.hsx`.\n- Check the folder.\n- Open the **F2** console and read the error."),
   ("Missing images", "Check the sprite name in the XML matches the file name and folder.")],
  fix=[], faq=[("Where do I ask for help?", "The engine's community channels listed on its official site.")],
  done="Back to [your first mod](/codename-engine/install-codename-engine-and-first-mod/).")
