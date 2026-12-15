# Porting guides: Psych Engine -> V-Slice. FN = register an FNF tutorial.
PT = "Port from Psych Engine"

FN("psych-engine-vs-vslice-modding", "Psych Engine vs V-Slice modding: what changed and what maps to what", PT, "Beginner", 15,
  "A side-by-side map of mod folders, charts, characters, stages, weeks and scripts, so you know what to port and how.",
  ["The biggest differences between Psych Engine mods and V-Slice mods", "Where every Psych file ends up in V-Slice", "What does not port at all"],
  [("Two different mod systems", "**Psych Engine** is a community engine. Its mods are folders with a `pack.json`, loose JSON files and **Lua** scripts. **V-Slice** is the official Friday Night Funkin' 0.3 and later. Its mods use **Polymod**: a folder with `_polymod_meta.json`, JSON data files and **HScript** (`.hxc`) scripts. The ideas are very close (songs, weeks, characters, stages, events), so most data converts. The scripts are what take real work."),
   ("File map", "", """Psych Engine mod                          V-Slice mod
----------------------------------------  --------------------------------------------
pack.json, pack.png                       _polymod_meta.json, _polymod_icon.png
weeks/<week>.json                         data/levels/<level>.json
data/<song>/<song>[-diff].json            data/songs/<song>/<song>-chart.json
                                          data/songs/<song>/<song>-metadata.json
songs/<song>/Inst.ogg, Voices.ogg         songs/<song>/Inst.ogg, Voices-<character>.ogg
characters/<id>.json                      data/characters/<id>.json
stages/<id>.json + stage Lua/HX           data/stages/<id>.json
images/characters/*.png + .xml            images/characters/*.png + .xml (same sheets)
scripts/*.lua, custom_events/, ...        scripts/*.hxc (modules, scripted songs)
""", "text", "The sprite sheets (PNG plus XML) are the same Sparrow format in both, so your art carries straight over."),
   ("Concept map", "- **`mustHitSection` charts**: Psych flips notes per section. V-Slice uses fixed lanes: **0 to 3 are the player and 4 to 7 the opponent**, so notes must be remapped.\n- **One `Voices.ogg`**: V-Slice wants one vocal file per singer (`Voices-bf.ogg`, `Voices-dad.ogg`).\n- **`player1`, `player2`, `gfVersion`, `stage` in the chart**: these move into the song **metadata** (`playData.characters`, `playData.stage`).\n- **Week JSON**: becomes a **level** JSON, with a different layout for props and titles.\n- **Lua callbacks**: become methods of an HScript **module** that receives event objects.\n- **Psych-only features**: some have no direct V-Slice equivalent. See [what does not port](/fnf-modding/psych-features-without-vslice-equivalent/)."),
   ("Plan the port", "Do it in this order, testing after each step: 1. a clean mod folder with metadata, 2. characters, 3. one song and its chart, 4. stage, 5. week or level, 6. scripts. Or try a [converter](/fnf-modding/convert-a-psych-mod-with-a-converter/) first and fix what it misses.")],
  fix=[("My Psych mod does nothing when I drop it in V-Slice's mods folder", "V-Slice cannot read Psych's format. You need to convert it, by hand or with a converter."),
       ("Some Psych features seem to be missing in V-Slice", "V-Slice does not support everything Psych does (extra key counts and shaders, for example). Check the limits page before you start.")],
  faq=[("Can I use Psych Engine mods in V-Slice directly?", "No. They have to be converted to V-Slice's Polymod format. Charts, characters, stages and weeks can be converted fairly mechanically, while Lua scripts need to be rewritten as HScript."),
       ("Is V-Slice better than Psych Engine?", "They aim at different things. V-Slice is the official game with an official mod API. Psych Engine is a community engine with its own large mod ecosystem and features. Many creators keep both versions of a mod.")],
  done="A map for the whole port. Start with [your first V-Slice mod](/fnf-modding/make-your-first-vslice-mod/), then [convert characters](/fnf-modding/port-psych-characters-to-vslice/).")

FN("convert-a-psych-mod-with-a-converter", "Convert a Psych Engine mod to V-Slice with community converter tools", PT, "Beginner", 20,
  "Use an automatic converter for charts, characters, stages and weeks, then check and fix the result.",
  ["What converters do well and where they stop", "A safe workflow", "How to read the conversion report"],
  [("What exists", "Several community tools can convert a Psych Engine mod into a V-Slice mod. Some run in the browser with no upload, and some are Python scripts. They are unofficial and early, so treat their output as a **starting point**:\n\n- [Funkin Mod converter](https://github.com/BrenninhoTools/Funkin-Mod) (browser based, Psych and Codename to V-Slice).\n- [vslice-psych-converter](https://github.com/VenulousThyDuckulous/vslice-psych-converter) (browser based, both directions, writes a per-file report).\n- [FNFVSlice-Converter](https://github.com/panchitomanriquezxdxd/FNFVSlice-Converter) (Python, optional AI script translation).\n\nWe have not tested these tools. Read each project's page for the current instructions and limits, and check its licence."),
   ("What they usually convert", "- **Mod info**: `pack.json` becomes `_polymod_meta.json`.\n- **Songs**: charts become `-chart.json` and `-metadata.json`, with BPM, scroll speed, holds and common camera events, and audio renamed to V-Slice's naming.\n- **Characters, stages and weeks** become the V-Slice JSON formats, with positions estimated.\n- **Images and sounds** are copied.\n- **Lua scripts** are usually **not** converted properly. You get stubs with the original code kept in comments, or an automatic best-effort translation that needs review."),
   ("A safe workflow", "1. **Back up** the original mod. Never convert in place.\n2. Make a **zip** of the Psych mod and run it through the converter.\n3. Read the **report** (`CONVERSION-REPORT` or `report.md`). The rows marked stub, skipped or error are your to-do list.\n4. Copy the output folder into V-Slice's `mods` folder and start the game from a terminal to see [the log](/fnf-modding/fix-common-vslice-mod-errors/).\n5. Test **one song** end to end before touching the rest. Use F5 hot reload after each fix.\n6. Fix [character offsets](/fnf-modding/fix-character-offsets/) and stage positions in the editors."),
   ("Known weak spots", "Expect to fix by hand: stage positions and camera offsets (they are estimates), `singTime`, scripts, cutscenes and videos, shaders, custom menus, and any song that uses more than four keys. Voice tracks that were one combined `Voices.ogg` may be assigned to the player only.")],
  fix=[("The converted song has the notes on the wrong side", "The lane mapping was wrong for a section where `mustHitSection` was false. Compare with the [chart porting tutorial](/fnf-modding/port-psych-charts-to-vslice/) and report it to the tool's author."),
       ("The game says the mod is invalid", "Check `_polymod_meta.json` and the `api_version`. The converter may target an older game version, so set it to the version you run.")],
  done="A working starting point. Next: fix the pieces by hand, starting with [characters](/fnf-modding/port-psych-characters-to-vslice/).")

FN("port-psych-characters-to-vslice", "Port a Psych Engine character to V-Slice (field by field)", PT, "Intermediate", 25,
  "Convert the character JSON, animations and offsets by hand, or use our free converter tool.",
  ["How Psych and V-Slice character files differ", "A before and after example", "What to fix after converting"],
  [("Try the tool first", "Paste your Psych character JSON into the free [Psych to V-Slice character converter](/psych-to-vslice-character-converter/). It runs in your browser and outputs a V-Slice character file you can save as `data/characters/<id>.json`. The rest of this page explains each field, so you can check and fix the result."),
   ("Field map", "- Psych `image` (like `characters/BOYFRIEND`) becomes V-Slice `assetPath`. Both are relative to the `images` folder with no extension, and the PNG and XML sheet is the same.\n- Psych `scale` becomes `scale`.\n- Psych `healthicon` becomes `healthIcon.id`.\n- Psych `position` becomes the global `offsets`.\n- Psych `camera_position` becomes `cameraOffsets`.\n- Psych `no_antialiasing` becomes `isPixel`.\n- Psych `flip_x` becomes `flipX`.\n- Psych `sing_duration` becomes `singTime`. The units are not identical, so tune it.\n- Each Psych animation `anim` becomes `name`, `name` (the XML prefix) becomes `prefix`, `fps` becomes `frameRate`, `loop` becomes `looped`, `indices` becomes `frameIndices` and `offsets` stays `offsets`.\n- Psych `healthbar_colors` has no V-Slice equivalent."),
   ("Before and after", "A trimmed Psych character:", """{
  "image": "characters/MyChar",
  "scale": 1,
  "sing_duration": 4,
  "healthicon": "mychar",
  "position": [0, 0],
  "camera_position": [0, 0],
  "flip_x": false,
  "no_antialiasing": false,
  "healthbar_colors": [161, 161, 161],
  "animations": [
    { "anim": "idle", "name": "Idle", "fps": 24, "loop": false, "indices": [], "offsets": [0, 0] },
    { "anim": "singLEFT", "name": "Left", "fps": 24, "loop": false, "indices": [], "offsets": [5, -6] }
  ]
}
""", "JSON", "The same character in V-Slice format:"),
   ("The V-Slice version", "", """{
  "version": "1.0.0",
  "name": "mychar",
  "renderType": "sparrow",
  "assetPath": "characters/MyChar",
  "scale": 1,
  "singTime": 4.4,
  "healthIcon": { "id": "mychar" },
  "offsets": [0, 0],
  "cameraOffsets": [0, 0],
  "isPixel": false,
  "flipX": false,
  "startingAnimation": "idle",
  "animations": [
    { "name": "idle", "prefix": "Idle", "frameRate": 24, "looped": false, "offsets": [0, 0] },
    { "name": "singLEFT", "prefix": "Left", "frameRate": 24, "looped": false, "offsets": [5, -6] }
  ]
}
""", "JSON", "Also copy the health icon image to wherever your version of V-Slice expects icons, and name it to match `healthIcon.id`."),
   ("Fix it in the editor", "Psych and V-Slice position characters differently, so offsets and global position often need a nudge. Use the [Animation Editor](/fnf-modding/fix-character-offsets/) with onion skin, then F5 to check. For idle bops, Psych's `danceLeft` and `danceRight` carry over, and `-hold` and `-end` animations are V-Slice extras you can add later.")],
  fix=[("The character is in the wrong place on stage", "Global `offsets` and the stage's character `position` combine. Adjust the stage position first, then the character offsets."),
       ("Animations are missing", "The `prefix` must match the XML names. Psych's `name` field is the prefix, not Psych's `anim` field.")],
  done="A working V-Slice character. Next: [port stages](/fnf-modding/port-psych-stages-to-vslice/).")

FN("port-psych-stages-to-vslice", "Port a Psych Engine stage to V-Slice", PT, "Intermediate", 25,
  "Turn a Psych stage (JSON plus Lua sprites) into a V-Slice stage JSON with props and layers.",
  ["How Psych stages are built", "The V-Slice stage JSON", "Converting positions and layers"],
  [("How Psych builds a stage", "A Psych stage has a small JSON (`defaultZoom`, `isPixelStage`, positions for `boyfriend`, `girlfriend` and `opponent`, camera offsets) plus a **Lua or HScript** file that creates each background sprite with calls like `makeLuaSprite('bg', 'stageback', -600, -200)` and `addLuaSprite('bg', false)`. V-Slice moves all of this into **one JSON** where each sprite is a **prop**. This is easier to read, so a ported stage often becomes simpler."),
   ("Prop map", "For each Psych sprite call, add a prop:\n\n- the name (`'bg'`) becomes `name`\n- the image (`'stageback'`) becomes `assetPath`, usually under `stages/<stage>/` in `shared/images` or `images`\n- `-600, -200` becomes `position: [-600, -200]`\n- `setScrollFactor(0.9, 0.9)` becomes `scroll: [0.9, 0.9]`\n- `scaleObject` becomes `scale`\n- the order you add sprites, or `addLuaSprite(name, true)` for in front, becomes `zIndex` (higher is in front)"),
   ("The V-Slice stage JSON", "", """{
  "version": "1.0.1",
  "name": "My Ported Stage",
  "cameraZoom": 0.9,
  "props": [
    { "name": "stageback", "assetPath": "stages/mystage/stageback", "position": [-600, -200], "zIndex": 10, "scroll": [0.9, 0.9] },
    { "name": "stagefront", "assetPath": "stages/mystage/stagefront", "position": [-650, 600], "zIndex": 20, "scroll": [0.9, 0.9] }
  ],
  "characters": {
    "bf":  { "zIndex": 300, "position": [1000, 850], "cameraOffsets": [-100, -100] },
    "dad": { "zIndex": 200, "position": [300, 850],  "cameraOffsets": [150, -100] },
    "gf":  { "zIndex": 100, "position": [700, 800],  "cameraOffsets": [0, 0] }
  }
}
""", "JSON", "`defaultZoom` becomes `cameraZoom`. Save as `data/stages/<id>.json` and set the song's `playData.stage` to the ID."),
   ("The character position trap", "In Psych a character's position is its **top-left corner**. V-Slice positions refer to where the **feet** are (the bottom of the character). The conversion is: new y = old y + sprite height, and new x = old x + half the sprite width, using the frame size in the character's XML. Converters estimate this and flag it, so check each stage by eye and tune with F5."),
   ("Animated and scripted props", "Props that bop (a crowd, for example) use `animType`, an `animations` list and `danceEvery` in V-Slice. Anything that moves on a script, such as a train, needs a [script](/fnf-modding/hscript-basics/) that finds the prop by name.")],
  fix=[("The background is in front of the characters", "Raise the characters' `zIndex` or lower the prop's. Higher draws in front."),
       ("Everything is offset", "Your `position` values assumed Psych's top-left origin for characters. See the position note above.")],
  done="A stage that loads. Next: [charts](/fnf-modding/port-psych-charts-to-vslice/).")

FN("port-psych-charts-to-vslice", "Port a Psych Engine chart to V-Slice: lanes, BPM and audio", PT, "Intermediate", 25,
  "Understand how Psych's mustHitSection notes become V-Slice's fixed lanes, and where chart data goes.",
  ["Where chart data lives in each format", "The lane mapping", "Audio files and metadata"],
  [("Where things live", "A Psych chart is one JSON per difficulty (`data/<song>/<song>-hard.json`) holding everything: BPM, scroll speed, the characters, the stage and every section of notes. V-Slice splits this into **two files**: `<song>-chart.json` (notes, events and scroll speed per difficulty) and `<song>-metadata.json` (BPM and tempo changes, characters, stage, difficulties). So the characters and stage from Psych's `player1`, `player2`, `gfVersion` and `stage` fields go into `playData.characters` and `playData.stage` in the metadata. See the [metadata guide](/fnf-modding/song-metadata-json-explained/)."),
   ("The lane trap", "In Psych each section has `mustHitSection`. Note lanes `0 to 3` mean \"the side that is singing in this section\" and `4 to 7` mean \"the other side\". The meaning of a lane **flips** when `mustHitSection` flips. In V-Slice the lanes are fixed: **0 to 3 always belong to the player and 4 to 7 to the opponent**. To convert a note, check its section:\n\n- `mustHitSection` is **true**: lanes 0 to 3 stay player lanes, 4 to 7 stay opponent lanes.\n- `mustHitSection` is **false**: swap them, so 0 to 3 become opponent lanes (4 to 7) and 4 to 7 become player lanes (0 to 3).\n\nThis is the reason that converters exist: doing it by hand across hundreds of sections is slow.", """# conceptual lane conversion
def convert_lane(lane, must_hit):
    if must_hit:
        return lane                  # 0-3 player, 4-7 opponent
    return (lane + 4) % 8            # swap sides
""", "Python"),
   ("Try the free converter", "Paste a Psych chart into the free [Psych to V-Slice chart converter](/psych-to-vslice-chart-converter/). It does the lane remap above and writes the chart and metadata files. It does not convert events or custom note types."),
   ("Import into the Chart Editor", "The V-Slice Chart Editor can import charts from older versions, and community tools can write a V-Slice chart. After converting, open the song in the [Chart Editor](/fnf-modding/chart-a-custom-song/), check that the player's notes line up with the player's vocals and fix anything wrong. Save as `.fnfc` if you want to share it as one file."),
   ("Audio", "Psych uses `Inst.ogg` and a single `Voices.ogg`. V-Slice wants `Inst.ogg` and **one voices file per character**: `Voices-bf.ogg`, `Voices-dad.ogg`, and so on, and the metadata lists which belongs to whom in `playerVocals` and `opponentVocals`. If you only have a combined vocal track, use it as the player's track. Splitting it into two parts needs the original stems."),
   ("Events", "Common Psych events (camera follow, camera zoom, play animation, change BPM and scroll speed) have V-Slice equivalents as chart events. Custom Psych events with their own Lua need a V-Slice [script](/fnf-modding/psych-lua-to-hscript/).")],
  fix=[("Player and opponent notes are swapped for some sections", "The lane conversion ignored `mustHitSection` for those sections. Re-run the conversion or fix it in the Chart Editor."),
       ("The song starts out of sync", "BPM or the start offset did not convert. Check `timeChanges` in the metadata and any BPM-change events.")],
  done="A chart that plays correctly. Next: [weeks to levels](/fnf-modding/port-psych-weeks-to-vslice-levels/).")

FN("port-psych-weeks-to-vslice-levels", "Port a Psych week to a V-Slice level", PT, "Beginner", 15,
  "Convert the week JSON so your songs show up in Story Mode and Freeplay.",
  ["The week and level formats", "Field map", "Showing songs only in Freeplay"],
  [("Psych week", "A Psych week file is `weeks/<week>.json`, with fields such as `songs` (a list of song names, icons and colours), `weekCharacters`, `weekBackground`, `storyName`, `weekName`, `hideStoryMode` and `hideFreeplay`."),
   ("Try the tool", "Paste your week JSON into the free [Psych week to V-Slice level converter](/psych-to-vslice-week-converter/) for a starting level file."),
   ("V-Slice level", "The V-Slice equivalent is `data/levels/<level>.json`, shown in the [custom songs tutorial](/fnf-modding/add-a-custom-song/). The map:\n\n- `storyName` becomes `name`.\n- The song names in `songs` become the song IDs in `songs` (use the same IDs as the folders in `data/songs`).\n- `hideStoryMode: true` becomes `visible: false`, which keeps the songs in Freeplay only.\n- `weekCharacters` become `props` with their own spritesheets under `images/storymenu/props`.\n- The week image (`images/storymenu/<week>.png`) becomes the `titleAsset`.\n- The background colour is a hex string in `background`.", """{
  "version": "1.0.0",
  "name": "YOUR NEW WEEK",
  "titleAsset": "storymenu/titles/mylevel",
  "background": "#f9cf51",
  "songs": ["song-one", "song-two"],
  "visible": true,
  "props": []
}
"""),
   ("Songs outside a week", "A song only shows in V-Slice's Freeplay if it belongs to a level. For Psych songs that were in no week, create a level with `\"visible\": false` and list those songs. Converters do this automatically in a hidden level."),
   ("Week locks and ordering", "Psych had `weekBefore` and `startUnlocked`. Unlocking in V-Slice is handled by the game's own progress system, so you cannot port that directly.")],
  fix=[("My Psych week icons are missing", "Freeplay icons come from each character's `healthIcon`. Make sure the icon exists for the characters in the song."),
       ("The level does not appear", "Check the `visible` flag and that every ID in `songs` has a metadata file in `data/songs/<id>/`.")],
  done="Your songs can be found in the menus. Last big step: [scripts](/fnf-modding/psych-lua-to-hscript/).")

FN("psych-lua-to-hscript", "Convert Psych Engine Lua scripts to V-Slice HScript", PT, "Advanced", 30,
  "How Lua callbacks map to HScript module events, with a worked example and the limits to expect.",
  ["How Psych's Lua differs from V-Slice's HScript", "A callback map", "A worked example"],
  [("A rewrite, not a conversion", "Psych Lua uses helper functions like `makeLuaSprite` and `setProperty`. V-Slice HScript is real Haxe-like code that talks to the game's classes directly. There is no one-line translation, and automatic translators are best-effort. Plan to **rewrite** scripts, using the Lua as a spec. Start with the visual effects and leave rarely used scripts for later."),
   ("Callback map", "Common callbacks:\n\n- `onCreate` becomes `onCreate(event:ScriptEvent)`.\n- `onUpdate(elapsed)` becomes `onUpdate(event:UpdateScriptEvent)`.\n- `onSongStart` becomes `onSongStart(event:ScriptEvent)`.\n- `onBeatHit` and `curBeat` become `onBeatHit(event:SongTimeScriptEvent)` and `event.beat`.\n- `onStepHit` and `curStep` become `onStepHit(event:SongTimeScriptEvent)` and `event.step`.\n- `goodNoteHit` becomes `onNoteHit(event:HitNoteScriptEvent)`.\n- `onCountdownTick` becomes `onCountdownStep(event:CountdownScriptEvent)`.\n- `onEndSong` becomes `onSongEnd(event:ScriptEvent)`.\n\nConfirm event names and types in the [official docs](https://funkincrew.github.io/funkin-modding-docs/) for your game version, since they change. Custom chart events are written as scripted song-event classes rather than an `onEvent` callback."),
   ("Example: shake on the beat", "A Psych Lua script:", """function onBeatHit()
    if curBeat % 4 == 0 then
        cameraShake('game', 0.01, 0.1)
    end
end
""", "Lua", "The V-Slice module version:"),
   ("The HScript", "Save it as `scripts/ShakeModule.hxc`:", """import funkin.modding.module.Module;
import flixel.FlxG;

class ShakeModule extends Module
{
    public function new()
    {
        super('shakemodule', 1000);
    }

    public function onBeatHit(event:SongTimeScriptEvent)
    {
        if (event.beat % 4 == 0)
        {
            FlxG.camera.shake(0.01, 0.1);
        }
    }
}
""", "Haxe", "`FlxG.camera.shake(intensity, duration)` is plain HaxeFlixel, which is why a V-Slice script can use the whole Flixel API. If a module should only act in one song, check the current song in the callback or use a scripted song class."),
   ("Sprites and properties", "Psych's `makeLuaSprite` and `addLuaSprite` become `new FlxSprite(x, y)` and `PlayState.instance.add(sprite)`. `setProperty('x', v)` becomes assigning the field: `sprite.x = v`. For stage sprites, prefer a [stage prop](/fnf-modding/port-psych-stages-to-vslice/) in the JSON and look it up by name.")],
  fix=[("The module does nothing", "The file extension must be `.hxc` and the class name unique. Run the game from a terminal and read the log."),
       ("`event.beat` is null or errors", "The callback parameter type or name is wrong for your version. Check the official docs.")],
  faq=[("Can Psych Engine Lua scripts run in V-Slice?", "No. V-Slice uses HScript through Polymod. Lua scripts must be rewritten. Some community converters try to translate them automatically, but the results always need review.")],
  done="A script working in V-Slice. Read [what does not port](/fnf-modding/psych-features-without-vslice-equivalent/) for the things you may have to cut.")

FN("psych-features-without-vslice-equivalent", "Psych Engine features that do not port to V-Slice (and the workarounds)", PT, "Intermediate", 15,
  "A realistic list of what cannot be converted yet, based on what the community converter tools report.",
  ["Features that are skipped by converters", "What you can do instead"],
  [("Read this first", "V-Slice and Psych are different engines. Some Psych features exist because Psych was built to be extended. V-Slice is the official game, with a more focused mod API that grows with each version. This list reflects what community converters report as unsupported today. Check the [official docs](https://funkincrew.github.io/funkin-modding-docs/) because V-Slice adds support over time."),
   ("Usually not portable", "- **Shaders** written for Psych. V-Slice's custom shader support is still marked work in progress in the docs.\n- **Key counts other than four**, and extra strumlines.\n- **Custom states, substates and menus** written in Lua or HScript for Psych.\n- **Cutscenes and MP4 videos** (the V-Slice approach is different).\n- **`runHaxeCode` and heavy dynamic Lua.**\n- **Psych's Change Character event.**\n- **`healthbar_colors`**, since the V-Slice health bar uses another system.\n- **Note skins and splashes defined in Psych**: rebuild them as a [V-Slice note style](/fnf-modding/custom-note-style/).\n- **Animate-atlas characters** may need manual work.\n- **Week lock rules** (`weekBefore`)."),
   ("What to do instead", "- Rebuild note skins as **note styles**, and stage effects as stage props with scripts.\n- Replace video cutscenes with in-engine cutscenes or remove them from the V-Slice version.\n- Keep a separate Psych version of the mod for the features V-Slice lacks, and let players choose.\n- Watch the official docs and changelog, since V-Slice gains features regularly.")],
  fix=[("A converted script has TODO comments", "The converter left a note where it could not map a feature. Treat each TODO as a task and check for a V-Slice equivalent."),
       ("A feature I rely on is missing", "Ask in the community or the game's repository if it is planned, and keep your Psych version in the meantime.")],
  done="You know what to expect. Back to [Psych vs V-Slice at a glance](/fnf-modding/psych-engine-vs-vslice-modding/).")
