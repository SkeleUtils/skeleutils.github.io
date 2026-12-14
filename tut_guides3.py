# How-to guides, part 3: game design maths and game art. Includes code for Godot and Unity.
def _g(slug, title, track, mins, summary, tool, steps, fix, faq=None, level="Beginner"):
    GU(slug, title, track, level, mins, summary,
       ["What the tool does and when to use it", "The exact steps, start to finish", "How to fix the common problems"],
       steps, fix=fix, faq=faq or [],
       done="Open the tool: [%s](%s). More in the [how-to guides](/guides/)." % (tool[0], tool[1]))

GM, GA = "Game design maths", "Game art and audio"

GU("how-to-design-an-xp-level-curve", "How to design an XP and level curve for your game", GM, "Beginner", 8,
   "Pick a formula that makes early levels quick and later levels slower, and test it before you build.",
   ["The XP formula and what each number does", "How to tune it to your pacing", "The code in Godot and Unity"],
   [("The formula", "A simple, popular curve is **XP needed = base × level^exponent**. The exponent controls the steepness: 1 is linear (every level costs the same extra), 1.5 grows gently and 2 grows fast. Open the [XP Level Curve Calculator](/xp-level-curve-calculator/), enter a base and an exponent and read the first 20 levels."),
    ("Tune it to your pacing", "Decide how long level 2 and the last level should take. If players earn about 100 XP every five minutes, a base of 100 means level 2 takes about five minutes at exponent 1. Raise the exponent until the late levels take as long as you want, and re-run the numbers. Always test with real play, since XP income changes as players unlock better content."),
    ("Put it in code", "Godot (GDScript):", """func xp_for_level(level: int, base := 100.0, exponent := 1.5) -> int:
	return int(round(base * pow(level, exponent)))
""", "GDScript", "Unity (C#):"),
    ("Unity version", "", """public static int XpForLevel(int level, float baseXp = 100f, float exponent = 1.5f)
{
    return Mathf.RoundToInt(baseXp * Mathf.Pow(level, exponent));
}
""", "C#", "Store the player's total XP and find the level by looping until the next threshold is above it.")],
   fix=[("Levels feel too grindy late in the game", "Lower the exponent, or give bigger XP rewards from late content."),
        ("Early levels fly by", "Raise the base so the first level-ups take a bit of effort.")],
   faq=[("Does the curve have to be a formula?", "No. A hand-tuned table with one value per level works too. Formulas are quicker to rebalance.")],
   done="Open the tool: [XP Level Curve Calculator](/xp-level-curve-calculator/). More in the [how-to guides](/guides/) and [game mechanics tutorials](/game-mechanics/).")

_g("how-to-build-a-loot-table", "How to build a weighted loot table (drop chances)", GM, 8,
   "Give each item a weight and turn the weights into real drop percentages, then roll them in code.", ("Weighted Loot Table Calculator", "/weighted-loot-table-calculator/"),
   [("Think in weights, not percentages", "A weight is a relative number. In the table `Common 70, Uncommon 20, Rare 8, Legendary 2` the weights add up to 100, so the weights are also the percentages. But they do not have to: weights 700, 200, 80, 20 give identical odds. Enter one item per line as `name,weight` in the [Weighted Loot Table Calculator](/weighted-loot-table-calculator/) to see each chance."),
    ("Roll it in code", "Pick a random number from 0 up to the total weight, then walk through the items subtracting weights until you pass zero. GDScript:", """func roll(table: Dictionary) -> String:
	var total := 0.0
	for w in table.values():
		total += w
	var r := randf() * total
	for item in table:
		r -= table[item]
		if r <= 0.0:
			return item
	return table.keys().back()
""", "GDScript", "The same idea in Unity C#:"),
    ("Unity version", "", """public static string Roll(Dictionary<string, float> table)
{
    float total = 0f;
    foreach (var w in table.Values) total += w;
    float r = Random.value * total;
    foreach (var kv in table)
    {
        r -= kv.Value;
        if (r <= 0f) return kv.Key;
    }
    return null;
}
""", "C#", "Use the [drop rate calculator](/drop-rate-calculator/) to see how many tries a player needs for a given chance.")],
   fix=[("Players say the rare drop never happens", "Real randomness has streaks. Add pity timers that raise the chance after each miss, or guarantee a drop after a set number of tries."),
        ("The odds do not sum to what I expected", "Check for a typo in a weight, and remember the percentage is weight divided by the total.")],
   level="Beginner")

_g("how-to-use-easing-functions", "How to use easing functions for smooth animation", GM, 8,
   "Make movement feel natural with ease-in, ease-out and bounce, and know which formula to pick.", ("Easing Functions Reference", "/easing-functions/"),
   [("What easing does", "Linear movement looks robotic. Easing changes the speed over time. **Ease-in** starts slowly, **ease-out** ends slowly, and **ease-in-out** does both. The [Easing Functions Reference](/easing-functions/) lists the common formulas with values at t = 0.25, 0.5 and 0.75, where t goes from 0 to 1."),
    ("Pick by purpose", "- **Ease-out** for things that arrive (UI sliding in, a button popping up).\n- **Ease-in** for things that leave or fall away.\n- **Ease-in-out** for camera moves and smooth transitions.\n- **Back and elastic** for playful overshoot, used sparingly.\n- **Bounce** for something that lands."),
    ("Use it in code", "The simplest formula is ease-out quad, `1 - (1 - t)²`. Apply it to a value between a start and an end:", """# GDScript
func ease_out_quad(t: float) -> float:
	return 1.0 - (1.0 - t) * (1.0 - t)

# usage: position = start.lerp(end, ease_out_quad(t))
""", "GDScript", "In both engines you can skip writing your own: Godot's `Tween` has `set_ease` and `set_trans`, and Unity packages such as DOTween provide ready-made easings. See [juice and tweening](/unity-tutorials/tweening-and-juice/).")],
   fix=[("The animation overshoots the target", "Back and elastic easings go past the end value on purpose. Use quad or cubic instead."),
        ("It looks different at different frame rates", "Drive `t` from elapsed time, not from a fixed per-frame step. See the [framerate-independent lerp calculator](/framerate-independent-lerp-calculator/).")])

_g("how-to-calculate-a-sprite-sheet", "How to work out a sprite sheet's columns, rows and frame size", GA, 5,
   "Find the grid of a sprite sheet so you can slice it in Godot, Unity or any engine.", ("Sprite Sheet Calculator", "/sprite-sheet-calculator/"),
   [("What you need to know", "A sprite sheet is a grid of equally sized frames. If you know the sheet size and the frame size, columns = sheet width ÷ frame width and rows = sheet height ÷ frame height. A 256×128 sheet with 32×32 frames has 8 columns and 4 rows, so 32 frames."),
    ("Use the calculator", "Open the [Sprite Sheet Calculator](/sprite-sheet-calculator/) and enter the sheet width and height and the frame size. It gives you the columns and rows, so you can enter them in your engine's slicing tool."),
    ("Slice it in your engine", "In Godot, use a `Sprite2D` with **Hframes** and **Vframes**, or an `AnimatedSprite2D` with a *Add Frames from Sprite Sheet* dialog. In Unity, set the texture to **Multiple** and use the **Sprite Editor** to slice by grid cell size. See the [Godot](/godot-tutorials/) and [Unity](/unity-tutorials/) tutorials.")],
   fix=[("Frames are cut in the wrong places", "The sheet has padding or margins between frames. Enter the offset or spacing in the slicing dialog."),
        ("The numbers do not divide evenly", "The sheet size is not a multiple of the frame size. Resize the canvas to a multiple, or pad the sheet.")])

_g("how-to-plan-a-tilemap-size", "How to plan your tilemap size, tile size and screen resolution", GA, 5,
   "Choose a tile size and map size so the level fits the screen with whole tiles.", ("Tilemap Size Calculator", "/tilemap-size-calculator/"),
   [("Pick the tile size first", "Common tile sizes are 16×16, 32×32 and 64×64 pixels. Smaller tiles mean more detail and more work. Pick one size and keep every tile, sprite and collision shape on that grid."),
    ("Check how many tiles fit", "Open the [Tilemap Size Calculator](/tilemap-size-calculator/) and enter your screen resolution and tile size. A 1920×1080 screen at 32 px shows 60×33.75 tiles, so the vertical size is not whole. Use the [integer scale calculator](/integer-scale-calculator/) to find a base resolution (like 480×270) that scales up to 1080p exactly."),
    ("Build the map", "Draw it with the free [level editor](/level-editor/) and export it to Godot or Unity. Then follow the [tilemap tutorials](/godot-tutorials/).")],
   fix=[("There are gaps between tiles", "The tile images have a different size than the grid, or the texture filter is blurring edges. Use Nearest filtering and no compression."),
        ("The level looks blurry", "Scale by whole numbers only. See the [pixel perfect setups](/unity-tutorials/pixel-perfect-camera-unity/).")])

_g("how-to-calculate-jump-height-and-gravity", "How to calculate jump height, gravity and jump speed", GM, 8,
   "Design a platformer jump from the numbers you want instead of guessing and tweaking.", ("Jump Physics Calculator", "/jump-physics-calculator/"),
   [("The three linked numbers", "A jump's **height**, **time to the top** and **gravity** are tied together. For a jump of height h reaching the top in time t: gravity = 2h / t², and initial jump speed = 2h / t. Decide how high (in pixels or units) and how long you want to rise, and everything else follows."),
    ("Use the calculator", "Open the [Jump Physics Calculator](/jump-physics-calculator/), enter your target height and rise time, and copy the gravity and jump velocity into your character script."),
    ("Add feel", "Great platformers add a bit more on top: **variable jump height** (release the button early to cut the jump), **coyote time** (allow a jump a few frames after leaving a ledge) and a **jump buffer** (remember a press just before landing). See the [platformer jump tutorial](/godot-tutorials/) and [double jump and dash](/game-mechanics/).")],
   fix=[("The jump feels floaty", "Increase gravity on the way down, often 1.5 to 2 times the rising value."),
        ("The jump height is not what I calculated", "Check that your engine's units match, and that you apply gravity per second and not per frame twice.")])

_g("how-to-balance-damage-and-dps", "How to balance weapons with damage per second (DPS)", GM, 6,
   "Compare weapons fairly by turning damage, fire rate and crits into one number.", ("Damage / DPS Calculator", "/damage-dps-calculator/"),
   [("What DPS means", "Damage per second = damage per hit × hits per second. A pistol with 10 damage at 4 shots a second is 40 DPS. A shotgun with 80 damage at 0.75 shots a second is 60 DPS. DPS is a fair first comparison, but it hides range, reload and risk."),
    ("Add the modifiers", "Open the [Damage / DPS Calculator](/damage-dps-calculator/) and include crit chance and crit multiplier, since expected damage per hit = damage × (1 + crit chance × (multiplier − 1)). Reload time lowers sustained DPS."),
    ("Balance it", "Strong weapons need a cost: shorter range, slow reload, rarity or ammo cost. Test with the [win-rate calculator](/win-rate-calculator/) data from playtests, and the [Elo calculator](/elo-calculator/) for multiplayer matchmaking.")],
   fix=[("One weapon is always the best", "Its DPS is too high for its cost. Lower the rate or damage, or add a downside."),
        ("Burst damage matters more than DPS", "Short fights favor burst, long fights favor sustained DPS. Balance for your typical fight length.")])

_g("how-to-calculate-drop-rates", "How to calculate drop rates and expected number of tries", GM, 6,
   "Work out how many attempts a player needs to get a rare drop, and how likely a streak of bad luck is.", ("Drop Rate Calculator", "/drop-rate-calculator/"),
   [("The key idea", "If a drop has chance p per try, the chance of getting it at least once in n tries is 1 − (1 − p)^n. For a 1% drop, 100 tries gives about 63%, not 100%. To be 95% sure you need about 300 tries."),
    ("Calculate", "Enter the drop chance and number of tries in the [Drop Rate Calculator](/drop-rate-calculator/) to see the odds, or the tries needed for a target chance."),
    ("Make it fair", "Players feel streaks of bad luck strongly. Use a **pity system**: raise the chance after each failed try and reset on a success, or guarantee the drop after a set count. Build the roll itself with a [weighted loot table](/guides/how-to-build-a-loot-table/).")],
   fix=[("Players complain after 100 tries", "At 1%, about 37% of players will not have it by try 100. This is normal for pure randomness, so add pity."),
        ("The real rate seems lower", "Check you roll once per try and that no rounding is applied.")])

_g("how-to-choose-a-game-resolution-and-aspect-ratio", "How to choose a game resolution and aspect ratio", GM, 6,
   "Pick a base resolution that scales cleanly, and keep your art sharp on every screen.", ("Aspect Ratio Calculator", "/aspect-ratio-calculator/"),
   [("Start from the target", "Most screens are 16:9 (1920×1080, 2560×1440, 3840×2160) but phones are taller and ultrawide monitors wider. Use the [Aspect Ratio Calculator](/aspect-ratio-calculator/) to find matching sizes."),
    ("Pixel art needs a divisor", "Pick a base resolution that divides evenly into the screens you target. 320×180 scales exactly to 1280×720, 1920×1080 and 3840×2160. Use the [integer scale calculator](/integer-scale-calculator/) to check, and the [screen resolutions list](/screen-resolutions/) to see what players use."),
    ("Handle other shapes", "Decide whether extra width shows more world or black bars, and keep key UI inside a safe area. In Godot, use the Stretch settings. In Unity, use a Canvas Scaler and the Pixel Perfect Camera.")],
   fix=[("Black bars appear on some screens", "That is how fixed aspect ratios behave. Either accept the bars or design extra space at the edges."),
        ("UI is cut off on phones", "Anchor UI to the edges and respect the safe area for notches.")])

_g("how-to-make-pixel-art-for-games", "How to make pixel art for a game with a free pixel art maker", GA, 8,
   "Draw a sprite on a pixel grid, pick a small palette and export it as a PNG for your game.", ("Pixel Art Maker", "/pixel-art-maker/"),
   [("Choose a canvas size", "Start small: 16×16 or 32×32 for characters and items, and 64×64 for large sprites. Small canvases force simple shapes, which is the point. Open the [Pixel Art Maker](/pixel-art-maker/) and choose the size."),
    ("Limit your palette", "Pick 4 to 8 colors and stick to them. Use the [color palette generator](/color-palette-generator/) for harmonious sets, or [extract colors from a picture](/guides/how-to-extract-colors-from-an-image/) that you like. Draw the outline, fill the flat colors, then add one shadow and one highlight color."),
    ("Export and import", "Download the PNG. In Godot, import it and set the texture filter to Nearest. In Unity, set Filter Mode to Point and Compression to None, and use the same Pixels Per Unit for everything. Slice sheets with the [sprite sheet calculator](/guides/how-to-calculate-a-sprite-sheet/).")],
   fix=[("The sprite looks blurry in the game", "The engine is smoothing it. Use Nearest or Point filtering."),
        ("The colors look washed out", "Check the color space and avoid compression. Pixel art should use lossless PNG.")])

_g("how-to-pick-a-color-palette-for-a-game", "How to pick a color palette for your game", GA, 6,
   "Choose a small set of colors that look good together and keep your art consistent.", ("Color Palette Generator", "/color-palette-generator/"),
   [("Start from one color", "Pick a main color that matches your game's mood: calm blues, warm oranges, spooky purples. Open the [Color Palette Generator](/color-palette-generator/) and build a set around it."),
    ("Assign roles", "Give each color a job: a **background** (dark or desaturated), a **main** color, an **accent** for interactive things and a **warning** for danger. Players read color before shape, so keep the same meaning everywhere."),
    ("Check readability", "Test text and UI against the background with the [contrast checker](/guides/how-to-check-color-contrast/), and test your game in grayscale. If objects are indistinguishable in grayscale, they need more difference in brightness. About 8% of men have some color blindness, so do not rely on red versus green alone.")],
   fix=[("Everything looks the same", "Vary the brightness as well as the hue."),
        ("The palette looks messy", "Cut colors. Fewer colors almost always look better.")])

_g("how-to-calculate-dice-probability", "How to calculate dice probabilities for RPGs and games", GM, 6,
   "Work out the odds of rolling a number or higher with one or several dice.", ("D&D Dice Probability Calculator", "/dnd-dice-probability-calculator/"),
   [("Single die", "On a d20 each number has a 5% chance. The chance to roll at least a target is (21 − target) × 5%. So 15 or higher is 35%."),
    ("Several dice", "With more dice, the middle numbers become more likely. 2d6 gives 7 about 16.7% of the time and 2 or 12 only 2.8%. Use the [D&D Dice Probability Calculator](/dnd-dice-probability-calculator/) for exact odds with modifiers and multiple dice, and the [dice roller](/dice-roller/) to simulate."),
    ("Design with it", "Bell-curve results (many dice) make outcomes predictable. Single d20 rolls make outcomes swingy. Choose the one that matches how random you want your game to be.")],
   fix=[("Advantage and disadvantage change the odds a lot", "Rolling two d20 and taking the higher raises a 50% success to 75%."),
        ("My simulation does not match", "Run many rolls (thousands) to see the real odds.")])
