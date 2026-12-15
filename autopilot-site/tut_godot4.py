# Godot 4 tutorials matching tut_unity4.py: errors, effects, performance, workflow.
FX, FIX = "Visual effects and feel", "Fix and optimise"

G("fix-common-godot-errors", "Fix common Godot 4 errors: null instance, node not found and more", FIX, "Beginner", 15,
  "The Godot error messages beginners hit most, what they mean and how to fix them.",
  ["How to read a Godot error", "Fixes for the most common errors"],
  [("Read the error", "Open the **Debugger** panel at the bottom (the red *Errors* tab). Each error lists the script, the line number and a **stack trace**. Click it to jump to the line. Fix the first error first; later ones often follow from it. Parse errors (red in the script editor) stop the game from running."),
   ("Invalid access / null instance", "**`Invalid get index 'x' (on base: 'null instance')`** or **`Cannot call method 'x' on a null value`** means a variable you used is `null`. Usual causes: a wrong node path, a node that has not been created yet, or an object that was freed:", """@onready var sprite: Sprite2D = $Sprite2D     # path must match the Scene dock exactly

func _ready() -> void:
	if sprite == null:
		push_error("Sprite2D not found under " + name)
""", "GDScript", "`@onready` runs just before `_ready`, so the child nodes exist. A variable set at the top without `@onready` runs too early."),
   ("More common errors", "- **`Node not found: \"Path\"`**: the path is wrong or case differs. Right-click the node → **Copy Node Path**, or drag it into the script with **Ctrl** held to make `$Path`.\n- **`Invalid call. Nonexistent function 'x' in base 'Y'`**: the function name is misspelled, or the object is a different type than you think. Check with `print(obj.get_class())`.\n- **`Identifier 'x' not declared in the current scope`**: a variable is used outside the function it was created in, or is misspelled.\n- **`Trying to assign value of type 'X' to a variable of type 'Y'`**: you declared a type (`var hp: int`) and assigned something else, like a float. Convert with `int(value)`.\n- **`Attempt to call function 'x' in base 'previously freed'`**: the node was removed with `queue_free()` and something still uses it. Check `is_instance_valid(node)`.\n- **`Can't change this state while flushing queries`**: you changed physics (a collision shape or body) inside a physics callback. Use `set_deferred(\"disabled\", true)` or `call_deferred(...)`.\n- **`Signal 'x' is already connected`**: you connected a signal twice, often in both the editor and code.\n- **Tabs and spaces mixed**: GDScript needs consistent indentation. Set the editor to use tabs and convert if needed with **Edit → Convert Indent to Tabs**."),
   ("When it still fails", "Add `print()` lines or use **breakpoints** (click the gutter next to a line) and step through. Check **Project → Reload Current Project** after big file moves. If the editor shows weird import errors, close Godot and delete the project's hidden `.godot` folder; it is regenerated on next open.")],
  fix=[("Everything worked until I moved a file", "Move files inside Godot's FileSystem dock so references update. If you moved it outside, fix the paths from the error."),
       ("The error only appears in the exported game", "Check exported file names: paths are case-sensitive on Linux and Android even if your PC is not.")],
  done="A faster debugging loop. For the Unity equivalents, see [fix common Unity errors](/unity-tutorials/fix-common-unity-errors/).")

G("screen-shake-and-hit-stop", "Screen shake and hit stop in Godot 4", FX, "Beginner", 15,
  "Two cheap tricks that make hits feel heavy: camera shake and a short freeze.",
  ["A shake with Camera2D offset", "Hit stop with `Engine.time_scale`", "Combining them"],
  [("Shake", "Attach to your `Camera2D`:", """extends Camera2D

var strength := 0.0

func shake(amount := 8.0, time := 0.25) -> void:
	strength = amount
	var tw := create_tween()
	tw.tween_property(self, "strength", 0.0, time)

func _process(_delta: float) -> void:
	offset = Vector2(randf_range(-1.0, 1.0), randf_range(-1.0, 1.0)) * strength
""", "GDScript", "Call `$Camera2D.shake(10.0, 0.3)` when the player is hurt or something explodes. The tween fades the shake out smoothly."),
   ("Hit stop", "Slow time to almost nothing for a split second. The timer must ignore the time scale or it will never finish:", """func hit_stop(duration := 0.08) -> void:
	Engine.time_scale = 0.05
	await get_tree().create_timer(duration, true, false, true).timeout
	Engine.time_scale = 1.0
""", "GDScript", "The four `create_timer` arguments are: time, process always, process in physics, **ignore time scale**."),
   ("Together", "On a strong hit, call both. Keep values subtle: a shake of 6–10 pixels and a hit stop under 0.1 seconds. Too much makes the game hard to read. Add a setting to disable shake for players who get motion sick.")],
  fix=[("The game stays slow", "The timer used scaled time. Pass `true` as the fourth argument to `create_timer` as above."),
       ("The camera shakes forever", "Check `strength` returns to 0 in the tween, and that no other script sets `offset`.")],
  done="Hits that feel good. Compare with the [Unity version](/unity-tutorials/screen-shake-and-hit-stop/).")

G("2d-lights-and-shadows", "2D lights and shadows in Godot 4", FX, "Intermediate", 20,
  "Darken a scene, add torch lights, make walls cast shadows and flicker the flame.",
  ["CanvasModulate and PointLight2D", "LightOccluder2D shadows", "A flickering torch"],
  [("Darken the scene", "Add a **CanvasModulate** node and set its **Color** to a dark blue-grey like `#2a2a44`. Everything dims. Add a **PointLight2D** where you want light. Give it a **Texture**: create a **GradientTexture2D**, set *Fill* to **Radial** and fill from white at the centre to transparent at the edge. Adjust **Texture Scale** and **Energy**."),
   ("Shadows", "Tick **Shadow → Enabled** on the PointLight2D. Walls need a **LightOccluder2D** with an occluder polygon, or in a TileSet add an **Occlusion Layer** and draw occluder polygons on the wall tiles, which works with your [TileMapLayer](/godot-tutorials/tilemaplayer-level-design/) levels."),
   ("Flicker", "", """extends PointLight2D

@export var base_energy := 1.2
@export var amount := 0.25
@export var speed := 6.0

var noise := FastNoiseLite.new()

func _ready() -> void:
	noise.seed = randi()

func _process(_delta: float) -> void:
	var t := Time.get_ticks_msec() / 1000.0
	energy = base_energy + noise.get_noise_1d(t * speed * 20.0) * amount * 2.0
""", "GDScript", "Keep light counts reasonable on mobile. Shadows are the costly part.")],
  fix=[("Sprites do not receive light", "Check the sprite's **CanvasItem → Material** is not set to *Unshaded*, and that the light's *Range → Item Cull Mask* matches the sprite's *Light Mask*."),
       ("Shadows have gaps", "The occluder polygon must fully enclose the wall and be a closed shape.")],
  done="Atmosphere with a few lights. Compare with the [Unity version](/unity-tutorials/urp-2d-lights/).")

G("pixel-perfect-setup", "Pixel-art setup in Godot 4: crisp sprites at any resolution", FX, "Beginner", 15,
  "Project settings that keep pixel art sharp, scaled in whole-number steps.",
  ["Base resolution and stretch mode", "Nearest filtering", "Stopping jitter when the camera moves"],
  [("Resolution and stretch", "In **Project Settings → Display → Window** set **Viewport Width/Height** to your art's resolution, for example 320×180, and the **Window Override** to a multiple like 1280×720. Under **Stretch** set **Mode** to `canvas_items` (sharp UI) or `viewport` (every pixel identical) and **Scale Mode** to `integer` for whole-number scaling."),
   ("Nearest filter", "In **Rendering → Textures → Canvas Textures → Default Texture Filter** choose **Nearest**. That makes sprites crisp instead of blurry when scaled. You can also set it per node under **CanvasItem → Texture → Filter**."),
   ("Pixel snapping and the camera", "Enable **Rendering → 2D → Snap → Snap 2D Transforms to Pixel** and **Snap 2D Vertices to Pixel** to stop sprites shimmering at fractional positions. With `Camera2D` smoothing, the camera can land between pixels, so round its position if you see wobble:", """func _process(_d: float) -> void:
	global_position = global_position.round()
""", "GDScript", "Put this on a script that runs after your camera follows the player. If smoothing causes shimmer you can turn `position_smoothing_enabled` off.")],
  fix=[("Sprites look blurry", "The default texture filter is still Linear. Change it to Nearest and reopen the project."),
       ("Black bars on some screens", "Integer scaling leaves empty space on non-matching aspect ratios. That is expected. Pick a base resolution close to your main target.")],
  done="Crisp retro visuals. Compare with the [Unity version](/unity-tutorials/pixel-perfect-camera-unity/).")

G("profiler-and-performance-basics", "Godot profiler basics: find and fix lag", FIX, "Intermediate", 20,
  "Use the Debugger's Profiler and Monitors to find what is slow, then apply the common fixes.",
  ["Profiler and Monitors", "The common causes of lag", "Measuring in code"],
  [("Open the tools", "Run the game, then in the editor's bottom **Debugger** panel open **Profiler**, press **Start** and play. Sort by **Self** time to see which functions cost the most. The **Monitors** tab shows FPS, draw calls, object count and memory over time. The **Visual Profiler** shows CPU and GPU time per frame stage."),
   ("Common causes", "- **Work in `_process` that does not need to run every frame.** Use a [timer](/godot-tutorials/timers-and-await/) or `set_process(false)` when idle.\n- **`get_node` or `find_child` every frame.** Cache with `@onready`.\n- **Too many nodes with scripts.** Merge small scripts or manage many objects from one manager.\n- **Too many physics bodies.** Use [layers and masks](/godot-tutorials/physics-layers-and-masks/) and simple shapes.\n- **Creating and freeing many nodes.** Pool bullets and particles.\n- **Too many draw calls from different textures.** Use atlases and shared materials."),
   ("Measure in code", "", """func _process(_delta: float) -> void:
	if Engine.get_frames_drawn() % 60 == 0:
		print("FPS: ", Performance.get_monitor(Performance.TIME_FPS))
		print("Objects: ", Performance.get_monitor(Performance.OBJECT_COUNT))
		print("Draw calls: ", Performance.get_monitor(Performance.RENDER_TOTAL_DRAW_CALLS_IN_FRAME))
""", "GDScript", "Test exports on the weakest target device. Editor performance is usually worse than an exported build.")],
  fix=[("The profiler shows nothing", "Make sure you pressed **Start** and the game was launched from the editor (not detached)."),
       ("Lag only on mobile", "Check texture sizes, shadows and particle counts first, as phone GPUs hit fill-rate limits quickly.")],
  done="Smoother games. Compare with the [Unity version](/unity-tutorials/profiler-and-performance-basics/).")

G("godot-git-and-gitignore", "Use Git with Godot 4: the right .gitignore", FIX, "Beginner", 10,
  "Back up your Godot project without committing generated files.",
  ["Create the Git files", "What to ignore and what to commit", "Large files"],
  [("Let Godot create them", "When you create a project, set **Version Control Metadata** to **Git**. Godot writes `.gitignore` and `.gitattributes`. For an existing project use **Project → Version Control → Generate Version Control Metadata**."),
   ("The .gitignore", "The important line is `.godot/`, the editor's cache that is rebuilt automatically:", """# Godot 4
.godot/
*.translation

# Exports and local files
/export/
*.apk
*.aab
export_credentials.cfg

# IDE
.vscode/
.idea/
""", "gitignore", "Commit your scenes, scripts, assets and their `.import` files, plus `project.godot` and `export_presets.cfg` (without secrets)."),
   ("Large files", "For big art and audio, install Git LFS and track them:", """git lfs install
git lfs track "*.psd" "*.wav" "*.png"
git add .gitattributes
""", "bash", "A solo 2D project often does not need LFS. Check your host's current limits before adding it."),
   ("Commit habits", "Scenes (`.tscn`) are text files, so diffs are readable. Commit after each working feature, and write messages like `Add double jump`, not `stuff`.")],
  fix=[("Godot reimports everything after cloning", "That is normal the first time, because `.godot/` is not stored. Wait for the import to finish."),
       ("Merge conflicts in scenes", "Edit different scenes when working with others, and keep scenes small by splitting reusable parts into their own scenes.")],
  done="Safe backups. Compare with the [Unity version](/unity-tutorials/unity-git-and-gitignore/).")
