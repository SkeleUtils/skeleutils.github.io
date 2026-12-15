# More V-Slice (Friday Night Funkin' base game) tutorials. Grounded in the official modding docs.
# FN = register tutorial. Facts we could not verify are hedged in the text.
S3, CC3, SC3, RF, RL, MG = "Start here", "Custom content", "Scripting", "Reference", "Release and share", "Migration"

FN("add-a-custom-sticker-pack", "Make a custom sticker pack for V-Slice (base game)", CC3, "Intermediate", 20,
  "Create a sticker pack data file and the sticker images that fill the screen in transitions.",
  ["Where sticker pack files live", "Every field in a sticker pack file", "How big sticker images should be"],
  [("What sticker packs are", "In the V-Slice base game, the stickers that cover the screen when you leave Freeplay or finish a song come from a **sticker pack**. A pack is a small JSON file that lists image paths. You can add your own pack in a mod."),
   ("Create the data file", "Make a JSON file in `data/stickerpacks/` inside your mod. The base game's own default pack is `assets/data/stickerpacks/default.json`, so look at it for the exact current shape.", """{
  "version": "1.0.0",
  "name": "My Sticker Pack",
  "artist": "YourName",
  "stickers": [
    "myStickers/sticker1",
    "myStickers/sticker2",
    "myStickers/sticker3"
  ]
}
""", "JSON", "`version` is the file format version, leave it at `1.0.0`. `name` is the readable name shown in places like the Chart Editor. The official page names the credit field `author` in the text but `artist` in its example, so use the key in the current default pack. `stickers` is a list of asset paths written as strings. You cannot set scale, offsets, smoothing or animations here."),
   ("Make the images", "Stickers are plain images. Base game stickers are about **300 x 300 pixels**. Save yours as PNG with a transparent background and put them where the paths in your list point (the default pack uses paths like `transitionSwag/stickers-set-1/bfSticker1`, which is a path inside the game's image folders without the `.png`).", None, None, "Make at least a few different stickers, because the game picks from the list and a single repeated image looks dull."),
   ("Test it", "Start the game, then press **F5** to hot reload after changes. If your pack does not appear, run the game from a terminal and read the messages. A wrong image path or a trailing comma in the JSON are the usual causes.")],
  fix=[("My pack does not show up", "Check the file is in `data/stickerpacks/` and ends in `.json`. Paste it into the [JSON formatter](/json-formatter/) to find syntax errors."),
       ("Stickers are blurry or huge", "Stickers cannot be scaled in the pack file. Resize the image itself to roughly 300 x 300.")],
  faq=[("Can I animate stickers?", "No. The pack format only lists image paths. There are no animation or scale fields."), ("Is the sticker system the same in every version?", "No. The sticker system was rewritten in 0.6.0 and again in 0.6.3, so follow the official docs for your version.")],
  done="A custom sticker pack. Next, [add a custom song](/fnf-modding/add-a-custom-song/) to see it in action.")

FN("use-a-note-style-in-a-song", "Use a custom note style in a V-Slice song", CC3, "Beginner", 8,
  "Point a song at your note style so its arrows use your skin.",
  ["Two ways to apply a note style", "The exact metadata key", "How to confirm it worked"],
  [("Before you start", "You need a note style file first. If you have not made one, follow [make a custom note style](/fnf-modding/custom-note-style/). Then you tell each song which style to use."),
   ("Method 1: new chart in the Chart Editor", "When you start a new chart, choose your style in the **Notestyle** box in the Metadata toolbox *before* you start charting."),
   ("Method 2: edit the metadata file", "For an existing song open its metadata file and look inside `playData` for the `noteStyle` key:", """{
  "playData": {
    "noteStyle": "mystyle"
  }
}
""", "JSON", "Only the relevant part is shown. Keep the rest of the file as it is. The value is the id of your note style."),
   ("Test", "Keep the note style and chart in your mod folder, start the game and play the song. Use **F5** to hot reload.")],
  fix=[("The arrows did not change", "Check the id matches your note style file name exactly, including case, and that the song you play is the one you edited (variations have their own metadata files).")],
  faq=[("Can different songs use different styles?", "Yes. The style is set per song in its metadata, so every song can use its own.")],
  done="A song with its own arrows. See [song variations](/fnf-modding/song-variations/) if you also have an erect version.")

FN("migrate-vslice-mod-0-5-0-to-0-6-3", "Update a V-Slice mod from 0.5.0 to 0.6.3 (checklist)", MG, "Intermediate", 12,
  "The four changes that break mods when moving to 0.6.3, with the exact code changes.",
  ["Why mods stop loading after an update", "The video library change", "The options menu change", "What changed with stickers"],
  [("Bump the api_version", "Mods will not load unless the `api_version` in `_polymod_meta.json` is **at least 0.6.3**. Open the file and change it:", """{
  "api_version": "0.6.3"
}
""", "JSON", "Only change it after you check the rest of this list, because the number tells the game that the mod was made for that version."),
   ("Video scripts: hxCodec became hxvlc", "If your mod plays video from HScript, the video library changed. Built-in cutscenes should not break, so this only matters for mods that call the library directly. Change the import, the callback and the play call:", """// before (0.5.0)
import hxcodec.flixel.FlxVideoSprite;
video.bitmap.onTextureSetup.add(() -> { /* ... */ });
video.play(videoPath);

// after (0.6.3)
import hxvlc.flixel.FlxVideoSprite;
video.bitmap.onFormatSetup.add(() -> { /* ... */ });
if (video.load(videoPath)) video.play();
""", "haxe"),
   ("Options menu pages moved", "The `pages` list now lives in its own class:", """// before
var preferencesPage = currentState.pages.get("preferences");

// after
var preferencesPage = currentState.optionsCodex.pages.get("preferences");
""", "haxe"),
   ("Stickers", "The sticker system was rewritten in 0.6.0 and again in 0.6.3. If your mod has a sticker pack, rebuild it by following [make a custom sticker pack](/fnf-modding/add-a-custom-sticker-pack/) and the official sticker page."),
   ("Test", "Start the game from a terminal, watch the log for errors, and use **F5** to reload after each fix.")],
  fix=[("My mod no longer appears in the mod list", "Check `api_version` first. A mod with a value below the minimum is not loaded.")],
  faq=[("Do I need to change my songs and characters?", "The official migration page lists only the four changes above for this step. Test everything anyway.")],
  done="A mod updated for 0.6.3. If you are on an older version, do the 0.1.0 to 0.5.0 migration in the official docs first.")

FN("how-to-update-a-vslice-mod-after-a-game-update", "How to update a V-Slice mod after a game update", MG, "Beginner", 10,
  "A repeatable routine that finds breakage quickly every time the game updates.",
  ["A safe update routine", "Where the real changes are listed", "How to keep old versions working"],
  [("Why mods break", "V-Slice is under active development, so file formats and scripting functions can change between versions. Your mod's `api_version` says which game version it was built for, and the game can refuse mods that are too old."),
   ("Step 1: read the migration page", "The official modding docs have a **Migration** chapter with a page for each jump, for example 0.1.0 to 0.5.0 and 0.5.0 to 0.6.3. Read the page for your jump before you change anything. See the [0.5.0 to 0.6.3 checklist](/fnf-modding/migrate-vslice-mod-0-5-0-to-0-6-3/) for an example."),
   ("Step 2: back up, then bump the version", "Copy your mod folder first. Then update `api_version` in `_polymod_meta.json` and raise your own `mod_version`.", """{
  "api_version": "0.6.3",
  "mod_version": "1.1.0"
}
""", "JSON"),
   ("Step 3: run and read the log", "Start the game from a terminal. Errors name the file that failed. Fix one error, press **F5** to hot reload and look again."),
   ("Step 4: test every feature", "Play each song, open each character and stage, and open any menu your scripts touch. Script errors only show up when the script runs.")],
  fix=[("Everything worked yesterday and breaks today", "You probably updated the game. Compare with the migration page for your version jump.")],
  faq=[("Can one mod support several game versions?", "Not reliably. Keep a separate release for each game version and say which in the download name.")],
  done="A routine you can reuse. Also see [fix common V-Slice mod errors](/fnf-modding/fix-common-vslice-mod-errors/).")

FN("vslice-mod-folder-structure-cheat-sheet", "V-Slice mod folder structure cheat sheet (base game)", RF, "Beginner", 6,
  "Where every kind of file goes in a V-Slice mod, on one page.",
  ["The top-level folders", "Which JSON goes where", "Where audio and scripts go"],
  [("The big picture", "A V-Slice mod is a folder in `mods/`. It mirrors the base game's `assets` folder, so a file in the same path as a base game file **replaces** it, and a file with a new name **adds** something. Only `_polymod_meta.json` is required.", """mods/
  mymod/
    _polymod_meta.json
    data/
      songs/<id>/<id>-metadata.json
      songs/<id>/<id>-chart.json
      levels/<level>.json
      characters/<id>.json
      stages/<id>.json
      notestyles/<id>.json
      stickerpacks/<id>.json
    songs/<id>/Inst.ogg
    songs/<id>/Voices-<char>.ogg
    images/                 sprites and sheets
    scripts/                .hxc HScript files
""", "text"),
   ("What each data folder does", "- **songs**: the metadata file describes the song, the chart file holds the notes.\n- **levels**: a song only appears in Freeplay if a level file lists it.\n- **characters**: animations, offsets and render type for one character.\n- **stages**: props, characters positions, z index and scroll.\n- **notestyles**: the look of the arrows.\n- **stickerpacks**: transition stickers."),
   ("Audio and images", "Song audio is `.ogg`. The instrumental is `Inst.ogg` and each vocal track is `Voices-<character>.ogg`. Variations use their own names, for example `Inst-erect.ogg`. Sprite sheets are a PNG plus a matching XML file in the Sparrow format."),
   ("Scripts", "HScript files end in `.hxc` and are loaded automatically. See [HScript basics](/fnf-modding/hscript-basics/).")],
  fix=[("My file is ignored", "Check the path matches the structure exactly. A file in the wrong folder is silently skipped.")],
  faq=[("Do I need all those folders?", "No. Create only the folders you use.")],
  done="Keep this page open while you build. Start with [your first mod](/fnf-modding/make-your-first-vslice-mod/).")

FN("mod-load-order-and-dependencies", "V-Slice mod load order and dependencies explained", RF, "Intermediate", 8,
  "Which mod wins when two change the same file, and how to make one mod need another.",
  ["The load order rule", "How a dependency is declared", "How to avoid two mods fighting"],
  [("The rule", "Mods are loaded in **alphabetical order** by folder name. If two mods contain the same file, the **last one loaded wins**, per file. Mods that another mod depends on are loaded first."),
   ("Declaring a dependency", "In `_polymod_meta.json` add a `dependencies` object. The mod will not load if the dependency is missing. Use `optionalDependencies` for mods that only improve yours when present.", """{
  "title": "My Add-on",
  "dependencies": {
    "basemod": "*"
  },
  "optionalDependencies": {
    "othermod": "*"
  }
}
""", "JSON", "The key is the other mod's folder or id and the value is a version rule. Check the official docs for the exact version syntax your game version supports."),
   ("Avoid conflicts", "If two mods replace the same whole file, only one wins. Use the `_append` and `_merge` files (see [append and merge](/fnf-modding/append-and-merge-files/)) so each mod adds its own changes instead of replacing the file."),
   ("Control order with names", "If you must force an order and have no dependency, rename the folder so it sorts later. For example `zz-fixes` loads after `mymod`.")],
  fix=[("My change has no effect when another mod is installed", "The other mod loads later and replaces your file. Use `_merge` instead of replacing the file.")],
  faq=[("Is the order case sensitive?", "Do not rely on case. Use lowercase folder names to stay predictable.")],
  done="Mods that coexist. Next: [package and release your mod](/fnf-modding/package-and-release-a-vslice-mod/).")

FN("package-and-release-a-vslice-mod", "Package and release a V-Slice mod", RL, "Beginner", 10,
  "Zip the mod properly, write a short readme and share it so people can install it in one step.",
  ["What goes in the zip", "A readme that stops support questions", "Version numbers"],
  [("Clean the folder", "Delete backup files, work-in-progress art (`.psd`, `.kra`) and anything the mod does not use. Keep only the files the game loads."),
   ("Zip the mod folder", "Zip the **mod folder itself** so that unzipping into `mods/` gives `mods/mymod/_polymod_meta.json`. A common mistake is zipping the contents, which dumps files loose into `mods/`."),
   ("Set the metadata", "Fill `title`, `description`, `contributors`, `license` and `mod_version`. Raise `mod_version` for every release.", """{
  "title": "My Mod",
  "description": "Three new songs and a new opponent.",
  "contributors": [ { "name": "YourName" } ],
  "api_version": "0.6.3",
  "mod_version": "1.0.0",
  "license": "CC-BY-4.0"
}
""", "JSON"),
   ("Write the readme", "State: the game version it needs, how to install (drop the folder into `mods`), what it adds, credits, and the license. List any dependencies."),
   ("Where to share", "Mod sites such as GameBanana and community Discords are where players look. Read the rules of each site, and credit every artist and musician whose work you used. Get permission before you use someone else's songs or art.")],
  fix=[("People say the mod does nothing", "Most often they unzipped it into the wrong folder or run a game version that does not match your `api_version`. Say both clearly in the readme.")],
  faq=[("Which license should I use?", "That is your choice. Pick one that fits what you want others to do with your files, and keep third-party assets under their own terms.")],
  done="A release people can install. Run the [pre-release checklist](/fnf-modding/vslice-mod-release-checklist/) first.")

FN("vslice-mod-release-checklist", "V-Slice mod release checklist", RL, "Beginner", 5,
  "Twenty checks to run before you upload a mod.",
  ["The checks that catch the most bugs"],
  [("Metadata", "- `api_version` matches the game version you tested.\n- `mod_version` is raised.\n- Dependencies are listed.\n- Contributors and license are filled in."),
   ("Songs and charts", "- Each song plays start to finish.\n- Voices stay in sync after a pause and restart.\n- Each song is listed in a level file so it appears in Freeplay.\n- Every difficulty you list actually exists."),
   ("Characters and stages", "- Every animation plays and the character returns to idle.\n- Offsets look right in all four directions.\n- The stage loads with no missing images."),
   ("Files", "- No unused files in the zip.\n- Folder names have no spaces.\n- Run the game from a terminal and confirm there are no red errors on load."),
   ("Credit and rights", "- Everything you did not make is credited.\n- You have permission for any song or art you use.")],
  fix=[], faq=[("Do I need to test on a clean install?", "It is a good idea. Install only your mod and its dependencies in a fresh copy of the game and play through.")],
  done="Ready to share. Use [package and release](/fnf-modding/package-and-release-a-vslice-mod/).")

FN("export-song-audio-for-vslice", "Export song audio for V-Slice: Inst and Voices OGG files", CC3, "Beginner", 12,
  "Prepare the instrumental and vocal tracks as OGG files that the game and Chart Editor accept.",
  ["The file names V-Slice expects", "How to export OGG for free", "How to fix timing offsets"],
  [("File names", "Inside `songs/<songid>/` use `Inst.ogg` for the instrumental and `Voices-<character>.ogg` for each vocal track, for example `Voices-bf.ogg` and `Voices-dad.ogg`. Variations use their own names such as `Inst-erect.ogg`."),
   ("Export with Audacity", "[Audacity](https://www.audacityteam.org/) is free. Open the track, choose **File, Export, Export as OGG** and keep the quality around 5 to 7. Make the instrumental and vocals the **same length** and start at the same moment, so they stay in sync."),
   ("Keep the start clean", "Trim silence at the start so the first beat is where the chart expects it. Do not add random silence to line things up, change the offset instead."),
   ("Fix a sync problem", "If notes feel early or late, the audio has an offset. Look for an offset value in the song's metadata file (check the official docs for the current field name) or re-export the audio with the silence trimmed. Test with **F5** hot reload."),
   ("Mind the size", "OGG files are small, but a long song with several vocal tracks adds up. Use mono for vocals if file size matters.")],
  fix=[("There is no sound in the Chart Editor", "Check the file names exactly. `Inst.ogg` is case sensitive on some systems and the folder must match the song id."),
       ("Vocals drift out of sync", "The files have different lengths or sample rates. Export both from the same project with the same settings.")],
  faq=[("Can I use MP3?", "The game uses OGG for songs. Convert MP3 to OGG first. You can do it in your browser with the [audio converter](/audio-converter/).")],
  done="Audio the game can load. Now [chart a custom song](/fnf-modding/chart-a-custom-song/).")

FN("sparrow-spritesheets-for-vslice-characters", "Sparrow spritesheets for V-Slice characters", CC3, "Intermediate", 14,
  "How the PNG and XML pair works and how to name animation frames so the character JSON can find them.",
  ["What a Sparrow sheet is", "How prefixes connect to the character file", "Common naming mistakes"],
  [("The format", "A **Sparrow** sheet is a PNG with all the frames packed together plus an XML file that lists where each frame is and what it is called. Animate CC (Flash), TexturePacker and community tools can export it. In a character JSON, `renderType` is set to `sparrow` for this format."),
   ("Frame names become prefixes", "Frames are named like `BF idle dance0000`, `BF idle dance0001`. The part before the number is the **prefix**. In the character JSON, each animation's `prefix` must match that text exactly:", """{
  "renderType": "sparrow",
  "assetPath": "characters/mychar",
  "animations": [
    { "name": "idle", "prefix": "BF idle dance", "frameRate": 24, "looped": false, "offsets": [0, 0] },
    { "name": "singLEFT", "prefix": "BF NOTE LEFT", "frameRate": 24, "looped": false, "offsets": [5, -6] }
  ]
}
""", "JSON", "Only part of the file is shown. See [make a custom character](/fnf-modding/custom-character/) for a complete one."),
   ("Use frame indices", "If one set of frames contains several animations, use `frameIndices` to pick frames, for example `[0, 1, 2, 3]`, instead of exporting separate sets."),
   ("Check the files", "Open the XML in a text editor and confirm the prefix text. Case and spaces matter. The PNG and XML must share the same base name (`mychar.png` and `mychar.xml`)."),
   ("Other render types", "The character file also supports `packer`, `animateatlas` and `multisparrow`. Use the official character docs when you need them.")],
  fix=[("My character is invisible", "The `assetPath` does not match the PNG location, or the PNG and XML names differ."),
       ("The animation never plays", "The `prefix` does not match any frame name in the XML. Copy it from the XML.")],
  faq=[("Do I need Animate CC?", "No. Any tool that exports a Sparrow PNG and XML works.")],
  done="A sheet the game can read. Then [fix offsets](/fnf-modding/fix-character-offsets/).")

FN("character-json-reference-vslice", "V-Slice character JSON reference", RF, "Intermediate", 8,
  "What each field in a character file does, with a table-free explanation you can scan.",
  ["Every common field in one place"],
  [("Where the file lives", "`data/characters/<id>.json`. The id is the file name without `.json`."),
   ("The fields", "- **`renderType`**: `sparrow`, `packer`, `animateatlas` or `multisparrow`.\n- **`assetPath`**: where the sprite sheet is.\n- **`animations`**: a list of animations with `name`, `prefix`, `frameRate`, `looped`, `offsets` and optional `frameIndices`.\n- **`offsets`**: the position of the whole character in the world.\n- **`cameraOffsets`**: where the camera looks relative to the character.\n- **`singTime`**: how long the character holds a sing pose.\n- **`danceEvery`**: how many beats between idle dances.\n- **`scale`, `flipX`, `isPixel`**: size, mirroring and pixel art smoothing."),
   ("Check the current names", "Field names can change between game versions, so compare with the official [character data docs](https://funkincrew.github.io/funkin-modding-docs/) and with a base game character file. See the [Psych to V-Slice character converter](/psych-to-vslice-character-converter/) if you are porting.")],
  fix=[("A field has no effect", "It may be misspelled or from another version. Compare with a base game character file.")],
  faq=[("Where do I find a base game character to copy?", "The base game's `assets/data/characters` folder holds them. Copy one as a template and rename.")],
  done="Keep this open while editing. See [make a custom character](/fnf-modding/custom-character/).")

FN("stage-json-reference-vslice", "V-Slice stage JSON reference", RF, "Intermediate", 8,
  "The parts of a stage file: props, characters, layers, scroll and camera zoom.",
  ["The main sections of a stage file", "How layering works"],
  [("Where the file lives", "`data/stages/<id>.json`. Reference the id from a song's metadata."),
   ("The sections", "- **props**: images in the scene, each with a position, scale, `scroll` factor and `zIndex`.\n- **characters**: where the player, opponent and girlfriend stand.\n- **cameraZoom**: how zoomed in the camera starts.\n- **zIndex**: higher numbers are drawn on top.\n- **scroll**: how much a prop moves with the camera. Lower values look further away."),
   ("Build up in layers", "Add the background first, then midground props with a slightly higher scroll, then foreground props. Test after each addition with **F5**."),
   ("Compare with the base game", "Open a base game stage file and copy its structure. See [make a custom stage](/fnf-modding/custom-stage/) for the full walkthrough.")],
  fix=[("My prop is behind the background", "Raise its `zIndex`."), ("The scene looks too far away or too close", "Adjust `cameraZoom`.")],
  faq=[("Can a stage have animated props?", "Yes, props can use animated sprite sheets. Check the official stage docs for the fields your version supports.")],
  done="You know where each stage field lives. Next [custom stage](/fnf-modding/custom-stage/).")

FN("why-is-my-song-not-in-freeplay", "Why is my V-Slice song not in Freeplay?", CC3, "Beginner", 6,
  "The short checklist that fixes a missing song.",
  ["The rule that hides songs", "How to list a song in a level file", "Other causes"],
  [("The rule", "A song only appears in Freeplay if it is listed in a **level** file in `data/levels/`. Having the chart and metadata is not enough."),
   ("Add it to a level", "Open or create a level JSON and add the song id to its songs list. See [add a custom song](/fnf-modding/add-a-custom-song/) for the full file."),
   ("Other causes", "- The `id` does not match the folder name of the song.\n- The metadata or chart file has a JSON syntax error. Paste it into the [JSON formatter](/json-formatter/).\n- The audio is missing or named wrong.\n- The mod failed to load. Check `api_version`."),
   ("Reload", "Press **F5** to hot reload or restart the game.")],
  fix=[("It shows in the Chart Editor but not Freeplay", "That is the level file rule above.")],
  faq=[("Is the Story Mode list separate?", "Story Mode uses the level's song list, in order.")],
  done="Your song is visible. Next: [song metadata JSON explained](/fnf-modding/song-metadata-json-explained/).")

FN("scripted-module-basics", "Scripted modules in V-Slice: a first module", SC3, "Advanced", 15,
  "Write a module that runs your own code while the game runs.",
  ["What a module is", "The class and super call", "Where the file goes"],
  [("What a module is", "A **module** is an HScript class that extends `Module`. The game loads it and calls its functions when things happen, such as a state change. Modules are the main way to add global behaviour in V-Slice mods."),
   ("The file", "Create `scripts/MyModule.hxc`. The class registers itself with an id and a priority in its constructor:", """import funkin.modding.module.Module;

class MyModule extends Module
{
  public function new()
  {
    super('MyModule', 1);
  }
}
""", "haxe", "The first value is the module id and the second is its priority (lower or higher runs first, check the official docs for the current order). The official docs mark parts of the module system as work in progress, so expect changes."),
   ("Add behaviour", "Override functions from the `Module` class, such as update or state change callbacks. Look up the exact function names for your game version in the official scripted modules page before writing them, because they differ between versions."),
   ("Debug", "Run the game from a terminal. A script with a syntax error prints the file and line. Use **F5** to reload.")],
  fix=[("My module never runs", "The file must be in `scripts/`, end in `.hxc`, and the class must call `super` with an id.")],
  faq=[("Is HScript the same as Haxe?", "It is a Haxe-like scripting language. Most simple Haxe works, but not everything.")],
  done="A module that loads. Read [HScript basics](/fnf-modding/hscript-basics/) next.")

FN("scripted-song-class", "Scripted songs in V-Slice: run code during one song", SC3, "Advanced", 12,
  "Attach an HScript class to a single song for cutscenes and effects.",
  ["How a scripted song differs from a module", "The class and the song id"],
  [("Song scripts", "A **scripted song** is an HScript class that extends `Song` and is tied to one song id. Use it for effects that belong to one song only, such as a camera move or a custom intro."),
   ("The file", "Create `scripts/songs/MySong.hxc`:", """import funkin.play.song.Song;

class MySong extends Song
{
  public function new()
  {
    super('mysong');
  }
}
""", "haxe", "The id inside `super(...)` must match your song id exactly."),
   ("Add behaviour", "Add the functions you need from the song class. The set of callbacks depends on your game version, so confirm them in the official scripted classes page."),
   ("Test", "Play the song after **F5**. Errors in the script are printed in the terminal.")],
  fix=[("It runs for every song", "You probably wrote a module instead. A song class is tied to one id.")],
  faq=[("Can one script serve several songs?", "Make one class per song, and put shared code in a module.")],
  done="Per-song scripting. See also [scripted modules](/fnf-modding/scripted-module-basics/).")

FN("fix-json-errors-in-vslice-mods", "Fix JSON errors in V-Slice mods", SC3, "Beginner", 8,
  "The five JSON mistakes that make a mod fail, and a fast way to find them.",
  ["The usual JSON mistakes", "How to find the line", "How to prevent them"],
  [("Why JSON breaks mods", "Almost every V-Slice data file is JSON. One misplaced comma and the file is rejected, so the song, character or stage vanishes."),
   ("The five mistakes", "1. A **trailing comma** after the last item.\n2. A **missing comma** between items.\n3. **Single quotes** instead of double quotes.\n4. **Comments** (`//`), which JSON does not allow.\n5. A missing closing `}` or `]`."),
   ("Find them", "Paste the file into the [JSON formatter](/json-formatter/). It reports the line of the first error. Fix that one and check again, because one error can hide others."),
   ("A broken and a fixed example", "Broken:", """{
  "name": "My Song",
  "tags": ["a", "b",],
}
""", "text", "Fixed:"),
   ("Fixed version", "The same file with both trailing commas removed:", """{
  "name": "My Song",
  "tags": ["a", "b"]
}
""", "JSON"),
   ("Prevent them", "Edit in a code editor with JSON checking, such as Visual Studio Code, which underlines errors as you type.")],
  fix=[("The formatter says it is valid but the game still fails", "The JSON is fine but a field name or value is wrong for your game version. Compare with a base game file.")],
  faq=[("Can I put notes in a JSON file?", "No. Keep notes in a separate readme.")],
  done="Cleaner files. See [fix common V-Slice mod errors](/fnf-modding/fix-common-vslice-mod-errors/).")

FN("vslice-modding-glossary", "V-Slice modding glossary: Polymod, HScript, Sparrow and more", RF, "Beginner", 6,
  "Plain-English meanings of the words you meet in V-Slice modding.",
  ["The twenty terms that confuse beginners"],
  [("Core terms", "- **V-Slice**: the official Friday Night Funkin' version from 0.3 onward, also called the base game.\n- **Polymod**: the library that loads mods.\n- **HScript**: the Haxe-like scripting language for mods; files end in `.hxc`.\n- **Module**: a script class that extends `Module`.\n- **Level**: a Story Mode week and Freeplay group, defined in `data/levels`.\n- **Variation**: another version of a song, such as an erect remix."),
   ("Data terms", "- **Chart**: the notes of a song.\n- **Metadata**: song info such as BPM, name and artist.\n- **`.fnfc`**: a zip that bundles chart, metadata and audio for sharing.\n- **Sparrow**: a sprite sheet format (PNG plus XML).\n- **Prefix**: the text before the frame number in a Sparrow frame name.\n- **Offsets**: x and y shifts for an animation or character.\n- **`_append` and `_merge`**: files that patch another JSON file instead of replacing it."),
   ("Workflow terms", "- **Hot reload**: press F5 to reload mod files without restarting.\n- **`api_version`**: the game version a mod was made for.\n- **Chart Editor**: opened from the Debug menu (press the tilde key).")],
  fix=[], faq=[("Is a mod the same as an add-on?", "In practice yes. Both are folders loaded by Polymod.")],
  done="Back to learning: [your first V-Slice mod](/fnf-modding/make-your-first-vslice-mod/).")

FN("play-video-cutscenes-in-vslice-hscript", "Play a video in a V-Slice mod with HScript (hxvlc)", SC3, "Advanced", 12,
  "Load and play a video file from a script using the hxvlc library used since 0.6.3.",
  ["The current video library", "The load and play call"],
  [("Which library", "Since 0.6.3 the game uses **hxvlc** for video. Older code used hxCodec. If you update an old script, see the [0.5.0 to 0.6.3 checklist](/fnf-modding/migrate-vslice-mod-0-5-0-to-0-6-3/)."),
   ("Load and play", "The play call first loads the file and only plays if it loaded:", """import hxvlc.flixel.FlxVideoSprite;

var video = new FlxVideoSprite();
if (video.load(videoPath)) video.play();
""", "haxe", "`videoPath` is the path of your video file. Add the sprite to the state so it is displayed, and check the official scripting docs for the right place to do that in your script type. Use an MP4 file with common codecs for the best chance of playing."),
   ("Format hook", "The format callback is named `onFormatSetup` in the new library (it was `onTextureSetup` before).")],
  fix=[("The video does not show", "The sprite was created but not added to the state, or the file path is wrong.")],
  faq=[("Do built-in cutscenes need changes?", "The official migration page says built-in cutscenes should not break.")],
  done="Video in a script. Keep the official docs open as this part of the game changes.")

FN("custom-health-icons-vslice", "Custom health icons for a V-Slice character", CC3, "Beginner", 8,
  "Make the icon that sits on the health bar and link it from the character file.",
  ["Icon basics", "How the character file points to the icon"],
  [("What an icon is", "The health icon is a small image with two or more faces (normal and losing) that shows near the health bar. Many modders make it as a single PNG with the frames side by side."),
   ("Make the image", "Draw each face on the same size square. Base game icons are small squares, so open one from the base game's files and copy its size and layout before you draw. Save as PNG with transparency."),
   ("Link it", "The character file holds the health icon id. After a conversion with the [Psych to V-Slice character converter](/psych-to-vslice-character-converter/), the icon appears in the `healthIcon` block.", """{
  "healthIcon": {
    "id": "mychar"
  }
}
""", "JSON", "The icon file name must match the id. Look at a base game character file for the exact current shape, and the official docs for where icon images go."),
   ("Test", "Play a song with the character and watch the icon change as the health moves.")],
  fix=[("The icon is missing", "The id and the file name do not match, or the file is in the wrong folder.")],
  faq=[("Do I need three frames?", "Follow the base game icon layout you copied. Using the same layout is safest.")],
  done="A custom icon. Back to [make a custom character](/fnf-modding/custom-character/).")

FN("add-a-character-to-a-freeplay-level-vslice", "Add a new level to Story Mode in V-Slice", CC3, "Intermediate", 15,
  "Create a level file so your week appears with its songs in Story Mode and Freeplay.",
  ["What a level file does", "The parts of a level"],
  [("What a level is", "A **level** is one week in Story Mode and a group of songs in Freeplay. It is a JSON file in `data/levels/`."),
   ("What goes in it", "A level file contains a title, a list of song ids, the images used in the Story Mode menu (title graphic and background) and the props shown on the menu. Copy a base game level as a template and change one thing at a time. Field names depend on your game version, so compare with the official docs."),
   ("Make the images", "Create the title graphic and background to match the base game's image sizes. Start by copying a base game level's images and drawing over them."),
   ("Test", "Press **F5**, open Story Mode and look for your level. Any JSON error in the level file hides it, so check it with the [JSON formatter](/json-formatter/).")],
  fix=[("My level does not show", "Syntax error or wrong folder. Songs listed must also exist.")],
  faq=[("Can one level hold several songs?", "Yes. A level lists its songs in order.")],
  done="A visible level. See [why my song is not in Freeplay](/fnf-modding/why-is-my-song-not-in-freeplay/).")

FN("hot-reload-and-debug-workflow-vslice", "Fast V-Slice modding workflow: hot reload, logs and the Debug menu", S3, "Beginner", 8,
  "The setup that cuts the time between editing and testing.",
  ["F5 hot reload", "Reading the log", "The Debug menu and Chart Editor"],
  [("Hot reload", "Press **F5** in the game to reload mods without a restart. Use it after every file change."),
   ("Run from a terminal", "Start the game from a terminal or command prompt so errors and mod load messages print. Look for `LOADING MOD` and the final `Mod loading complete` line."),
   ("Debug menu", "Press the tilde key (`~`) to open the Debug menu. The **Chart Editor** is opened from there."),
   ("A good loop", "Change one file, press F5, test, repeat. Small steps make errors easy to locate.")],
  fix=[("F5 does nothing", "You may be in a state that does not support it, or an error stopped the reload. Check the log.")],
  faq=[("Do I need to restart for new files?", "Usually F5 picks them up. Restart if the log shows an error or the game state looks stuck.")],
  done="A faster loop. Start with [your first mod](/fnf-modding/make-your-first-vslice-mod/).")

FN("vslice-modding-faq-and-limits", "V-Slice modding FAQ: what you can and cannot change", RF, "Beginner", 6,
  "Quick answers to the questions beginners ask most.",
  ["Common questions with direct answers"],
  [("What can I change?", "Assets, songs, characters, stages, note styles, levels, sticker packs and menus through scripts."),
   ("What is hard?", "Anything that needs the game's source code. Scripted modules cover a lot, but not everything."),
   ("Do I need to know Haxe?", "Not to start. Songs, characters and stages are JSON and images. HScript is only needed for custom behaviour."),
   ("Is it legal?", "Mods are a normal part of the game's community. Follow the game's license and credit all assets you use. Do not redistribute the base game files in your mod."),
   ("Where do I get help?", "Read the official docs first, then the community Discord for the game.")],
  fix=[], faq=[("Is this site official?", "No. It is not affiliated with the Funkin' Crew.")],
  done="Start with [your first mod](/fnf-modding/make-your-first-vslice-mod/).")
