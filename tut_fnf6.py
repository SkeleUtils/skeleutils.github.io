# V-Slice playable character tutorials. Grounded in official docs chapter 5 (Required Assets, Creating a Playable Character).
# Only keys shown in the official example are used in code blocks; everything else is described in words.
P = "Custom content"

FN("playable-character-roadmap-vslice", "Make a custom playable character in V-Slice: the roadmap", P, "Advanced", 10,
  "The order to do the work in so you always have something that runs.",
  ["The nine pieces of a playable character", "A build order that avoids dead ends"],
  [("What it covers", "Per the official docs, a playable character lets you add a new playable character, make them appear in Character Select, decide whether they are unlocked, customise their Freeplay look and add remixes for them. It is the biggest V-Slice mod type, so build it in small steps."),
   ("The nine pieces", "1. A custom character with singing animations.\n2. A song using them.\n3. A Character Select icon.\n4. A namecard.\n5. Character Select animations.\n6. The girlfriend character shown beside them in Character Select.\n7. Freeplay assets.\n8. A Freeplay skin and backing card.\n9. Results screen assets.\n\nSee the [full assets checklist](/fnf-modding/playable-character-required-assets-vslice/)."),
   ("Build order", "1. Make the normal [custom character](/fnf-modding/custom-character/) and a [song](/fnf-modding/add-a-custom-song/) with it. Play it.\n2. Write the [playable character JSON](/fnf-modding/create-the-playable-character-json/) using Boyfriend's assets as placeholders.\n3. Replace the Character Select pieces.\n4. Replace the Freeplay DJ.\n5. Replace the Results screen.\n6. Add [remixes](/fnf-modding/make-a-remix-for-a-playable-character/) and [unlock rules](/fnf-modding/unlock-a-playable-character-vslice/) last."),
   ("Why placeholders", "The docs say the Freeplay skin is currently hardcoded to Boyfriend or Pico, and that Boyfriend's results music works as a placeholder. Use that to get a working mod first.")],
  fix=[("I do not know where to start", "Step 1. Do not touch Character Select until the character plays in a song.")],
  faq=[("How long does it take?", "Plan days to weeks. The Animate texture atlases are the slow part.")],
  done="Start with the [required assets](/fnf-modding/playable-character-required-assets-vslice/).")

FN("playable-character-required-assets-vslice", "Playable character required assets in V-Slice: the full checklist", P, "Advanced", 10,
  "Every asset, what format it must be and what to use as a fallback.",
  ["The assets in order", "Which ones must be Animate atlases", "What can use Boyfriend as a fallback"],
  [("The list", "1. **Custom character**: a set of singing animations.\n2. **Custom song**: at least one, new or a variation of an existing song, with an instrumental and split vocal tracks.\n3. **Character Select icon**: a pixel icon, a static image or a Sparrow spritesheet. A spritesheet can include the animation shown when the character is selected.\n4. **Namecard**: one static image. The pixellation effect is added in code.\n5. **Character Select animations**: unlock, idle, slide in, slide out, select and deselect.\n6. **Girlfriend for Character Select**: the character shown to the left, with the same six animations.\n7. **Freeplay assets**: leaping in, idle, confirm and moving to Character Select. Idle and cartoon animations are optional.\n8. **Freeplay skin and backing card**: a variety of assets.\n9. **Results screen**: one animation and one piece of music per rank (Loss, Good, Great, Excellent, Perfect, Perfect Gold)."),
   ("Must be Animate atlases", "Items **5, 6 and 7** must be **Adobe Animate texture atlases**, not Sparrow spritesheets. That means you need Adobe Animate to export them. See [spritesheet formats](/fnf-modding/spritesheet-formats-for-vslice-characters/)."),
   ("Fallbacks", "- The Freeplay skin and backing card can use Boyfriend's, since this is hardcoded to BF or Pico at the time of the docs.\n- Boyfriend's music works as a placeholder on the Results screen and results themes fall back to the default.\n- The base game uses the same Perfect animation for Perfect Gold, and animations can be reused between ranks."),
   ("Sizes", "The official page gives no sizes or naming rules, so copy the dimensions of the base game's Pico files and match them.")],
  fix=[], faq=[("Do I need Adobe Animate?", "For Character Select and Freeplay animations, yes, because they must be texture atlases.")],
  done="Next: [create the playable character JSON](/fnf-modding/create-the-playable-character-json/).")

FN("create-the-playable-character-json", "Create the playable character JSON file in V-Slice", P, "Advanced", 15,
  "The data file that tells the game how your character appears everywhere.",
  ["Where the file goes", "The top-level fields", "A skeleton to start from"],
  [("Template", "The docs use Pico's file (`assets/data/players/pico.json`) as the example. Copy it from the base game as your template and change it. Do not write the whole file from scratch."),
   ("The top-level fields", "- `version`: keep at `1.0.0`.\n- `name`: the character's name.\n- `ownedCharacters`: the characters this player owns, used by Freeplay to decide which songs to show. **The docs' own example spells it `ownedChars`**, while the text says `ownedCharacters`. Use the spelling in Pico's file for your version.\n- `showUnownedChars`: if true, songs whose player is in no owned list also show for this character.\n- `unlocked`: whether they start unlocked. See [unlock rules](/fnf-modding/unlock-a-playable-character-vslice/).\n- `freeplayStyle`, `freeplayDJ`, `charSelect` and `results`."),
   ("A skeleton", "Fill the sections one at a time. Start with only the top fields and copy the rest from Pico:", """{
  "version": "1.0.0",
  "name": "My Character",
  "ownedChars": ["mychar"],
  "showUnownedChars": false,
  "unlocked": true,
  "freeplayStyle": "bf"
}
""", "JSON", "The `ownedChars` spelling follows the official example. This is a **partial file**. The game also expects `freeplayDJ`, `charSelect` and `results` sections, so copy them from Pico's file and edit."),
   ("Test", "Press **F5**, start the game from a terminal and read the log. A JSON error names the file. Check it with the [JSON formatter](/json-formatter/).")],
  fix=[("My character is not in Character Select", "Check the key spelling, `unlocked`, and that the file is in `data/players` (or the folder Pico's file uses in your version).")],
  faq=[("Where does the file go?", "Mirror Pico's path in the base game's assets, inside your mod folder.")],
  done="Next: [Freeplay DJ animations](/fnf-modding/freeplay-dj-animations-for-a-playable-character/).")

FN("freeplay-dj-animations-for-a-playable-character", "Freeplay DJ animations for a V-Slice playable character", P, "Advanced", 15,
  "Set up the character who appears in the Freeplay menu.",
  ["The animation names", "The asset path rules", "Example entry"],
  [("What it is", "In Freeplay, a DJ character is shown on screen. For a playable character this is defined in the `freeplayDJ` section of the player file."),
   ("Rules", "- `assetPath` is the folder of the Animate atlas, relative to `images/`, for example `freeplay/freeplay-pico`.\n- **Sparrow atlases are not supported** for the Freeplay DJ.\n- Animation names used by the game: `intro`, `idle`, `idleEasterEgg`, `confirm`, `fistPump`, `loss` and `charSelect`. Each has a `prefix` and `offsets`."),
   ("Example entry", "One animation entry from the docs' example:", """{ "name": "idle", "prefix": "Pico DJ", "offsets": [625, 360] }
""", "JSON", "`prefix` is the symbol or label name in the atlas and `offsets` are the position shift."),
   ("The charSelect transition", "Inside `freeplayDJ` a `charSelect` object sets `transitionDelay`, in seconds, between the start of the transition to Character Select and the camera fade. The docs example uses `0.45`."),
   ("fistPump", "`fistPump` also takes frame numbers for the intro and loop segments. An end frame of `-1` means the last frame."),
   ("Test", "Open Freeplay with your character selected and watch each animation. Fix offsets one at a time.")],
  fix=[("The DJ is invisible", "The atlas folder path is wrong or the file is a Sparrow sheet."),
       ("An animation never plays", "The `prefix` does not match a symbol in the atlas.")],
  faq=[("Can I reuse Boyfriend's DJ?", "Yes, as a placeholder while you build yours.")],
  done="Next: [Character Select setup](/fnf-modding/character-select-setup-for-a-playable-character/).")

FN("character-select-setup-for-a-playable-character", "Character Select setup for a V-Slice playable character", P, "Advanced", 15,
  "Choose your grid slot and set up the girlfriend character beside you.",
  ["Grid position", "The girlfriend (gf) settings", "The icon and namecard"],
  [("Position", "`position` is the preferred grid slot, numbered 0 (top left) to 8 (bottom right). If it is taken, the game moves your character over. The grid holds nine characters in v0.5.1, so a heavy mod load can run out of slots."),
   ("The gf section", "The girlfriend character slides in on the left. Its settings from the docs' example:", """"charSelect": {
  "position": 3,
  "gf": {
    "assetPath": "charSelect/neneChill",
    "animInfoPath": "charSelect/neneAnimInfo",
    "visualizer": true
  }
}
""", "JSON", "`assetPath` is the atlas, `animInfoPath` is the animation info file and `visualizer` says whether it has a music visualizer. Copy the shape from Pico's file."),
   ("Icon and namecard", "The Character Select icon is a pixel icon, a static image or a Sparrow spritesheet. The namecard is **one static image**, and the game adds the pixellation effect in code."),
   ("Animations needed", "Unlock, idle, slide in, slide out, select and deselect, as an Animate atlas, for both your character and the girlfriend character."),
   ("Test", "Open Character Select. Try each of the six animations. Fix the namecard and icon last.")],
  fix=[("My character is in the wrong slot", "The position you wanted was taken, so it shifted. Pick a free number.")],
  faq=[("Can I add a tenth character?", "The grid holds nine in v0.5.1. Check the docs for your version.")],
  done="Next: [Results screen](/fnf-modding/results-screen-for-a-playable-character/).")

FN("results-screen-for-a-playable-character", "Results screen for a V-Slice playable character", P, "Advanced", 15,
  "Rank animations and music for a custom playable character.",
  ["Ranks and keys", "Music", "Animation entries"],
  [("The ranks", "Music keys: `PERFECT_GOLD`, `PERFECT`, `EXCELLENT`, `GREAT`, `GOOD`, `SHIT`. Animation keys: `perfectGold`, `perfect`, `excellent`, `great`, `good`, `loss`. Each animation key holds a **list** of animation objects."),
   ("Example", "From the docs' example (shortened):", """"results": {
  "music": {
    "PERFECT": "resultsPERFECT-pico",
    "SHIT": "resultsSHIT-pico"
  },
  "perfect": [
    {
      "renderType": "animateatlas",
      "assetPath": "shared:resultScreen/results-pico/resultsPERFECT",
      "zIndex": 500,
      "scale": 0.88,
      "offsets": [385, 82],
      "loopFrame": 91
    }
  ]
}
""", "JSON", "`loopFrame` is the frame where a looping animation starts again. If you set `looped` to false, the animation plays once. The `shared:` prefix in the asset path is used in the base game's example."),
   ("Music", "Tracks go in the `music/` folder. Each track needs a metadata file for BPM and looping. An optional `-intro.ogg` version plays once before the main track."),
   ("Placeholders", "Reuse Boyfriend's music and animations for any rank you have not finished. The base game uses the same Perfect animation for Perfect Gold. If a rank has no music of yours, it falls back to the default."),
   ("Test", "Finish a song at different accuracies and check each rank. Use a chart with few notes to get Perfect quickly.")],
  fix=[("The results screen is blank", "The `assetPath` is wrong or the render type does not match the file.")],
  faq=[("Do I need all six ranks?", "No. Fill the ones you have and let the rest fall back.")],
  done="Next: [unlock rules](/fnf-modding/unlock-a-playable-character-vslice/).")

FN("unlock-a-playable-character-vslice", "Unlock rules for a V-Slice playable character", P, "Advanced", 8,
  "Start unlocked, or lock the character behind a condition.",
  ["The unlocked flag", "Conditions with a scripted class", "Testing"],
  [("The simple way", "In the player file, `unlocked` says whether the character starts unlocked. Set it to `true` while you build and test."),
   ("A condition", "To unlock based on something (like finishing a song), the docs say to write a **scripted class** that overrides the `isUnlocked()` function. The scripted class chapter shows how classes attach to the game. Read [scripted modules](/fnf-modding/scripted-module-basics/) first, and check the official docs for the exact class name to extend."),
   ("Keep it testable", "Do not lock the character until everything else works. A locked character is hard to test. Use `unlocked: true` and add the condition last."),
   ("Test", "Start a fresh save, confirm the character is locked, perform the condition, confirm it unlocks.")],
  fix=[("It never unlocks", "The condition never returns true. Log inside `isUnlocked()` to see what it checks.")],
  faq=[("Is a scripted class required?", "Only for conditional unlocks. A fixed unlocked or locked state uses the flag.")],
  done="Next: [make a remix for your character](/fnf-modding/make-a-remix-for-a-playable-character/).")

FN("make-a-remix-for-a-playable-character", "Make a remix of a song for your V-Slice playable character", P, "Advanced", 15,
  "Add a variation of a song that your playable character sings.",
  ["How remixes tie to owned characters", "Files and registration", "Check Freeplay"],
  [("The idea", "A remix is a **variation** of a song with its own chart, audio and metadata. For a character remix the remix's playable character must be listed in your custom character's owned characters, so Freeplay shows the song when that character is picked."),
   ("Files", "Follow [add a variation to an existing song](/fnf-modding/add-a-variation-to-an-existing-base-game-song/): rename the audio and JSON with the variation id, then register the id in `songVariations`. For a base game song use a patch."),
   ("Voices", "A character remix needs vocal files for the characters involved. Use the same naming pattern as the base song, with the variation suffix."),
   ("Owned characters", "In the player file add the remix's character to `ownedCharacters` (or `ownedChars`, see the [JSON page](/fnf-modding/create-the-playable-character-json/)). That is how Freeplay decides which songs to show."),
   ("Check", "Pick the character in Character Select, open Freeplay and look for the remix.")],
  fix=[("The remix does not show", "The variation id or the owned character entry is missing or misspelled.")],
  faq=[("Can one song have several variations?", "Yes. List each id in `songVariations`.")],
  done="See [song variations](/fnf-modding/song-variations/) too.")

FN("playable-character-freeplay-style-and-card", "Freeplay style and backing card for a V-Slice playable character", P, "Advanced", 10,
  "Choose or build the Freeplay look that goes with your character.",
  ["The freeplayStyle field", "Using Boyfriend's as a fallback", "Making your own"],
  [("The field", "`freeplayStyle` in the player file is the id of a Freeplay style. You can use `bf` to get Boyfriend's style."),
   ("Fallback", "The docs note the Freeplay skin and backing card are currently **hardcoded to Boyfriend or Pico**, so using Boyfriend's is the safe default while you finish everything else."),
   ("Make your own", "To build a new style, create a style JSON in `data/ui/freeplay/styles` based on Pico's, and point `freeplayStyle` at its id. Copy Pico's file and replace assets one at a time."),
   ("Test", "Open Freeplay and look at the background card, the text and the DJ. Change one asset at a time so you can see what each controls.")],
  fix=[("Freeplay crashes", "A style asset is missing. Switch back to `bf` to confirm that is the cause.")],
  faq=[("Do I need a custom style?", "No. `bf` works for a first version.")],
  done="Back to the [roadmap](/fnf-modding/playable-character-roadmap-vslice/).")

FN("playable-character-placeholders-vslice", "Use placeholders to finish a V-Slice playable character faster", P, "Advanced", 8,
  "A table-free list of which pieces can borrow Boyfriend's assets while you work.",
  ["Pieces you can borrow", "Pieces you cannot"],
  [("You can borrow", "- The Freeplay skin and backing card (Boyfriend's).\n- Results music (Boyfriend's works as a placeholder, and results themes fall back to the default).\n- Results animations for ranks you have not finished, since animations can be reused between ranks.\n- The Perfect Gold animation can reuse Perfect."),
   ("You cannot skip", "- The character and at least one song.\n- The player data file.\n- The Character Select icon and namecard.\n- The Character Select, girlfriend and Freeplay animations as Animate atlases (borrow Pico's or Boyfriend's while you make yours)."),
   ("Method", "1. Get the character working in a song.\n2. Write the player file with placeholder references.\n3. Replace one piece at a time and test after each with **F5**.")],
  fix=[], faq=[("Can I ship with placeholders?", "Only if you have the rights to the assets you borrowed. Credit and permission matter, so do not redistribute base game files in your mod.")],
  done="A faster path. Start the [roadmap](/fnf-modding/playable-character-roadmap-vslice/).")

FN("fix-playable-character-problems-vslice", "Fix V-Slice playable character problems", P, "Advanced", 8,
  "What to check when your character is missing, crashes Freeplay or has no songs.",
  ["A short checklist"],
  [("Not in Character Select", "- Is the player file valid JSON? Use the [formatter](/json-formatter/).\n- Is `unlocked` true?\n- Is the key spelled like Pico's file in your version (`ownedChars` or `ownedCharacters`)?\n- Is the grid full? It holds nine in v0.5.1."),
   ("No songs in Freeplay", "- Freeplay uses the owned characters list to pick songs. Add the characters your songs use.\n- Are your songs in a [level file](/fnf-modding/level-json-reference-vslice/)?"),
   ("Freeplay crash", "- A Freeplay asset is missing. Use `bf` as `freeplayStyle` and Boyfriend's DJ to confirm.\n- The DJ atlas must be an Animate atlas."),
   ("Results screen problems", "- Check the animation keys (`perfect`, `loss` and so on) are lists.\n- Check `assetPath` and `renderType`."),
   ("Read the log", "Run from a terminal. See [read the loading log](/fnf-modding/read-the-vslice-mod-loading-log/).")],
  fix=[], faq=[("Where do I ask for help?", "The official docs and the community Discord for the game.")],
  done="Back to the [roadmap](/fnf-modding/playable-character-roadmap-vslice/).")
