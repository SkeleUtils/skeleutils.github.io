# V-Slice fix-it pages: one problem per page. Hedged where file fields vary by game version.
X = "Fix and optimise"

def _fx(slug, title, summary, causes, fixes_text, extra_q=None, mins=6, done=""):
    FN(slug, title, X, "Beginner", mins, summary, ["The most common causes", "A step-by-step fix", "How to confirm it is fixed"],
       [("What is happening", causes),
        ("Fix it step by step", fixes_text),
        ("Confirm", "Start the game from a terminal so errors print, press **F5** to hot reload, and test again. If the log names a file, open that file first.")],
       fix=[], faq=extra_q or [("Where do I read the error?", "Run the game from a terminal or command prompt. Mod loading and script errors print there with the file name.")],
       done=done or "Fixed? Keep the [mod folder structure cheat sheet](/fnf-modding/vslice-mod-folder-structure-cheat-sheet/) open to avoid the same mistake.")

_fx("vslice-mod-not-showing-up", "V-Slice mod not showing up in the mod list: how to fix it",
    "Your mod folder is in place but the game does not list or load it.",
    "A V-Slice mod is only loaded if the game can read its folder and its `_polymod_meta.json`. The usual causes are a wrong folder location, a missing or misnamed metadata file, a JSON syntax error or an `api_version` the game rejects.",
    "1. Check the mod is directly inside the game's `mods` folder: `mods/mymod/_polymod_meta.json`, not `mods/mymod/mymod/_polymod_meta.json`.\n2. Check the file name is exactly `_polymod_meta.json` and not `_polymod_meta.json.txt`. Turn on file extensions in your file manager.\n3. Paste the file into the [JSON formatter](/json-formatter/) to find syntax errors such as a trailing comma.\n4. Set `api_version` to the version you run. Mods can be refused if the value is too old.\n5. Restart the game fully.")
_fx("vslice-api-version-error", "V-Slice mod api_version error: what it means and how to fix it",
    "The game refuses a mod because of its api_version.",
    "`api_version` in `_polymod_meta.json` says which game version the mod was made for. The game can reject mods whose value is below what it needs. For example, mods will not load unless `api_version` is at least 0.6.3 on game versions that need it.",
    "1. Open `_polymod_meta.json` and set `api_version` to the version of the game you run.\n2. Read the official migration page for your version jump, because changing the number alone does not update the mod's files and scripts. See the [0.5.0 to 0.6.3 checklist](/fnf-modding/migrate-vslice-mod-0-5-0-to-0-6-3/).\n3. Test every song, character and script.",
    [("Can I just change the number?", "It can get the mod to load, but old scripts may still fail. Test everything.")])
_fx("vslice-custom-song-not-loading", "V-Slice custom song not loading or crashing: fix checklist",
    "A song you added crashes the game, shows a black screen or will not start.",
    "A song needs matching metadata, chart and audio files. Crashes come from a wrong id, missing audio, a broken chart JSON or a character or stage id that does not exist.",
    "1. The folder name, the file names (`<id>-metadata.json`, `<id>-chart.json`) and the song id must all match.\n2. Audio must be in `songs/<id>/` as `Inst.ogg` and `Voices-<character>.ogg`. See [export song audio](/fnf-modding/export-song-audio-for-vslice/).\n3. Every character and stage id in the metadata must exist, either in the base game or your mod.\n4. Validate the JSON files with the [JSON formatter](/json-formatter/).\n5. Read the terminal output for the file that failed.")
_fx("vslice-character-invisible", "V-Slice custom character invisible or missing: how to fix",
    "The character is not drawn, or the game uses a placeholder.",
    "The sprite sheet cannot be found or the animation prefixes do not match the frame names in the sheet's XML.",
    "1. `assetPath` must point at the PNG without the extension, relative to the images folder.\n2. The PNG and XML must have the same base name.\n3. Every animation `prefix` must match the frame names in the XML exactly, including case and spaces. See [Sparrow spritesheets](/fnf-modding/sparrow-spritesheets-for-vslice-characters/).\n4. Check `renderType` matches the sheet type (`sparrow` for PNG plus XML).")
_fx("vslice-notes-on-wrong-side", "V-Slice notes on the wrong side after porting a Psych chart",
    "Player and opponent notes are swapped in parts of the song.",
    "Psych flips lanes by section with `mustHitSection`. V-Slice does not: lanes 0 to 3 are always the player and 4 to 7 the opponent. A conversion that ignores `mustHitSection` swaps the sides in some sections.",
    "1. Re-convert with the free [Psych to V-Slice chart converter](/psych-to-vslice-chart-converter/), which handles the flip.\n2. Or in code: if the section's `mustHitSection` is true keep the lane, otherwise use `(lane + 4) % 8`.\n3. Open the chart in the Chart Editor and check the first few sections against the vocals.",
    [("Why only some sections?", "Sections with `mustHitSection` true are already correct. Only the other sections need the swap.")])
_fx("vslice-voices-out-of-sync", "V-Slice vocals out of sync with the instrumental: fix",
    "Vocals drift or start early or late.",
    "The Inst and Voices files have different lengths, sample rates or start offsets, or the chart BPM is wrong.",
    "1. Export Inst and every Voices file from the same project with the same settings. See [export song audio](/fnf-modding/export-song-audio-for-vslice/).\n2. Check the BPM and time changes in the metadata. A wrong BPM makes the chart drift, not the audio.\n3. Remove silence at the start of one file but not the other.\n4. If a Psych song had one combined voices file, use it for the player and do not split it.")
_fx("vslice-hscript-error", "V-Slice HScript error: how to read it and fix it",
    "A .hxc script fails to load or crashes when it runs.",
    "HScript is checked when the script loads and again while it runs. Errors come from syntax mistakes, a wrong class or function name for your game version, or missing imports.",
    "1. Run from a terminal. The error names the file and line.\n2. Check braces, semicolons and quotes around that line.\n3. Make sure the class extends the right base (`Module`, `Song` and so on) and calls `super` with an id. See [scripted modules](/fnf-modding/scripted-module-basics/).\n4. Compare function names with the official docs for your version, because they change between releases.\n5. Comment out half the script to find the broken part.")
_fx("psych-mod-not-working-in-vslice", "Psych Engine mod not working in V-Slice: why and what to do",
    "You dropped a Psych mod into V-Slice's mods folder and nothing happens.",
    "V-Slice cannot read Psych's mod format. Psych uses different JSON, Lua scripts and week files. The mod must be converted.",
    "1. Convert the pieces: [characters](/psych-to-vslice-character-converter/), [charts](/psych-to-vslice-chart-converter/) and [weeks](/psych-to-vslice-week-converter/).\n2. Stages are rebuilt by hand. See [port Psych stages](/fnf-modding/port-psych-stages-to-vslice/).\n3. Lua scripts must be rewritten in HScript. See [Lua to HScript](/fnf-modding/psych-lua-to-hscript/).\n4. Add a `_polymod_meta.json`.\n5. Some Psych features have no V-Slice equivalent: [see which](/fnf-modding/psych-features-without-vslice-equivalent/).", mins=8)
_fx("vslice-song-missing-from-freeplay", "V-Slice song missing from Freeplay or Story Mode",
    "The song exists in your mod but does not show in the menus.",
    "A V-Slice song only appears if a level file lists it. The chart and metadata alone are not enough.",
    "1. Create or edit a level file in `data/levels/` and add your song id to its `songs` list.\n2. Check `visible` in the level. A hidden level keeps its songs in Freeplay only.\n3. Check every id in the list has a metadata file.\n4. Fix JSON errors in the level file. See [why my song is not in Freeplay](/fnf-modding/why-is-my-song-not-in-freeplay/).")
_fx("vslice-stage-black-screen", "V-Slice custom stage black screen or missing background",
    "The stage loads but you only see black or the props are missing.",
    "Prop images are missing or have the wrong path, `zIndex` puts a prop behind another, or the camera zoom is off.",
    "1. Check each prop's image path points at a real file.\n2. Raise the `zIndex` of the prop that is hidden.\n3. Check `cameraZoom` is not tiny or huge.\n4. Confirm the stage id in the song metadata matches the stage file. See [stage JSON reference](/fnf-modding/stage-json-reference-vslice/).")
_fx("vslice-f5-hot-reload-not-working", "V-Slice F5 hot reload not working",
    "You press F5 and your changes do not appear.",
    "Hot reload only reloads mod files, and some changes (such as scripts with errors) stop it. Some game screens may not respond to it either.",
    "1. Save the file first.\n2. Run the game from a terminal and read errors after F5.\n3. Fix any JSON or script error the log shows.\n4. Go back to the main menu and open the screen again.\n5. If nothing changes, restart the game. See the [workflow tutorial](/fnf-modding/hot-reload-and-debug-workflow-vslice/).")
_fx("vslice-missing-freeplay-icon", "V-Slice Freeplay icon missing or wrong",
    "A song shows a placeholder icon or no icon in Freeplay.",
    "Freeplay icons come from the characters' health icons. If the icon id or image is missing, a placeholder is used.",
    "1. Check `healthIcon.id` in the character file.\n2. Check the icon image exists with that id in your mod. See [custom health icons](/fnf-modding/custom-health-icons-vslice/).\n3. Check the song's opponent in the metadata is the character you edited.")
_fx("psych-lua-script-not-running-in-vslice", "Psych Lua script not running in V-Slice",
    "A .lua script from a Psych mod is ignored.",
    "V-Slice does not run Lua. Scripts are HScript (`.hxc`) classes.",
    "1. Rewrite the logic as a module or a scripted song. See [Lua to HScript](/fnf-modding/psych-lua-to-hscript/).\n2. Many simple Lua effects need no script at all, because V-Slice has chart events for camera moves and zooms.\n3. Start with one function, test it, then continue.", mins=8)
_fx("vslice-mod-conflicts", "V-Slice mods conflict: one mod breaks another",
    "Two mods change the same thing and one wins.",
    "Mods load alphabetically and the last mod wins per file. Replacing the same whole file in two mods means only one change survives.",
    "1. Find the shared file in the log or by comparing the mod folders.\n2. Change your mod to use `_append` or `_merge` instead of replacing the file. See [append and merge](/fnf-modding/append-and-merge-files/).\n3. If you need to force an order, use a dependency. See [load order](/fnf-modding/mod-load-order-and-dependencies/).")
_fx("vslice-erect-variation-not-showing", "V-Slice song variation (erect) not showing",
    "You added a second version of a song but it does not appear.",
    "A variation needs its own metadata and chart files, its own audio, and to be listed in the song's variations.",
    "1. Name the files with the variation suffix, for example `<id>-metadata-erect.json`, `<id>-chart-erect.json` and `Inst-erect.ogg`.\n2. List the variation in the main metadata's `songVariations`.\n3. Check the difficulties listed exist in the variation chart. See [song variations](/fnf-modding/song-variations/).")
