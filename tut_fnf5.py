# More V-Slice (base game) tutorials, grounded in the official modding docs pages (sticker packs, merging, variations, levels, note styles, playable characters, migration, logs).
CC5, RF5, MG5, SC5 = "Custom content", "Reference", "Migration", "Scripting"

FN("jsonpatch-cheat-sheet-for-vslice-mods", "JSON Patch cheat sheet for V-Slice mods (add, replace, remove, test)", RF5, "Intermediate", 10,
  "The six patch operations, the path syntax and what happens when one fails.",
  ["The six operations", "How paths work", "What happens if a patch fails"],
  [("Where patches go", "A patch file lives under your mod's `_merge` folder and mirrors the path of the file it changes. For example, to patch `data/songs/mysong/mysong-metadata.json`, create `mods/mymod/_merge/data/songs/mysong/mysong-metadata.json`. The file is a JSON array of operations."),
   ("The operations", "- **add**: insert a value (needs `value`).\n- **replace**: overwrite an existing value (needs `value`).\n- **remove**: delete a value (only `path`).\n- **move** and **copy**: take a value from another path (need `from`).\n- **test**: check that a value equals something. If the test fails, the whole patch file is rejected."),
   ("An example", "This patch changes the opponent, adds a girlfriend, inserts and appends difficulties:", """[
  { "op": "replace", "path": "/playData/characters/opponent", "value": "monster" },
  { "op": "add", "path": "/playData/characters/girlfriend", "value": "nene" },
  { "op": "add", "path": "/playData/difficulties/1", "value": "funky" },
  { "op": "add", "path": "/playData/difficulties/-", "value": "expert" }
]
""", "JSON", "In a path, each property name or array index (starting at 0) is preceded by a slash. A final `-` means **end of the array**."),
   ("Failure", "If **any** operation in a patch file fails, **all** changes from that file are reverted. So when a patch seems to do nothing, check each path exists. Patches from older versions (0.4.1 and earlier) use a different format and must be rewritten."),
   ("More power", "The official docs also say a path can be a JSONPath string for filtering logic. Read the docs page before relying on it.")],
  fix=[("My patch has no effect", "A path is wrong, so the whole file was rolled back. Test one operation at a time."),
       ("Replace fails", "`replace` needs the key to exist already. Use `add` to create a new key.")],
  faq=[("Is this the same as _append?", "No. Append adds entries to a list file. Merge edits inside one JSON file. See [append and merge](/fnf-modding/append-and-merge-files/).")],
  done="Use it: [change an existing song with a patch](/fnf-modding/change-an-existing-song-with-json-patch/).")

FN("change-an-existing-song-with-json-patch", "Change a base game song without replacing it (JSON Patch)", CC5, "Intermediate", 12,
  "Swap the opponent, stage or add a difficulty to a song that is already in the game.",
  ["Why patch instead of replace", "A working patch", "How to check it"],
  [("The idea", "If you copy a base game metadata file and edit it, your mod conflicts with every other mod that touches that song. A **JSON Patch** changes only what you name, so mods can stack. See the [cheat sheet](/fnf-modding/jsonpatch-cheat-sheet-for-vslice-mods/)."),
   ("Make the file", "Mirror the original path inside `_merge`. For a song with the id `mysong`:", """mods/mymod/_merge/data/songs/mysong/mysong-metadata.json
""", "text"),
   ("The patch", "Put an array of operations in that file. This one changes the stage and the opponent (you can find the key names in the song's own metadata, under `playData`):", """[
  { "op": "replace", "path": "/playData/stage", "value": "mystage" },
  { "op": "replace", "path": "/playData/characters/opponent", "value": "mychar" }
]
""", "JSON"),
   ("Check", "Start the game from a terminal. Open the song. If it still looks the same, the path in the patch does not match a real key, so the whole file was reverted.")],
  fix=[("It still shows the old stage", "Your mod loads before another mod that also patches it, or the path is wrong. Test with only your mod.")],
  faq=[("Does the song keep its variations?", "Yes. Only the keys you patch change.")],
  done="Related: [add a variation to an existing song](/fnf-modding/add-a-variation-to-an-existing-base-game-song/).")

FN("add-a-variation-to-an-existing-base-game-song", "Add a variation (like an erect remix) to a base game song", CC5, "Intermediate", 15,
  "Ship a remix of an existing song without touching its original files.",
  ["The files a remix needs", "How to rename them", "How to register the variation with a patch"],
  [("What you need", "An instrumental OGG, vocal OGGs (one per playable character if it is a character remix), a metadata JSON and a chart JSON for the remix."),
   ("Rename with the variation id", "Add the variation id to each file name. For an `erect` remix of `mysong`:", """songs/mysong/Inst-erect.ogg
songs/mysong/Voices-bf-erect.ogg
songs/mysong/Voices-dad-erect.ogg
data/songs/mysong/mysong-metadata-erect.json
data/songs/mysong/mysong-chart-erect.json
""", "text", "Audio goes in `songs/<song>/` and the JSON files in `data/songs/<song>/`, inside your mod folder. Check the exact voice file names against how the base song names its own."),
   ("Register it", "For a song from your own mod, add the id to `songVariations` in the metadata (create the key if missing). For a base game song **do not edit the original**. Add a patch instead at `_merge/data/songs/mysong/mysong-metadata.json`:", """[
  { "op": "add", "path": "/playData/songVariations/-", "value": "erect" }
]
""", "JSON"),
   ("Finish", "Start the game and the variation should appear. If it is a character remix, the remix's playable character must also be listed in your custom character's owned characters, see [playable character requirements](/fnf-modding/playable-character-requirements/).")],
  fix=[("The variation does not appear", "The id in `songVariations` does not match the file name suffix, or the patch path was wrong.")],
  faq=[("Do I copy the original chart?", "No. The variation has its own chart and metadata. The original stays untouched.")],
  done="See also [song variations](/fnf-modding/song-variations/).")

FN("modify-an-existing-sticker-pack", "Modify an existing sticker pack in V-Slice with a JSON Patch", CC5, "Intermediate", 8,
  "Add your own stickers to Boyfriend's standard pack without replacing the file.",
  ["Where the patch goes", "The patch itself"],
  [("Where", "Sticker packs are JSON files in `data/stickerpacks/`. To add to Boyfriend's standard pack, create the patch at:", """mods/mymod/_merge/data/stickerpacks/standard-bf.json
""", "text", "To change a different pack, use that pack's file name instead."),
   ("The patch", "Append an asset path to the end of the sticker list:", """[
  { "op": "add", "path": "/stickers/-", "value": "path/to/custom/sticker" }
]
""", "JSON", "The official docs say a patch can also remove stickers, but give no example. Use `remove` with the index of the sticker in the list. See the [cheat sheet](/fnf-modding/jsonpatch-cheat-sheet-for-vslice-mods/)."),
   ("Add the image", "Put your sticker PNG at the path you wrote, inside your mod's images folder. Aim for about 300 x 300 like the base ones. Read [make a custom sticker pack](/fnf-modding/add-a-custom-sticker-pack/) for the full pack format.")],
  fix=[("My sticker never appears", "The path does not point to a real image, or another sticker pack is chosen. See [how the game picks a pack](/fnf-modding/choose-which-sticker-pack-a-song-uses/).")],
  faq=[("Why patch rather than replace?", "Replacing the whole file removes the base stickers and conflicts with other mods.")],
  done="Next: [choose which pack a song uses](/fnf-modding/choose-which-sticker-pack-a-song-uses/).")

FN("choose-which-sticker-pack-a-song-uses", "Choose which sticker pack a song or character uses in V-Slice", CC5, "Intermediate", 8,
  "How the game decides which stickers to show, and how to override it.",
  ["The order the game checks", "How to set a pack for a song", "How to set one for a character"],
  [("The order", "When a sticker transition starts, the game checks, in this order: 1. the **song's** sticker pack, 2. the **playable character's** sticker pack, 3. the `default` pack. The `default` pack shows only Boyfriend."),
   ("Set it for a song", "Set `playData.stickerPack` in the song's metadata. For a song from the base game or another mod, use a [JSON Patch](/fnf-modding/jsonpatch-cheat-sheet-for-vslice-mods/):", """[
  { "op": "add", "path": "/playData/stickerPack", "value": "mypack" }
]
""", "JSON"),
   ("Set it for a character", "Playable characters have a `stickerPack` setting. For example Boyfriend uses `standard-bf`. You can set it on your own playable character, or change another character's pack with a patch."),
   ("Debug", "If you only ever see Boyfriend stickers, neither the song nor the character defines a pack, so the game used `default`. Define one of them.")],
  fix=[("Only Boyfriend stickers show", "No song or character pack is set, so the `default` pack is used.")],
  faq=[("Which wins, song or character?", "The song's pack is checked first.")],
  done="Related: [make a sticker pack](/fnf-modding/add-a-custom-sticker-pack/).")

FN("level-json-reference-vslice", "V-Slice level JSON reference: every field explained", RF5, "Beginner", 8,
  "What each field in a Story Mode level file does.",
  ["The fields", "Where the files go", "Visible versus Freeplay-only"],
  [("Where", "Level files are JSON files in `data/levels/` with any internal name. The game reads **every** file in that folder at startup to build the Story Menu and then the Freeplay Menu. Do not name a level the same as a base game week or another mod's week, or they overlap."),
   ("The fields", "- **`version`**: level data format version. Keep it at `1.0.0`.\n- **`name`**: the display name at the top right of the Story Menu.\n- **`titleAsset`**: path to the level title image, relative to your mod's `images` folder (for example in `images/storymenu/titles/`).\n- **`background`**: a color code or an image path relative to `images`.\n- **`songs`**: the song ids in the level.\n- **`visible`**: whether the level shows in the Story Menu.\n- **`props`**: the characters shown on the menu when the level is selected."),
   ("Visible and Freeplay", "Set `visible` to `false` to hide the level from the Story Menu. Its songs **still appear in Freeplay**. That is the way to add Freeplay-only songs."),
   ("Files you need", "Songs in `songs/`, chart and metadata in `data/songs/<chart>/` and the title image in `images/storymenu/titles/`.")],
  fix=[("My level is missing", "A JSON error in the file hides it. Use the [JSON formatter](/json-formatter/).")],
  faq=[("Do I need props?", "No. The list can be empty, but the menu looks bare without characters.")],
  done="Next: [level props](/fnf-modding/story-menu-props-in-a-level/).")

FN("story-menu-props-in-a-level", "Story Menu props in a V-Slice level: show your characters", CC5, "Intermediate", 10,
  "Add the dancing characters shown above a level in the Story Menu.",
  ["What a prop is", "The prop fields", "Tips"],
  [("What a prop is", "A **prop** is a character sprite shown on the Story Menu when your level is selected. Each prop has an `assetPath`, a `scale`, `offsets` and `animations`."),
   ("The fields", "- **`assetPath`**: the spritesheet, relative to `images`.\n- **`scale`**: size relative to the original.\n- **`offsets`**: position shift.\n- **`animations`**: a list, each with `name`, `prefix` and `frameRate`."),
   ("Example shape", "A prop in the `props` list looks like this (check a base game level for the exact form for your version):", """"props": [
  {
    "assetPath": "storymenu/props/mychar",
    "scale": 1.0,
    "offsets": [0, 0],
    "animations": [
      { "name": "idle", "prefix": "idle", "frameRate": 24 }
    ]
  }
]
""", "JSON", "Only the list is shown, not the whole level file."),
   ("Tips", "Start by copying a base game prop and replacing the image. Match the animation `prefix` to the frame names in the XML, like for [Sparrow sheets](/fnf-modding/sparrow-spritesheets-for-vslice-characters/).")],
  fix=[("The prop is in the wrong spot", "Change `offsets`. Positive and negative values move it in the two directions.")],
  faq=[("Can I have several props?", "Yes, the list can hold more than one.")],
  done="Back to the [level JSON reference](/fnf-modding/level-json-reference-vslice/).")

FN("use-a-custom-character-in-a-v-slice-song", "Use a custom character in a V-Slice song", CC5, "Beginner", 6,
  "Assign your character as the player, opponent or girlfriend.",
  ["Two ways to assign a character", "The metadata keys"],
  [("New chart", "Open the Chart Editor, start a new chart and pick your character from the **Metadata** toolbox before you start charting."),
   ("Existing chart", "Open the song's `metadata.json` and look for `playData.characters`. It has three keys: `player`, `girlfriend` and `opponent`. Put your character's id in the one you want:", """"playData": {
  "characters": {
    "player": "bf",
    "girlfriend": "gf",
    "opponent": "mychar"
  }
}
""", "JSON", "Only the relevant part is shown."),
   ("Test", "Keep the chart in your mod folder, start the game and play. For a base game song use a [JSON Patch](/fnf-modding/change-an-existing-song-with-json-patch/) rather than editing the original.")],
  fix=[("The character is not found", "The id must match your character file name exactly. See [make a custom character](/fnf-modding/custom-character/).")],
  faq=[("Can the player be a custom character?", "Yes, but it needs more assets. See [playable characters](/fnf-modding/playable-character-requirements/).")],
  done="Next: [use a custom stage in a song](/fnf-modding/use-a-custom-stage-in-a-v-slice-song/).")

FN("use-a-custom-stage-in-a-v-slice-song", "Use a custom stage in a V-Slice song", CC5, "Beginner", 5,
  "Set the stage in the song metadata or Chart Editor.",
  ["Two ways to pick a stage", "The metadata key"],
  [("New chart", "In the Chart Editor, start a new chart and pick the stage in the **Metadata** toolbox before you chart."),
   ("Existing chart", "Open the song's `metadata.json`, find the `stage` key under `playData` and set it to your stage's internal id:", """"playData": {
  "stage": "mystage"
}
""", "JSON"),
   ("Test", "Put the chart in your mod folder and start the game. For a song that is not yours, use a [JSON Patch](/fnf-modding/change-an-existing-song-with-json-patch/).")],
  fix=[("The stage does not load", "The id does not match the stage file name. See [make a custom stage](/fnf-modding/custom-stage/).")],
  faq=[("Is the id the file name?", "Yes, without `.json`.")],
  done="Related: [stage JSON reference](/fnf-modding/stage-json-reference-vslice/).")

FN("spritesheet-formats-for-vslice-characters", "V-Slice character spritesheet formats: sparrow, packer, animateatlas, multisparrow", RF5, "Intermediate", 8,
  "What the four formats are and which tool makes each.",
  ["The four formats", "How to choose", "Tools"],
  [("The four render types", "- **sparrow**: one big image plus an XML file with each frame's coordinates. Adobe Animate and Flash CS6 can export it, and so can Free Texture Packer (which calls it Starling).\n- **packer**: one image sheet plus a TXT file with each frame's coordinates.\n- **animateatlas**: made only in Adobe Animate. It uses a large sheet, a JSON file that splits each symbol, and a second JSON that arranges the symbols into animations. It uses the FlxAnimate library.\n- **multisparrow**: animation groups exported as separate Sparrow sheets and combined into one character."),
   ("How to choose", "- Hand-drawn or frame by frame art from many tools: **sparrow**.\n- Rigged characters from Adobe Animate: **animateatlas**.\n- Very large characters that do not fit one sheet: **multisparrow**."),
   ("Set it in the character file", "The `renderType` field in the character JSON must match the format. See [Sparrow spritesheets](/fnf-modding/sparrow-spritesheets-for-vslice-characters/) and the [character JSON reference](/fnf-modding/character-json-reference-vslice/)."),
   ("Note", "Freeplay DJ characters only support animate atlases, not Sparrow, per the official docs.")],
  fix=[("The sheet is not read", "The `renderType` does not match the files you exported.")],
  faq=[("Which is easiest for beginners?", "Sparrow, because many free tools export it.")],
  done="Next: [make a custom character](/fnf-modding/custom-character/).")

FN("note-style-json-reference-vslice", "V-Slice note style JSON reference", RF5, "Intermediate", 10,
  "Every field of a note style file and the elements you can skin.",
  ["Top-level fields", "Per-asset fields", "Animation fields"],
  [("Where", "A note style is a JSON file in `data/notestyles/`. The assets can be anywhere in your mod, as long as the JSON points at them."),
   ("Top-level fields", "- **`version`**: format version. The docs say to leave it at `1.0.0`, though their own example uses `1.1.0`, so copy the value from the example in the docs for your version.\n- **`name`**: readable name shown in places such as the Chart Editor.\n- **`author`**: who made the assets.\n- **`fallback`**: the parent style id. `funkin` is recommended. Missing assets are taken from the parent.\n- **`assets`**: the data for each element."),
   ("Per-asset fields", "- **`assetPath`**: the main asset.\n- **`scale`**: size relative to the original (default 1.0).\n- **`offsets`**: horizontal then vertical.\n- **`isPixel`**: turn off smoothing (default false).\n- **`data`**: depends on the asset."),
   ("Animation fields", "Inside `data`: `prefix` (animation name without frame numbers), `offsets`, `looped`, `flipX`, `flipY`, `frameRate` (default 24) and optional `frameIndices` (frame numbers starting from 0)."),
   ("Why `fallback` matters", "A style with `\"fallback\": \"funkin\"` only needs the assets you change. Everything else comes from the base style.")],
  fix=[("An element is missing", "Add it to `assets` or set a `fallback` so the game can find it.")],
  faq=[("Does it need every element?", "No, thanks to fallback.")],
  done="Next: [the assets a note style can skin](/fnf-modding/note-style-asset-checklist-vslice/).")

FN("note-style-asset-checklist-vslice", "V-Slice note style assets checklist: notes, strumline, splashes and more", CC5, "Intermediate", 10,
  "Every element a note style can skin, in one list.",
  ["The skinnable elements", "What each one needs"],
  [("The elements", "- **`note`**: arrows for left, down, up and right, shown in the chart editor and in game.\n- **`holdNote`**: sustain sprites.\n- **`noteStrumline`**: strumline sprites for each direction with `Static`, `Press`, `Confirm` and `ConfirmHold` animations.\n- **`noteSplash`**: the effect for a \"Sick!\" hit.\n- **`holdNoteCover`**: the effect while holding a sustain.\n- **`countdown`**: sprites and audio for the pre-song countdown.\n- **`judgementShit`**: the judgement popups (Sick, Good, Bad and Shit).\n- **`comboNumber0`**: the combo counter digits."),
   ("Plan", "Do the notes and the strumline first. Add the splash, hold cover and countdown after you see the basics working. Leave the rest to the fallback style."),
   ("Splash and cover", "For `noteSplash` and `holdNoteCover`, `data` can include `enabled` (default true). Set it to false to turn the effect off."),
   ("Test", "Apply the style to a song with [use a note style in a song](/fnf-modding/use-a-note-style-in-a-song/) and play. Missing elements should come from the parent style.")],
  fix=[("Strumline looks wrong", "Check each of the `Static`, `Press`, `Confirm` and `ConfirmHold` animation prefixes against your sheet.")],
  faq=[("Can I skin only the arrows?", "Yes. Do the `note` element and fall back for the rest.")],
  done="Next: the [note style JSON reference](/fnf-modding/note-style-json-reference-vslice/).")

FN("playable-character-json-reference-vslice", "V-Slice playable character JSON reference", RF5, "Advanced", 12,
  "What each part of a playable character file does: Freeplay, Character Select and Results.",
  ["The top-level fields", "Freeplay DJ", "Character Select and Results"],
  [("Where", "A playable character is a JSON file with the same structure as `assets/data/players/pico.json` in the base game. The docs use Pico's file as the example, so copy it as a template."),
   ("Top-level fields", "- **`version`**: format version, keep at `1.0.0`.\n- **`name`**: the character's name.\n- **`ownedCharacters`**: the characters this player owns. Freeplay uses it to decide which songs to show. The docs' example spells it differently from the text, so check Pico's file for the spelling your version uses.\n- **`showUnownedChars`**: if true, songs whose player is not in any owned list also appear.\n- **`unlocked`**: whether the character starts unlocked. For conditions, write a scripted class that overrides `isUnlocked()`.\n- **`freeplayStyle`**: the id of a Freeplay style (you can use `bf`, or add a style in `data/ui/freeplay/styles`).\n- **`freeplayDJ`**, **`charSelect`** and **`results`**: how the character appears in those screens."),
   ("Freeplay DJ", "`assetPath` is the folder of the Animate Atlas under `images/`. **Sparrow atlases are not supported for the DJ.** Animations include intro, idle, idleEasterEgg, confirm, fistPump, loss and charSelect, each with a prefix and offsets."),
   ("Character Select", "`position` is the preferred grid slot, from 0 (top left) to 8 (bottom right). If it is taken, the character shifts over. The grid holds nine characters in v0.5.1."),
   ("Results", "Music tracks per rank (PERFECT_GOLD, PERFECT, EXCELLENT, GREAT, GOOD, SHIT) in the `music/` folder. Each track needs a metadata file for BPM and looping. Animation lists per rank use a render type, asset path, z-index, scale, offsets and loop frame.")],
  fix=[("The character does not show in the list", "Check the id, the `ownedCharacters` key spelling and JSON validity.")],
  faq=[("Is this a beginner task?", "No. It touches several screens and needs Animate Atlas assets.")],
  done="Start with [playable character requirements](/fnf-modding/playable-character-requirements/).")

FN("migrate-vslice-mod-0-1-0-to-0-5-0", "Update a V-Slice mod from 0.1.0 to 0.5.0 (checklist)", MG5, "Intermediate", 10,
  "The three changes that break older mods, and the order to do them.",
  ["Rewrite merge files", "Remove Flixel UI use", "Update api_version last"],
  [("Rewrite your merge files", "Every `.json` file in your `_merge` folder must change format. The old format was an object with a `merge` array of `target` and `payload` pairs, using dot paths such as `data.difficulty`. The new format is a **top-level array of JSON Patch operations**, each with `op`, `path` and `value`, using slash paths such as `/playData/characters/opponent`. See the [JSON Patch cheat sheet](/fnf-modding/jsonpatch-cheat-sheet-for-vslice-mods/). The new format supports `add`, `replace`, `remove` and `test`."),
   ("Replace Flixel UI", "Flixel UI was removed as a dependency. If your scripts used its classes or functions, replace them. The game now uses manual sprite placement and HaxeUI."),
   ("Update api_version last", "In `_polymod_meta.json`, change `api_version` from `0.1.0` to `0.5.0`, and do this **last** after the other steps.", """{
  "api_version": "0.5.0"
}
""", "JSON", "From 0.5.0 on, the version tracks the game version, but only breaking changes disable mods."),
   ("Next", "Then follow the [0.5.0 to 0.6.3 checklist](/fnf-modding/migrate-vslice-mod-0-5-0-to-0-6-3/) if you are updating further.")],
  fix=[("My merge files do nothing", "They are still in the old format. Rewrite them as a patch array.")],
  faq=[("Do I need to do 0.1.0 to 0.5.0 before 0.6.3?", "Yes, follow the migration pages in order.")],
  done="Continue with the [0.6.3 checklist](/fnf-modding/migrate-vslice-mod-0-5-0-to-0-6-3/).")

FN("polymod-meta-json-reference-vslice", "_polymod_meta.json reference for V-Slice mods", RF5, "Beginner", 6,
  "Every field in the mod metadata file.",
  ["The fields", "A complete example"],
  [("The file", "`_polymod_meta.json` sits at the top of your mod folder and is the only file a mod must have."),
   ("The fields", "- **`title`**: the name shown to players.\n- **`description`**: what it does.\n- **`contributors`**: a list of people, each an object with a `name`.\n- **`api_version`**: the game version the mod was built for.\n- **`mod_version`**: your own version.\n- **`license`**: how others may use it.\n- **`dependencies`** and **`optionalDependencies`**: other mods needed or helped. See [load order and dependencies](/fnf-modding/mod-load-order-and-dependencies/)."),
   ("A complete example", "", """{
  "title": "My Mod",
  "description": "Three new songs and a new opponent.",
  "contributors": [ { "name": "YourName" } ],
  "api_version": "0.6.3",
  "mod_version": "1.0.0",
  "license": "CC-BY-4.0"
}
""", "JSON", "Check the docs for the minimum `api_version` your game version accepts.")],
  fix=[("The mod does not load", "A missing comma or wrong `api_version`. Validate with the [JSON formatter](/json-formatter/).")],
  faq=[("Do I need all fields?", "Fill them all in. Players see them in the mod list.")],
  done="Next: [read the mod loading log](/fnf-modding/read-the-vslice-mod-loading-log/).")

FN("read-the-vslice-mod-loading-log", "Read the V-Slice mod loading log: what the messages mean", SC5, "Beginner", 6,
  "Confirm your mod loaded by reading the lines the game prints.",
  ["How to see the log", "The lines to look for", "What to do when it is missing"],
  [("See it", "Start the game from a terminal or command prompt instead of double clicking it. The game prints debug messages as it starts."),
   ("What to look for", "You should see lines like these (your counts will differ):", """Found 5 mods when scanning.
Attempting to load 5 mods...
[INFO-] LOADING MOD - Preparing to load mod mods/mymod
[INFO-] LOADING MOD - Done loading mod mods/mymod
Mod loading complete. We loaded 5 / 5 mods.
""", "text", "A loaded mod does nothing by itself until it has assets or data. See [asset replacement](/fnf-modding/asset-replacement-and-hot-reload/)."),
   ("If yours is missing", "- `Found N mods` does not count yours: the folder is in the wrong place or has no `_polymod_meta.json`.\n- `loaded 4 / 5`: one mod failed. Look above for the error naming it. Check the JSON and the `api_version`."),
   ("After a change", "Press **F5** and read the new log lines.")],
  fix=[("No log appears", "You started the game from an icon. Start it from a terminal.")],
  faq=[("Is the log saved to a file?", "That depends on how you start the game. A terminal is the simplest way to see it.")],
  done="Next: [fix common mod errors](/fnf-modding/fix-common-vslice-mod-errors/).")

FN("why-a-json-patch-does-nothing-vslice", "Why a V-Slice JSON Patch does nothing (and how to debug it)", SC5, "Intermediate", 8,
  "The rollback rule and a test operation that tells you which line failed.",
  ["The all or nothing rule", "How to find the failing operation", "Common path mistakes"],
  [("All or nothing", "If any operation in a patch file fails, **all** modifications from that file are reverted. So one wrong path makes the whole patch look like it did nothing."),
   ("Find the bad line", "Reduce the file to one operation, test, then add the next. Or use a `test` operation first to check what the file holds:", """[
  { "op": "test", "path": "/playData/stage", "value": "mainStage" },
  { "op": "replace", "path": "/playData/stage", "value": "mystage" }
]
""", "JSON", "If the test fails the patch is rejected. That tells you the value is not what you assumed."),
   ("Common mistakes", "- The path starts without a slash.\n- You used `replace` on a key that does not exist (use `add`).\n- An array index is out of range.\n- The patch file path does not mirror the target file path.\n- The key is spelled differently in your game version."),
   ("Check the log", "Run from a terminal and read the lines after the mod loads. See [read the loading log](/fnf-modding/read-the-vslice-mod-loading-log/).")],
  fix=[], faq=[("Does the old merge format still work?", "No. Rewrite old files as shown in the [0.1.0 to 0.5.0 checklist](/fnf-modding/migrate-vslice-mod-0-1-0-to-0-5-0/).")],
  done="Keep the [cheat sheet](/fnf-modding/jsonpatch-cheat-sheet-for-vslice-mods/) open.")

FN("custom-shaders-in-vslice-what-we-know", "Custom shaders in V-Slice: what the docs say so far", SC5, "Advanced", 6,
  "A short, honest overview of runtime shaders for sprites and cameras while the official chapter is unfinished.",
  ["What shaders can do", "Why this page is short", "Where to look"],
  [("What they do", "The official docs say a custom runtime shader written in **GLSL** can change the appearance of a given sprite or a whole camera, for example colour shifts, blur or distortion."),
   ("Why this page is short", "The shader chapter in the official docs is marked **work in progress**, and at the time of writing it has an introduction only, with no worked example. So this site does not publish code for it. Writing shader code from memory would risk giving you something that fails in your game version."),
   ("What you can do now", "- Learn the basics of GLSL fragment shaders.\n- Read the official page for updates, because the chapter is being written.\n- Ask in the community modding channels for working examples.\n- Check base game shader code for hints."),
   ("Related", "Shaders are used from scripts, so start with [HScript basics](/fnf-modding/hscript-basics/) and [scripted modules](/fnf-modding/scripted-module-basics/).")],
  fix=[], faq=[("Will this page be updated?", "Yes, when the official chapter has real instructions.")],
  done="Check back later.")

FN("freeplay-only-songs-with-hidden-levels-vslice", "Add Freeplay-only songs in V-Slice with a hidden level", CC5, "Beginner", 8,
  "Put songs in Freeplay without making a Story Mode week.",
  ["Why you need a level", "The visible flag"],
  [("The rule", "Freeplay songs come from levels. Every song must belong to a level file in `data/levels/`. But a level can be hidden from the Story Menu."),
   ("The hidden level", "Set `visible` to `false`. The songs still appear in Freeplay:", """{
  "version": "1.0.0",
  "name": "My Songs",
  "titleAsset": "storymenu/titles/mysongs",
  "background": "#F9CF51",
  "songs": ["mysong", "my-other-song"],
  "visible": false,
  "props": []
}
""", "JSON", "Check a base game level file for the exact fields in your version."),
   ("Check", "Start the game, open Freeplay and look for your songs. If they do not show, see [why my song is not in Freeplay](/fnf-modding/why-is-my-song-not-in-freeplay/).")],
  fix=[("A hidden level shows in Story Mode", "`visible` is not exactly `false`.")],
  faq=[("Do I still need a title image?", "The field exists, so set a path to an existing image to avoid warnings.")],
  done="See the [level JSON reference](/fnf-modding/level-json-reference-vslice/).")
