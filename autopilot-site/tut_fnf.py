# Friday Night Funkin' V-Slice modding tutorials. Written from the official Funkin' modding docs
# (funkincrew.github.io/funkin-modding-docs). F = register an FNF tutorial.
S, CC, SC = "Start here", "Custom content", "Scripting"

FN("make-your-first-vslice-mod", "Make your first Friday Night Funkin' V-Slice mod", S, "Beginner", 15,
  "Create a mod folder, add the metadata file and check that the game loads it.",
  ["What a V-Slice mod is made of", "The `_polymod_meta.json` file and every field in it", "How to confirm the game loaded your mod"],
  [("How mods work", "V-Slice (Friday Night Funkin' 0.3 and later) loads mods with a library called **Polymod**. A mod is just a **folder** inside the game's `mods` folder. It contains the files you want to change or add, plus one required file that describes the mod. A mod only needs to include the files it changes. Everything else comes from the base game. Mods can replace assets, add songs, characters and stages, and run scripts written in HScript."),
   ("Create the folder", "Find the game's `mods` folder (it sits with the game files; create it if it is missing) and make a new folder inside, for example `mymod`. Use a short name with no spaces. The layout you will grow into looks like this:", """mods/
  mymod/
    _polymod_meta.json        required
    data/                     JSON data: songs, characters, stages, levels
    images/ and shared/       sprites and spritesheets
    songs/                    song audio (.ogg)
    scripts/                  HScript files (.hxc)
""", "text", "Only `_polymod_meta.json` is required. Add the other folders as you need them."),
   ("The metadata file", "In the mod folder create a text file named exactly `_polymod_meta.json` (make sure it does not end in `.txt`). Use a code editor such as Visual Studio Code, because it highlights a misplaced comma:", """{
  "title": "My First Mod",
  "description": "A test mod for learning V-Slice modding.",
  "contributors": [
    { "name": "YourName" }
  ],
  "api_version": "0.8.0",
  "mod_version": "1.0.0",
  "license": "Apache-2.0"
}
""", "JSON", "`api_version` is the game version the mod was made for. Set it to the version you are running, and check the official docs for the current number. `mod_version` is your own version number. Optional fields are `homepage`, `dependencies` (mods that must load first or the mod fails) and `optionalDependencies`."),
   ("Check it loaded", "Start the game. To see exactly what happens, run it from a terminal or command prompt so the debug messages are printed. Look for lines like these:", """[INFO-] LOADING MOD - Done loading mod ../../../../example_mods/introMod
Mod loading complete. We loaded 5 / 5 mods.
""", "text", "Your new mod does nothing yet, because it contains no changes. The next tutorial adds one with [asset replacement](/fnf-modding/asset-replacement-and-hot-reload/).")],
  fix=[("The mod does not load", "Check the file is called `_polymod_meta.json` (underscore at the start, `.json` at the end, no hidden `.txt`), the JSON is valid (no trailing commas) and it sits directly in the mod folder, not a subfolder."),
       ("A missing-dependency error", "If you listed `dependencies`, those mods must be installed. Remove the field for a standalone mod.")],
  faq=[("Do V-Slice mods work with older versions of Friday Night Funkin'?", "Not directly. V-Slice mods use JSON data and Polymod, which are different from the older Psych Engine and Kade Engine mod formats. Mods made for older versions need to be ported."),
       ("Do I need to know how to code?", "No. Songs, characters, stages and levels are JSON files and images. Code (HScript) is only needed for custom behaviour.")],
  done="A mod folder the game recognises. Next: [asset replacement and hot reload](/fnf-modding/asset-replacement-and-hot-reload/).")

FN("asset-replacement-and-hot-reload", "Replace assets and test fast with hot reload", S, "Beginner", 15,
  "Swap a base-game image by matching its path, use F5 to reload, and understand load order.",
  ["How a file replaces a base-game asset", "Hot reloading with F5", "What happens when two mods change the same file"],
  [("Mirror the game's paths", "To replace an asset, put a file with the **same path and name** in your mod. When the game asks for an asset, Polymod checks the loaded mods first and uses their file instead. To replace Girlfriend's spritesheet:", """mods/
  mymod/
    shared/
      images/
        characters/
          GF_assets.png
          GF_assets.xml
    _polymod_meta.json
""", "text", "Both files matter: the `.png` sheet and the `.xml` that says where each frame is. If you change one, change the other to match."),
   ("Additions are different", "New files that do not exist in the base game are *added* but the game only uses them if something loads them. Songs, characters and stages have registries that load every file in a given folder, which is why custom songs just work when placed in the right folder. Do not try to put new files into the game's own `assets` folder: it does not work. Everything goes in your mod folder."),
   ("Hot reload", "Press **F5** while playing. The game dumps its cache, reloads all data from disk and restarts the current screen with your changes. Use it to adjust stage props, check character offsets and fix a script error without closing the game. This turns a 30-second restart into a 2-second one."),
   ("Load order", "Mods load alphabetically, with dependencies first. There is no menu option to change the order in the current version. Conflicts are decided **per file**: for each asset, the mod that loads last wins. If Mod A replaces Pico and Girlfriend, and Mod B replaces only Girlfriend and loads after Mod A, the player sees Pico from Mod A and Girlfriend from Mod B. If two mods fight, rename your mod folder so it sorts after the other, or use [append and merge](/fnf-modding/append-and-merge-files/).")],
  fix=[("My replacement does not show", "Check the path matches exactly, including capitalisation and the folder (`shared/images/...`). Press F5 after saving."),
       ("The sprite looks scrambled", "The `.xml` frame data no longer matches the `.png`. Export both together from the same tool.")],
  done="Quick edit-and-test. Next: [chart a custom song](/fnf-modding/chart-a-custom-song/).")

FN("chart-a-custom-song", "Chart a custom song with the in-game Chart Editor", CC, "Beginner", 25,
  "Open the Chart Editor, build a chart from your audio and export it as an .fnfc file.",
  ["Where the Chart Editor is", "What you need before charting", "What the exported .fnfc file contains"],
  [("What you need", "- An **instrumental** audio file (`Inst.ogg`).\n- One **vocals** file per singer, such as `Voices-bf.ogg` and `Voices-pico.ogg` (optional but common).\n- The **BPM** of the track, and the time the beat starts.\n\nUse OGG files. Export from your audio editor at a normal quality and keep the instrumental and vocals the same length so they stay in sync."),
   ("Open the Chart Editor", "From the main menu open the **Debug menu**, which is bound to the `~` key by default. Choose the Chart Editor. You can also set a \"Debug Chart\" key in the options menu and press it while playing a song to chart it. In the editor you can create a new chart from audio files, import a chart from an older version of the game, or build one from existing in-game chart data. Set the **song name**, the **characters** (player, opponent, girlfriend) and the **stage** in the `Metadata` toolbox *before* you start placing notes, so they are saved with the chart."),
   ("Save and unpack", "Saving packages everything into one **`.fnfc`** file containing the audio, notes and metadata. That is just a zip file with a different extension. To use the contents in a mod, rename `mychart.fnfc` to `mychart.zip` and extract it. You get:", """manifest.json
mychart-metadata.json
mychart-chart.json
Inst.ogg
Voices-bf.ogg
Voices-pico.ogg
""", "text", "The next tutorial shows exactly where each file goes. You can throw away `manifest.json`."),
   ("Charting tips", "Place a few notes first, play it back and adjust. Keep an eye on `scrollSpeed` per difficulty, since a speed that is comfortable on Easy feels slow on Hard. Save often, and keep the original `.fnfc` as a backup.")],
  fix=[("I cannot find the Debug menu", "Press `~` on the main menu. If your keyboard layout makes that awkward, set a key in the options menu."),
       ("The notes drift out of sync", "The BPM or the start offset is wrong. Check the `timeChanges` in the metadata and use the editor's offset settings.")],
  done="A chart ready to install. Next: [add the song to your mod](/fnf-modding/add-a-custom-song/).")

FN("add-a-custom-song", "Add a custom song and a Story Mode level", CC, "Beginner", 25,
  "Put the chart and audio in the right folders and create a level so the song shows up in the game.",
  ["The exact folder layout for a song", "How the game finds songs", "A level JSON so the song appears in Story Mode and Freeplay"],
  [("Folder layout", "From the unpacked `.fnfc`, put the **JSON** files in `data/songs/<songid>/` and the **audio** files in `songs/<songid>/`:", """mods/
  mymod/
    data/
      songs/
        mychart/
          mychart-metadata.json
          mychart-chart.json
    songs/
      mychart/
        Inst.ogg
        Voices-bf.ogg
        Voices-pico.ogg
    _polymod_meta.json
""", "text", "`<songid>` is the song's internal name. The game finds a song by looking for `<songid>/<songid>-metadata.json` under `data/songs`. Keep it lowercase with no spaces."),
   ("It will not appear yet", "A song only shows in Freeplay when it belongs to a **Story Mode level**. So you also need a level file. Create `data/levels/mylevel.json` (any internal name works):", """{
  "version": "1.0.0",
  "name": "MY WEEK",
  "titleAsset": "storymenu/titles/mylevel",
  "background": "#f9cf51",
  "songs": ["mychart"],
  "visible": true,
  "props": [
    {
      "assetPath": "storymenu/props/dad",
      "scale": 1.0,
      "offsets": [0, 0],
      "animations": [
        { "name": "idle", "prefix": "idle0", "frameRate": 24 }
      ]
    }
  ]
}
""", "JSON", "Fields: `name` is the title at the top right of the Story Menu; `titleAsset` is the title image relative to your `images` folder; `background` is a hex colour or an image path; `songs` is the list of song IDs; `visible: false` hides the week from Story Mode and leaves the songs in Freeplay only; `props` are the characters shown when the level is selected."),
   ("Assets for the level", "Put the title image in `images/storymenu/titles/mylevel.png`. Props go under `images/storymenu/props/`, with a spritesheet and XML like any other character. If you do not have art yet, copy the base game's props to start, and replace them later. Restart the game (or press F5) and your week appears in the Story Menu.")],
  fix=[("The song is not in Freeplay", "It is not part of any level. Add its ID to a level's `songs` list."),
       ("The chart loads but there is no sound", "The audio file names must match: `Inst.ogg` and `Voices-<character>.ogg`, inside `songs/<songid>/`. Check spelling and that the files are OGG.")],
  done="A playable custom song. Next: [understand the song metadata](/fnf-modding/song-metadata-json-explained/).")

FN("song-metadata-json-explained", "Song metadata JSON explained: BPM, characters, stage and difficulties", CC, "Intermediate", 20,
  "A field-by-field guide to the song metadata file the Chart Editor generates.",
  ["What each important field does", "How to change characters and stage by hand", "Variations, ratings and preview times"],
  [("Let the editor write it", "The Chart Editor generates `<songid>-metadata.json` for you, so you rarely start from scratch. This tutorial explains the fields so you can edit them by hand. The format changes between game versions, so treat this as a map and compare with a file your own game produced."),
   ("The main fields", "An example, with illustrative values:", """{
  "version": "2.2.4",
  "songName": "My Song",
  "artist": "You",
  "charter": "You",
  "divisions": 96,
  "looped": false,
  "timeFormat": "ms",
  "timeChanges": [
    { "t": 0, "bpm": 120, "n": 4, "d": 4 }
  ],
  "playData": {
    "songVariations": [],
    "difficulties": ["easy", "normal", "hard"],
    "characters": {
      "player": "bf",
      "girlfriend": "gf",
      "opponent": "dad",
      "instrumental": "",
      "playerVocals": ["bf"],
      "opponentVocals": ["dad"]
    },
    "stage": "mainStage",
    "noteStyle": "funkin",
    "ratings": { "easy": 1, "normal": 2, "hard": 3 },
    "previewStart": 0,
    "previewEnd": 15000
  }
}
""", "JSON", "Do not copy this file blindly. Use the one your Chart Editor wrote, and edit only the values."),
   ("What they mean", "- **`songName`, `artist`, `charter`**: shown in the UI and credits.\n- **`timeChanges`**: the tempo map. `t` is the time, `bpm` the tempo, `n` and `d` the time signature (4/4 by default). Add an entry for each tempo change.\n- **`playData.difficulties`**: which difficulties exist. Each needs notes in the chart file.\n- **`playData.characters`**: `player`, `girlfriend` and `opponent` are character IDs. `playerVocals` and `opponentVocals` name which `Voices-<id>.ogg` files belong to each side.\n- **`playData.stage`**: the stage ID. See [custom stages](/fnf-modding/custom-stage/).\n- **`noteStyle`**: the note skin. Default is `funkin`. See [note styles](/fnf-modding/custom-note-style/).\n- **`ratings`**: the difficulty rating (1 to 10) shown in Freeplay for each difficulty.\n- **`previewStart` and `previewEnd`**: the section of the song that plays in Freeplay, in milliseconds."),
   ("Change a character or stage", "To use a custom character, set its ID in `playData.characters.player` or `opponent`. To use a custom stage, set `playData.stage`. You can also pick both in the Chart Editor's `Metadata` toolbox before charting. If you edit a song that belongs to the base game or another mod, do not change their file. Use a [merge patch](/fnf-modding/append-and-merge-files/) from your own mod.")],
  fix=[("The game crashes on loading the song", "A field is missing or a character ID does not exist. Check the log for the name, and verify the character JSON exists in `data/characters`."),
       ("A difficulty is missing in Freeplay", "It is not in `difficulties`, or the chart file has no notes for it.")],
  done="Control over song data. Next: [add a character](/fnf-modding/custom-character/).")

FN("custom-character", "Make a custom character: JSON, animations and sprites", CC, "Intermediate", 30,
  "Create a character data file with idle and sing animations from a Sparrow spritesheet.",
  ["Spritesheet formats the game supports", "Every field in the character JSON", "Names of the special animations"],
  [("Spritesheet formats", "Characters are made from animation sheets. The game supports four render types:\n\n- **`sparrow`**: one PNG sheet plus an XML file with each frame's coordinates. Export from Adobe Animate or Flash CS6, or use a texture packer that writes the Starling/Sparrow format. This is the most common choice.\n- **`packer`**: one PNG sheet plus a TXT file of frame coordinates.\n- **`animateatlas`**: Adobe Animate texture atlas (two JSON files).\n- **`multisparrow`**: several Sparrow sheets combined into one character.\n\nPut the files in your mod's `images` folder (for example `images/characters/MyChar.png` and `MyChar.xml`)."),
   ("The data file", "Create `data/characters/mychar.json`. The file name is the character's ID. Using an existing ID replaces that character:", """{
  "version": "1.0.0",
  "name": "My Character",
  "renderType": "sparrow",
  "assetPath": "characters/MyChar",
  "startingAnimation": "idle",
  "singTime": 8.0,
  "danceEvery": 1,
  "isPixel": false,
  "flipX": false,
  "offsets": [0, 0],
  "healthIcon": { "id": "mychar", "scale": 1.0 },
  "animations": [
    { "name": "idle", "prefix": "Idle", "frameRate": 24, "offsets": [0, 0] },
    { "name": "singLEFT", "prefix": "Left", "looped": false, "offsets": [0, 0] },
    { "name": "singDOWN", "prefix": "Down", "looped": false, "offsets": [0, 0] },
    { "name": "singUP", "prefix": "Up", "looped": false, "offsets": [0, 0] },
    { "name": "singRIGHT", "prefix": "Right", "looped": false, "offsets": [0, 0] }
  ]
}
""", "JSON", "`assetPath` is relative to your `images` folder and has no extension. `prefix` is the animation name inside the spritesheet, without the frame number at the end."),
   ("Field guide", "- **`renderType`**: `sparrow`, `packer`, `animateatlas` or `multisparrow`.\n- **`scale`**: size multiplier (default 1). Marked as buggy in the official docs, so prefer exporting at the right size.\n- **`offsets` and `cameraOffsets`**: shift the character, and shift where the camera looks at them.\n- **`danceEvery`**: how often the idle plays, in beats. Higher is less often.\n- **`singTime`**: how many steps the character keeps singing after a note. Lower it if poses linger, raise it if the character snaps back to idle mid-note.\n- **`healthIcon`**: the icon id and scale. The icon image goes with your assets.\n- **`isPixel`**: turns off texture smoothing for pixel art.\n- **Animation fields**: `name`, `prefix`, `frameIndices` (use only some frames), `offsets`, `looped`, `flipX`/`flipY` and `frameRate` (default 24)."),
   ("Special animation names", "- `idle`: the default idle.\n- `danceLeft` and `danceRight`: an alternating idle pair that replaces `idle`.\n- `singLEFT`, `singDOWN`, `singUP`, `singRIGHT`: played for notes.\n- `singLEFTmiss` and the other `...miss` variants: played when the player misses.\n- `<name>-hold`: plays after the sing animation while a long note is held, usually looped.\n- `<name>-end`: plays after the sing animation, before returning to idle.\n\nOther names can be triggered from a script or a chart event.")],
  fix=[("The character is invisible", "Check `assetPath`, that the PNG and XML are named the same, and the `prefix` values exist in the XML. Open the XML and compare names."),
       ("Animations jump around", "Their offsets are not matched to the idle. See [fixing character offsets](/fnf-modding/fix-character-offsets/).")],
  done="A character the game can load. Next: [fix its offsets](/fnf-modding/fix-character-offsets/), then use it in a song by setting its ID in the song metadata.")

FN("fix-character-offsets", "Fix character animation offsets with the Animation Editor", CC, "Beginner", 15,
  "Line up every animation so the character does not jump when it changes pose.",
  ["Opening the Animation Editor", "Onion skin to compare poses", "Saving the character file"],
  [("Why offsets matter", "Each animation is drawn at a slightly different position. The `offsets` of each animation shift it so it lines up with the idle pose. Wrong offsets make the character slide or jump whenever it sings."),
   ("Use the editor", "1. From the main menu open the **Debug menu** (`~`) and choose **Animation Editor**.\n2. Press `2` for **Animation Mode**.\n3. Pick your character in the Character section of the box in the top left.\n4. Press `F` to toggle **Onion Skin**, which shows the previous animation half-transparent so you can align the current one against it. The editor lists the other controls.\n5. Press `Esc` to save the Character Data file."),
   ("Name the file yourself", "Because of a known bug in the docs' version, you must name the saved file with the character's ID and `.json` and put it in `data/characters`. Check the official docs in case this was fixed in your version."),
   ("Test", "Use [hot reload](/fnf-modding/asset-replacement-and-hot-reload/) (F5) to see the new offsets without restarting. Play through each animation, including the `miss` ones.")],
  fix=[("My changes do not stick", "The saved file must replace the one in `data/characters` with the correct ID name. Press F5 after copying."),
       ("The head jitters during hold notes", "The `-hold` animation has different offsets from the sing animation it follows. Align them with onion skin.")],
  done="Smooth character animation. Next: [a custom stage](/fnf-modding/custom-stage/).")

FN("custom-stage", "Make a custom stage: JSON props, layers and camera", CC, "Intermediate", 30,
  "Build a stage from background images and place the characters.",
  ["The stage JSON", "Props, layers and parallax", "Character positions and camera offsets"],
  [("Files", "Create `data/stages/mystage.json` (the file name is the stage ID) and put the images in `shared/images/`, ideally in a folder named after the stage, like `shared/images/stages/mystage/`."),
   ("The stage file", "", """{
  "version": "1.0.1",
  "name": "My Stage",
  "cameraZoom": 1.0,
  "props": [
    {
      "name": "background",
      "assetPath": "stages/mystage/bg",
      "position": [-300, -150],
      "zIndex": 10,
      "scale": [1, 1],
      "scroll": [0.9, 0.9]
    },
    {
      "name": "floor",
      "assetPath": "stages/mystage/floor",
      "position": [-300, 500],
      "zIndex": 20,
      "scroll": [1, 1]
    }
  ],
  "characters": {
    "bf":  { "zIndex": 300, "position": [900, 800], "scale": 1, "cameraOffsets": [-100, -100] },
    "dad": { "zIndex": 200, "position": [300, 800], "scale": 1, "cameraOffsets": [150, -100] },
    "gf":  { "zIndex": 100, "position": [700, 700], "scale": 1, "cameraOffsets": [0, 0] }
  }
}
""", "JSON", "`zIndex` is the layer order. Higher draws in front. Props have lower numbers than characters if they should be behind them."),
   ("Prop fields", "- **`name`**: unique internal name. A script can find a prop by name with `PlayState.instance.currentStage.getNamedProp(name)`.\n- **`assetPath`**: image path relative to the `images` folder, or a hex colour for a one-pixel square that `scale` can stretch into a flat colour background.\n- **`position`**: `[x, y]` in pixels.\n- **`scroll`**: how much the prop follows the camera. `[0, 0]` is fixed; values below 1 give a parallax look for far-away layers.\n- **`alpha`, `scale`, `isPixel`**: opacity, size and pixel-art smoothing.\n- **Animated props**: set `animType` to `sparrow` or `packer`, add an `animations` list and a `startingAnimation`, and use `danceEvery` to bop on the beat (0 means no bop)."),
   ("Use it in a song", "In the song's metadata JSON set `playData.stage` to your stage ID, or select the stage from the Chart Editor's `Metadata` toolbox. Press F5 to reload while adjusting positions.")],
  fix=[("The characters are in the wrong place", "`position` is relative to the stage, so move them in steps of 50 pixels and reload. The values in the base stages are a good guide."),
       ("A prop is hidden", "It has a lower `zIndex` than a bigger prop in front of it, or its `assetPath` is wrong.")],
  done="Your own location for a song. Next: [note styles](/fnf-modding/custom-note-style/).")

FN("custom-note-style", "Make a custom note style (skin) for V-Slice", CC, "Intermediate", 25,
  "Replace arrows, strumline, splashes and the countdown with your own note style.",
  ["Where note style files live", "The asset keys you can change", "Using the style in a song"],
  [("The file", "Create `data/notestyles/mystyle.json`. The base game's default is `funkin`. Image files can be anywhere in your mod as long as the JSON points to them. Start with a **fallback** to the default so anything you do not define still works:", """{
  "version": "1.0.0",
  "name": "My Note Style",
  "author": "YourName",
  "fallback": "funkin",
  "assets": {
    "note": {
      "assetPath": "mymod:notes",
      "scale": 1.0,
      "data": {
        "left":  { "prefix": "noteLeft" },
        "down":  { "prefix": "noteDown" },
        "up":    { "prefix": "noteUp" },
        "right": { "prefix": "noteRight" }
      }
    },
    "judgementSick": {
      "assetPath": "mymod:ui/sick",
      "scale": 0.65,
      "isPixel": false
    }
  }
}
""", "JSON", "Check the official docs for the exact `assetPath` format your version expects, since the base game uses prefixes like `shared:` and `default:` for its own assets."),
   ("What you can customise", "Under `assets` you can define: `note`, `holdNote`, `noteStrumline`, `noteSplash`, `holdNoteCover`, the four countdown images (`countdownThree`, `countdownTwo`, `countdownOne`, `countdownGo`, which can also set an `audioPath`), the four judgement popups (`judgementSick`, `judgementGood`, `judgementBad`, `judgementShit`) and the number sprites `comboNumber0` to `comboNumber9`. Each entry has `assetPath`, `scale`, `offsets`, `isPixel` and animation `data`. Splash and hold cover entries can also be turned off with `enabled`."),
   ("Use it", "Set `playData.noteStyle` in the song's metadata JSON to your style's ID. Reload with F5 and check the notes, the strumline and the combo popups. The `fallback` fills in anything you left out.")],
  fix=[("Notes are invisible", "The `prefix` names do not match the spritesheet XML, or `assetPath` is wrong. Compare against the XML."),
       ("Some parts are still the default look", "That is the `fallback` doing its job. Add entries for each element you want to change.")],
  done="A unique look for your song. Next: [append and merge files](/fnf-modding/append-and-merge-files/).")

FN("append-and-merge-files", "Append and merge files: edit other songs without replacing them", SC, "Intermediate", 20,
  "Use the `_append` and `_merge` folders so your mod can change base-game data and still work with other mods.",
  ["`_append` for text, CSV and simple JSON", "`_merge` with JSON Patch operations", "A real example: add a variation to a song"],
  [("Why not just replace the file?", "If your mod replaces a data file, it wins over every other mod that touches it, and it freezes the data at the version you copied. **Append** and **merge** make small, targeted changes instead, so several mods can coexist."),
   ("Append", "Put the file in `_append`, with a path that mirrors the target. For example `mods/mymod/_append/data/introText.txt` adds its contents to the end of the base `data/introText.txt`. For text files the lines are added to the end, for CSV and TSV the rows are added, and for JSON the new keys are added but existing top-level keys are **replaced entirely**, not combined."),
   ("Merge with JSON Patch", "For precise edits to JSON, put a **JSON Patch** file in `_merge`, again mirroring the target path. A patch is an array of operations. Each has an `op` (`add`, `remove`, `replace`, `move`, `copy` or `test`), a `path` and a `value`. If any operation fails, all changes to that file are reverted. For example, add a variation to an existing song's metadata:", """[
  { "op": "add", "path": "/playData/songVariations/-", "value": "erect" }
]
""", "JSON", "Save it as `mods/mymod/_merge/data/songs/mychart/mychart-metadata.json`. The `/-` at the end of the path appends to the end of an array."),
   ("More examples", "", """[
  { "op": "replace", "path": "/playData/characters/opponent", "value": "mychar" },
  { "op": "add", "path": "/playData/characters/girlfriend", "value": "gf" },
  { "op": "add", "path": "/playData/difficulties/-", "value": "nightmare" }
]
""", "JSON", "Paths are slash-separated property names or zero-based array positions. See the [JSON Patch](https://jsonpatch.com/) site for the full list of operations.")],
  fix=[("My patch does nothing", "The `_merge` path must mirror the target exactly, and a single failed operation (a wrong path) cancels the whole file. Check the debug log."),
       ("My JSON append wiped out other values", "Appended JSON replaces whole top-level keys. Use `_merge` with `add` for finer control.")],
  done="Mod-friendly changes. Next: [song variations](/fnf-modding/song-variations/).")

FN("song-variations", "Song variations: erect remixes and alternate versions", CC, "Intermediate", 20,
  "Add an Erect-style remix or a character swap as a variation of an existing song.",
  ["What variations are", "The file names a variation needs", "Registering the variation in metadata"],
  [("What a variation is", "A variation is a group of difficulties that share metadata such as BPM, artist, charter, stage, characters and audio. If a remix needs a different tempo, other vocals or its own events, it has to be a variation. The base game's DadBattle has three: the default, Erect and Pico."),
   ("File names", "Make the remix's chart, metadata and audio, then add the variation ID (here `erect`) to each name:", """data/songs/mychart/mychart-metadata-erect.json
data/songs/mychart/mychart-chart-erect.json
songs/mychart/Inst-erect.ogg
songs/mychart/Voices-bf-erect.ogg
songs/mychart/Voices-pico-erect.ogg
""", "text", "JSON files go in `data/songs/<songid>/` and OGG files go in `songs/<songid>/`."),
   ("Register it", "For a song from your own mod, add the ID to `playData.songVariations` in its metadata:", """"songVariations": ["erect"]
""", "JSON", "For a song from the base game or another mod, do not edit its file. Add a [merge patch](/fnf-modding/append-and-merge-files/) in `_merge/data/songs/<songid>/<songid>-metadata.json` that appends `\"erect\"` to `/playData/songVariations`."),
   ("Character remixes", "If the remix uses a different player character, add that character to the `ownedCharacters` list of your custom playable character so the variation appears for them.")],
  fix=[("The variation does not show", "The ID in `songVariations` must match the suffix in the file names exactly, and every variation needs both a metadata and a chart file."),
       ("The audio does not play", "Check that `Inst-<variation>.ogg` and the `Voices-<character>-<variation>.ogg` files are in `songs/<songid>/`.")],
  done="More content from one song. Next: [your first HScript](/fnf-modding/hscript-basics/).")

FN("hscript-basics", "HScript basics: scripted songs and modules for V-Slice", SC, "Advanced", 25,
  "Write your first .hxc script to run custom code in a song or on game events.",
  ["What HScript is and where scripts go", "A scripted song class", "A module that reacts to game events"],
  [("What HScript is", "HScript is an interpreted language used by Polymod. It is extremely close to Haxe, which the game is written in, and it can reach almost all the game's classes and variables. The game finds files with the **`.hxc`** extension, interprets them and runs them at run time. The base game itself uses scripts for animations, cutscenes and stage props. Put your scripts under a `scripts` folder, for example `mods/mymod/scripts/`."),
   ("Rules to know", "- Every scripted class needs a **unique name**. Duplicate class names across or inside mods cause one copy to be ignored.\n- Private variables are accessible.\n- Some classes are blocked, and `abstract` and `abstract enum` types cannot be used directly. Use the underlying value instead.\n- Import each game class you use, such as `import funkin.play.PlayState;`.\n- Press **F5** to reload after a change. A script error shows in the log."),
   ("A scripted song", "A scripted song class extends `Song` and passes the song ID to the base constructor. It runs once, when the game loads. Put it in `scripts/songs/`:", """import funkin.play.song.Song;

class MyScriptedSong extends Song
{
    public function new()
    {
        super('mychart');
    }

    // add override functions here to change how the song behaves
}
""", "Haxe", "Check the official [Scripted Songs](https://funkincrew.github.io/funkin-modding-docs/21-scripted-classes/21-01-scripted-songs.html) page for the functions you can override in your game version."),
   ("A module", "A module is a script that stays active and listens to game events such as the song starting or a note being hit. Its constructor takes an ID and a priority (lower runs earlier). A minimal module that logs an event:", """import funkin.modding.module.Module;
import funkin.play.PlayState;

class MyModule extends Module
{
    public function new()
    {
        super('mymodule', 1000);
    }

    public function onSongStart(event:ScriptEvent)
    {
        trace('The song started!');
    }
}
""", "Haxe", "Event names and types differ between versions, so confirm them in the official docs before relying on them. Call `event.cancel()` to cancel a cancelable event.")],
  fix=[("My script does nothing", "Check the extension is `.hxc`, the class name is unique and the file is inside your mod. Run the game from a terminal and read the log for a script error."),
       ("`Class not found`", "You forgot an `import` line for a class you used, or the class is blocked for scripts.")],
  faq=[("Is HScript the same as Lua in Psych Engine?", "No. V-Slice does not use the older Lua or HScript mod formats from Psych Engine. It uses Polymod with `.hxc` scripts and JSON data.")],
  done="You can run your own code. For the data side of modding, see [song metadata](/fnf-modding/song-metadata-json-explained/).")

FN("playable-character-requirements", "Playable characters in V-Slice: what you need to make one", CC, "Advanced", 20,
  "A checklist of every asset and data file a full playable character needs in V-Slice.",
  ["The assets a playable character needs", "The data file and its fields", "A realistic plan so you do not stall"],
  [("It is a big project", "A playable character is more than a character sprite. V-Slice's Character Select, Freeplay and Results screens each need their own art and animation. Plan it as a series of small steps."),
   ("Assets checklist", "- A [custom character](/fnf-modding/custom-character/) with the singing animations.\n- At least one [custom song](/fnf-modding/add-a-custom-song/) using the character, with an instrumental and split vocal tracks (new, or a variation of an existing song).\n- A **Character Select icon**: a pixel icon, a static image or a Sparrow sheet.\n- A **nametag**: one static image. The pixellation effect is added by the game.\n- **Character Select animations**: an Adobe Animate texture atlas with unlock, idle, slide in, slide out, select and deselect animations, plus a version of Girlfriend for the left side.\n- **Freeplay animations**: a texture atlas with leaping in, idle, confirm and moving to Character Select (idle and cartoon animations are optional).\n- A **Freeplay style** and backing card. Boyfriend's can be used as a fallback.\n- **Results screen** animations for each rank (Loss, Good, Great, Excellent, Perfect, Perfect Gold) and optional music for each rank."),
   ("The data file", "A player data file lists the characters this player owns and how they appear on each screen. Its main fields are `version`, `name`, `ownedCharacters`, `showUnownedChars`, `unlocked`, `freeplayStyle`, `freeplayDJ`, `charSelect` and `results`. The structure of each section follows the base game's Pico file. Read the official [Creating a Playable Character](https://funkincrew.github.io/funkin-modding-docs/05-custom-playable-characters/05-02-creating-a-playable-character.html) page and copy a base-game file as a template."),
   ("A realistic plan", "1. Make the normal character and one song.\n2. Make the Character Select icon and nametag.\n3. Reuse Boyfriend's assets as placeholders for Freeplay and Results.\n4. Replace the placeholders one at a time, testing with F5 after each.")],
  fix=[("The character does not appear in Character Select", "Check `ownedCharacters`, and that `unlocked` is true in the data file."),
       ("Freeplay crashes", "A required Freeplay asset is missing. Use Boyfriend's as a fallback until yours is ready.")],
  done="A plan for your biggest mod. Next: [fix common modding errors](/fnf-modding/fix-common-vslice-mod-errors/).")

FN("fix-common-vslice-mod-errors", "Fix common V-Slice mod errors: mod not loading, song missing and more", S, "Beginner", 10,
  "A checklist for the problems almost every V-Slice modder hits.",
  ["How to read the debug log", "The mistakes behind most broken mods"],
  [("Read the log", "Start the game from a terminal or command prompt. The messages show whether Polymod loaded your mod (`LOADING MOD - Done loading mod ...`) and the exact file and line when something is wrong. Most problems are explained in the log, so read it before you guess."),
   ("The checklist", "- **Mod not listed or loaded**: the file must be named `_polymod_meta.json`, sit in the mod's root folder and be valid JSON. A single trailing comma breaks it. Paste it into a [JSON formatter](/json-formatter/) to check.\n- **Wrong `api_version`**: set it to the game version you run.\n- **Song missing from Freeplay**: it must be in the `songs` list of a **level** file in `data/levels/`.\n- **No audio**: files must be `Inst.ogg` and `Voices-<character>.ogg`, in `songs/<songid>/`, and OGG format.\n- **Chart does not load**: the data files must be in `data/songs/<songid>/` and named `<songid>-metadata.json` and `<songid>-chart.json`.\n- **Character invisible**: wrong `assetPath`, or `prefix` values that do not exist in the XML.\n- **Replacement not applied**: path or capitalisation differs from the base game, or another mod loads later and replaces the same file.\n- **Script ignored**: wrong extension (it must be `.hxc`) or a duplicate class name.\n- **Changes not showing**: press **F5**, or restart the game."),
   ("Make a clean test", "If nothing works, temporarily remove your other mods. Then add a mod with only `_polymod_meta.json` and check the log. Add one change at a time.")],
  fix=[("It worked and then broke after a game update", "The data formats change between versions. Check the migration notes in the official docs and update your `api_version`."),
       ("A crash with a long error", "Look for the first line mentioning your mod's files. The last lines are usually just consequences.")],
  done="A reliable way to find the cause. Back to [your first mod](/fnf-modding/make-your-first-vslice-mod/).")
