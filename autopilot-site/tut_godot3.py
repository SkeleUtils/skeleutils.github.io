# Godot 4 visual novel tutorials (track "Visual novels"). Slugs match tut_unity3.py. Builds one small VN engine over six tutorials.
V = "Visual novels"

G("visual-novel-script-parser", "Visual novel in Godot 4, part 1: a script format and runner", V, "Intermediate", 30,
  "Store a whole story as JSON and write a small runner that plays lines, backgrounds, sprites, choices and flags.",
  ["Why a visual novel should be data, not code", "A JSON story format you can read and write by hand", "A runner (autoload) that emits signals for the UI"],
  [("Plan: data in, signals out", "A visual novel is mostly text. If you write each line as code you will hate your project at line 500. Instead, write the story as **data** (a JSON file) and write one small **runner** that reads it and tells the UI what to show using signals. In the next parts you build the screen, choices, saving and polish on top of this runner. If you only want to write a story, not code an engine, consider [Ren'Py](/renpy-tutorials/make-your-first-visual-novel/) or the Dialogic add-on; build your own when you want full control."),
   ("The story file", "Create `res://story.json`. Each scene is an array of commands. A command is a dictionary with one main key:", """{
  "start": "intro",
  "vars": {"trust": 0},
  "scenes": {
    "intro": [
      {"bg": "room"},
      {"music": "calm"},
      {"show": "mara", "pos": "left", "expr": "happy"},
      {"who": "Mara", "text": "You made it! I was worried."},
      {"who": "", "text": "She hands you a cup of tea."},
      {"choice": [
        {"text": "Thank her", "add": {"trust": 1}, "goto": "thanks"},
        {"text": "Ignore her", "goto": "cold"}
      ]}
    ],
    "thanks": [
      {"who": "Mara", "text": "Anytime."},
      {"goto": "end"}
    ],
    "cold": [
      {"show": "mara", "pos": "left", "expr": "sad"},
      {"who": "Mara", "text": "Oh. Okay."},
      {"goto": "end"}
    ],
    "end": [
      {"who": "", "text": "THE END"}
    ]
  }
}
""", "JSON", "`who` is the speaker (empty for narration). `bg`, `show`, `hide`, `music`, `sfx` change what is on screen. `choice` shows options. `goto` jumps to another scene. Any command can also have an `if` condition, covered in part 3."),
   ("The runner", "Create `vn_runner.gd` and add it as an **Autoload** named `VN` (Project → Project Settings → Globals → Autoload). It never touches the UI directly. It only emits signals:", """extends Node

signal line(who: String, text: String)
signal background(id: String)
signal show_sprite(id: String, pos: String, expr: String)
signal hide_sprite(id: String)
signal music(id: String)
signal sfx(id: String)
signal choices(options: Array)
signal reset_view
signal finished

var data: Dictionary = {}
var vars: Dictionary = {}
var scene_id := ""
var pc := 0

# what is currently on screen, so we can save and restore it
var state_bg := ""
var state_music := ""
var state_sprites: Dictionary = {}
var last_who := ""
var last_text := ""
var pending: Array = []

func load_story(path: String) -> void:
	var f := FileAccess.open(path, FileAccess.READ)
	data = JSON.parse_string(f.get_as_text())
	vars = data.get("vars", {}).duplicate()
	goto_scene(data["start"])

func goto_scene(id: String) -> void:
	scene_id = id
	pc = 0
	advance()

func check(cond: Dictionary) -> bool:
	var v = vars.get(cond["var"], 0)
	if cond.has("gte"): return v >= cond["gte"]
	if cond.has("lt"): return v < cond["lt"]
	if cond.has("eq"): return v == cond["eq"]
	return false

func advance() -> void:
	pending = []
	var cmds: Array = data["scenes"][scene_id]
	while pc < cmds.size():
		var c: Dictionary = cmds[pc]
		pc += 1
		if c.has("if") and not check(c["if"]):
			continue
		if c.has("bg"):
			state_bg = c["bg"]
			background.emit(state_bg)
		elif c.has("music"):
			state_music = c["music"]
			music.emit(state_music)
		elif c.has("sfx"):
			sfx.emit(c["sfx"])
		elif c.has("show"):
			state_sprites[c["show"]] = {"pos": c.get("pos", "center"), "expr": c.get("expr", "normal")}
			show_sprite.emit(c["show"], c.get("pos", "center"), c.get("expr", "normal"))
		elif c.has("hide"):
			state_sprites.erase(c["hide"])
			hide_sprite.emit(c["hide"])
		elif c.has("set"):
			for k in c["set"]:
				vars[k] = c["set"][k]
		elif c.has("goto"):
			goto_scene(c["goto"])
			return
		elif c.has("choice"):
			pending = c["choice"]
			choices.emit(pending)
			return
		elif c.has("text"):
			last_who = c.get("who", "")
			last_text = c["text"]
			line.emit(last_who, last_text)
			return
	finished.emit()

func choose(option: Dictionary) -> void:
	if option.has("add"):
		for k in option["add"]:
			vars[k] = vars.get(k, 0) + option["add"][k]
	goto_scene(option["goto"])
""", "GDScript", "Note the `return` after `line.emit` and `choices.emit`: the runner stops and waits until the UI calls `advance()` or `choose()` again.")],
  fix=[("`Invalid access to property or key 'scenes'`", "The JSON failed to parse, so `data` is `null`. Paste your file into a JSON validator. The usual culprits are a trailing comma or missing quotes."),
       ("Numbers come back as floats", "Godot's JSON parser returns every number as a float. Comparisons like `v >= 2` still work. Use `int(value)` when you need a whole number for display.")],
  faq=[("Should I use Dialogic instead?", "Dialogic is a Godot add-on with a timeline editor and is a good choice if you want to avoid writing a runner. Writing your own, as here, gives you full control and teaches the structure."),
       ("Can I use CSV or a spreadsheet for the script?", "Yes. Writers often prefer a spreadsheet. Convert it to JSON with a script and keep the same runner.")],
  done="A runner that understands your story. Next: [the screen and UI](/godot-tutorials/visual-novel-scene-ui/). Compare with the [Unity version](/unity-tutorials/visual-novel-script-parser/).")

G("visual-novel-scene-ui", "Visual novel in Godot 4, part 2: backgrounds, sprites and a dialogue box", V, "Intermediate", 30,
  "Build the screen: a background, character sprites at left, centre and right, and a typewriter dialogue box.",
  ["The scene layout", "Showing backgrounds and sprites from signals", "A typewriter textbox you can click to skip"],
  [("The scene", "Create a new scene with a **Control** root named `Main` (Layout → Full Rect) and add:\n\n1. `Background` (TextureRect, Full Rect, Expand Mode *Ignore Size*, Stretch Mode *Keep Aspect Covered*)\n2. `BackgroundFade` (same settings, on top of `Background`)\n3. `Sprites` (Control, Full Rect)\n4. `Box` (Panel anchored to the bottom, about 240 px tall) with a `Name` (Label) and a `Text` (RichTextLabel with Fit Content off, autowrap on)\n5. `Choices` (VBoxContainer centred, hidden, `Theme Overrides → Separation` 16)\n\nSet **Mouse Filter → Ignore** on `Background`, `BackgroundFade`, `Sprites`, `Box`, `Name` and `Text` so clicks reach the script. Put art in `res://art/` named `bg_room.png` and `mara_happy.png` (character_expression)."),
   ("The UI script", "Attach this to `Main`. It connects to the runner and does nothing else:", """extends Control

const X := {"left": 0.2, "center": 0.5, "right": 0.8}

@onready var bg: TextureRect = $Background
@onready var sprites: Control = $Sprites
@onready var name_label: Label = $Box/Name
@onready var text: RichTextLabel = $Box/Text
@onready var choice_box: VBoxContainer = $Choices

var tween: Tween
var typing := false
var shown: Dictionary = {}

func _ready() -> void:
	VN.line.connect(_on_line)
	VN.background.connect(_on_bg)
	VN.show_sprite.connect(_on_show)
	VN.hide_sprite.connect(_on_hide)
	VN.reset_view.connect(_on_reset)
	VN.load_story("res://story.json")

func _unhandled_input(e: InputEvent) -> void:
	var click := e is InputEventMouseButton and e.pressed and e.button_index == MOUSE_BUTTON_LEFT
	if click or e.is_action_pressed("ui_accept"):
		_next()

func _next() -> void:
	if choice_box.visible:
		return
	if typing:
		if tween:
			tween.kill()
		_finish_typing()
	else:
		VN.advance()

func _finish_typing() -> void:
	typing = false
	text.visible_ratio = 1.0

func _on_line(who: String, line: String) -> void:
	name_label.text = who
	name_label.visible = who != ""
	text.text = line
	text.visible_ratio = 0.0
	typing = true
	if tween:
		tween.kill()
	tween = create_tween()
	tween.tween_property(text, "visible_ratio", 1.0, maxf(0.05, line.length() * 0.03))
	tween.finished.connect(_finish_typing)

func _on_bg(id: String) -> void:
	bg.texture = load("res://art/bg_%s.png" % id)

func _on_show(id: String, pos: String, expr: String) -> void:
	var path := "res://art/%s_%s.png" % [id, expr]
	if not ResourceLoader.exists(path):
		push_warning("Missing sprite " + path)
		return
	var tex: Texture2D = load(path)
	var spr: TextureRect = shown.get(id)
	if spr == null:
		spr = TextureRect.new()
		spr.expand_mode = TextureRect.EXPAND_IGNORE_SIZE
		spr.mouse_filter = Control.MOUSE_FILTER_IGNORE
		sprites.add_child(spr)
		shown[id] = spr
	spr.texture = tex
	var k := size.y * 0.9 / tex.get_height()
	spr.size = tex.get_size() * k
	spr.position = Vector2(size.x * X.get(pos, 0.5) - spr.size.x / 2.0, size.y - spr.size.y)

func _on_hide(id: String) -> void:
	if shown.has(id):
		shown[id].queue_free()
		shown.erase(id)

func _on_reset() -> void:
	for id in shown:
		shown[id].queue_free()
	shown.clear()
""", "GDScript", "Click or press Enter to finish the current line, then click again to go on. Run the scene (set it as the main scene) and Mara should speak. Choices come in part 3."),
   ("Why it is built this way", "The runner knows nothing about nodes, and the UI knows nothing about the story. That makes it easy to swap in a different UI later (a phone-chat layout, a mobile layout) or to test the story without a UI. Keep this separation as you grow the project.")],
  fix=[("Clicks do nothing", "A Control with the default Mouse Filter *Stop* swallows the click before `_unhandled_input`. Set **Mouse Filter → Ignore** on every non-interactive node."),
       ("The sprite is tiny or huge", "Sprites are scaled so they are 90% of the screen height. Change `0.9` to taste.")],
  done="A screen that shows the story. Next: [choices and flags](/godot-tutorials/visual-novel-choices-and-flags/). Compare with the [Unity version](/unity-tutorials/visual-novel-scene-ui/).")

G("visual-novel-choices-and-flags", "Visual novel in Godot 4, part 3: choices, flags and conditions", V, "Intermediate", 25,
  "Show choice buttons, change variables, hide options until they are earned and branch to different endings.",
  ["Generating buttons from the `choice` command", "Variables and conditions in the JSON", "Writing a story with several endings"],
  [("Show the choices", "Add this to the UI script and connect the signal in `_ready` with `VN.choices.connect(_on_choices)`:", """func _on_choices(options: Array) -> void:
	for c in choice_box.get_children():
		c.queue_free()
	for opt in options:
		if opt.has("if") and not VN.check(opt["if"]):
			continue
		var b := Button.new()
		b.text = opt["text"]
		b.custom_minimum_size = Vector2(520, 56)
		b.pressed.connect(_pick.bind(opt))
		choice_box.add_child(b)
	choice_box.show()

func _pick(opt: Dictionary) -> void:
	choice_box.hide()
	VN.choose(opt)
""", "GDScript", "`bind(opt)` passes the chosen option to `_pick` when the button is pressed."),
   ("Variables in the story", "A choice can have `add` to change numbers (shown in part 1). A command or choice can have `if` so it only runs when true. Example with a hidden option and an ending test:", """"scenes": {
  "cafe": [
    {"who": "Mara", "text": "So... want to walk home together?"},
    {"choice": [
      {"text": "Of course", "add": {"trust": 1}, "goto": "walk"},
      {"text": "Share the secret", "if": {"var": "trust", "gte": 2}, "goto": "secret"},
      {"text": "Maybe next time", "goto": "alone"}
    ]}
  ],
  "decide": [
    {"if": {"var": "trust", "gte": 3}, "goto": "good_end"},
    {"if": {"var": "trust", "gte": 1}, "goto": "okay_end"},
    {"goto": "bad_end"}
  ]
}
""", "JSON", "In `decide` each command is skipped unless its `if` is true, so the first matching ending wins. Put the strictest check first."),
   ("Flags with `set`", "For yes/no events use `set`: `{\"set\": {\"saved_cat\": 1}}`. Test it later with `{\"if\": {\"var\": \"saved_cat\", \"eq\": 1}, ...}`. Name things by what happened, not by where: `saved_cat` is clearer than `flag_7`."),
   ("Test fast", "Add a debug key that jumps to any scene and sets variables, so you can test endings without replaying. For example, in `_unhandled_input`: `if e is InputEventKey and e.pressed and e.keycode == KEY_F5: VN.vars[\"trust\"] = 3; VN.goto_scene(\"decide\")`. Remove it before shipping.")],
  fix=[("The game continues after a choice without waiting", "Make sure `choices.emit` is followed by `return` in the runner so it waits, and that `choice_box.visible` blocks `_next()`."),
       ("A hidden option never appears", "`check` reads the variable from `VN.vars`. Check the variable name spelling in the JSON `vars` block.")],
  done="Branching with consequences. Next: [saving and loading](/godot-tutorials/visual-novel-save-and-load/). Compare with the [Unity version](/unity-tutorials/visual-novel-choices-and-flags/).")

G("visual-novel-save-and-load", "Visual novel in Godot 4, part 4: save and load slots", V, "Intermediate", 25,
  "Save the position in the story, variables and what is on screen to a file, and restore it exactly.",
  ["What a visual novel save contains", "Writing and reading JSON in `user://`", "Restoring the screen, the line and pending choices"],
  [("What to save", "A save needs the **scene id**, the **command index (`pc`)**, the **variables**, the **background and music**, the **sprites on screen** and the **last line** (so the player sees something after loading). The runner in part 1 already tracks all of that."),
   ("Snapshot and restore in the runner", "Add these to `vn_runner.gd`:", """func snapshot() -> Dictionary:
	return {
		"scene": scene_id, "pc": pc, "vars": vars,
		"bg": state_bg, "music": state_music, "sprites": state_sprites,
		"who": last_who, "text": last_text, "pending": pending,
	}

func restore(d: Dictionary) -> void:
	scene_id = d["scene"]
	pc = int(d["pc"])
	vars = d["vars"]
	state_bg = d["bg"]
	state_music = d.get("music", "")
	state_sprites = d["sprites"]
	last_who = d["who"]
	last_text = d["text"]
	reset_view.emit()
	if state_bg != "":
		background.emit(state_bg)
	if state_music != "":
		music.emit(state_music)
	for id in state_sprites:
		show_sprite.emit(id, state_sprites[id]["pos"], state_sprites[id]["expr"])
	pending = d["pending"]
	if pending.size() > 0:
		choices.emit(pending)
	else:
		line.emit(last_who, last_text)
""", "GDScript"),
   ("Write and read the file", "A small helper (add to the runner or a separate autoload):", """func save_slot(slot: int) -> void:
	var f := FileAccess.open("user://save_%d.json" % slot, FileAccess.WRITE)
	f.store_string(JSON.stringify(snapshot()))

func has_slot(slot: int) -> bool:
	return FileAccess.file_exists("user://save_%d.json" % slot)

func load_slot(slot: int) -> void:
	var f := FileAccess.open("user://save_%d.json" % slot, FileAccess.READ)
	restore(JSON.parse_string(f.get_as_text()))
""", "GDScript", "`user://` is a safe per-user folder that works on every platform, including web exports (where it is stored in the browser)."),
   ("Hook up keys", "In the UI script, for a quick test: **F1** saves slot 1, **F2** loads it:", """func _input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed:
		if e.keycode == KEY_F1:
			VN.save_slot(1)
		elif e.keycode == KEY_F2 and VN.has_slot(1):
			VN.load_slot(1)
""", "GDScript", "Later, build a proper save screen with a grid of buttons and a screenshot per slot using `get_viewport().get_texture().get_image().save_png(...)`."),
   ("Make the UI restore choices too", "When loading, the choice buttons are rebuilt by `_on_choices`, and the line by `_on_line`. If a typewriter animation was running, `_on_line` restarts it, which is fine.")],
  fix=[("After loading, sprites are doubled", "Connect `VN.reset_view` to `_on_reset` (part 2) so the old sprites are removed first."),
       ("`pc` is a float in the save", "Cast with `int(d[\"pc\"])` as above, because JSON numbers load as floats.")],
  done="Persistent progress. Next: [auto, skip and backlog](/godot-tutorials/visual-novel-auto-skip-backlog/). Compare with the [Unity version](/unity-tutorials/visual-novel-save-and-load/).")

G("visual-novel-auto-skip-backlog", "Visual novel in Godot 4, part 5: auto mode, skip and a text backlog", V, "Intermediate", 25,
  "The quality-of-life features players expect: auto-advance, fast skip and a scrolling history of past lines.",
  ["Auto mode that waits for the typewriter", "Skip while a key is held", "A backlog panel"],
  [("Auto mode", "In the UI script add a flag and extend `_finish_typing` so it advances after a delay that fits the line length:", """var auto_on := false
var auto_token := 0

func _finish_typing() -> void:
	typing = false
	text.visible_ratio = 1.0
	if auto_on:
		var t := auto_token
		await get_tree().create_timer(1.0 + text.text.length() * 0.04).timeout
		if auto_on and t == auto_token and not choice_box.visible and not typing:
			VN.advance()
""", "GDScript", "Increase `auto_token` in `_on_line` (`auto_token += 1`) so a pending wait from the previous line is ignored."),
   ("Toggle keys", "", """func _input(e: InputEvent) -> void:
	if e is InputEventKey and e.pressed and not e.echo:
		match e.keycode:
			KEY_A:
				auto_on = not auto_on
				if auto_on and not typing:
					_finish_typing()
			KEY_B:
				$Backlog.visible = not $Backlog.visible
				if $Backlog.visible:
					_fill_backlog()

func _process(_d: float) -> void:
	if Input.is_key_pressed(KEY_CTRL) and not choice_box.visible and not $Backlog.visible:
		_next()
""", "GDScript", "Holding **Ctrl** calls `_next()` every frame, which finishes the line and then advances. That reads as fast-forward. A nicer version only skips lines the player has already seen: keep a `seen` dictionary keyed by `scene_id + str(pc)`."),
   ("The backlog", "Record each line in the runner: add `var history: Array = []` and in `advance()`, just before `line.emit`, `history.append([last_who, last_text])`. Add a `Backlog` Panel (hidden, Full Rect) with a `ScrollContainer` and a `RichTextLabel` named `Log`:", """func _fill_backlog() -> void:
	var log_label: RichTextLabel = $Backlog/Scroll/Log
	log_label.clear()
	for h in VN.history:
		if h[0] != "":
			log_label.append_text("[b]%s[/b]\\n" % h[0])
		log_label.append_text("%s\\n\\n" % h[1])
	await get_tree().process_frame
	var sc: ScrollContainer = $Backlog/Scroll
	sc.scroll_vertical = int(sc.get_v_scroll_bar().max_value)
""", "GDScript", "Set the log to Fit Content on, so the ScrollContainer scrolls. Save `history` too if you want it after loading."),
   ("A hide-UI key", "Many players like to see the artwork. Toggle `$Box.visible` and `$Choices.visible` with **H**, and show them again on any click.")],
  fix=[("Auto mode skips lines too quickly", "Raise the base delay `1.0` or the per-character `0.04` and expose them in a settings screen."),
       ("The backlog scrolls to the top", "The scroll range updates one frame after the text changes. That is why the code awaits `process_frame` before reading `max_value`.")],
  done="A VN that feels modern. Last: [transitions and audio](/godot-tutorials/visual-novel-transitions-and-audio/). Compare with the [Unity version](/unity-tutorials/visual-novel-auto-skip-backlog/).")

G("visual-novel-transitions-and-audio", "Visual novel in Godot 4, part 6: fades, crossfades and music", V, "Intermediate", 25,
  "Cross-fade backgrounds, fade sprites in, crossfade music and play sound effects from the story file.",
  ["Background crossfade with two layers", "Sprite fade-in", "Music crossfade with two AudioStreamPlayers"],
  [("Background crossfade", "Replace `_on_bg` in the UI script. It places the new image on `BackgroundFade`, fades it in, then copies it to `Background`:", """@onready var bg_fade: TextureRect = $BackgroundFade

func _on_bg(id: String) -> void:
	var tex: Texture2D = load("res://art/bg_%s.png" % id)
	if bg.texture == null:
		bg.texture = tex
		return
	bg_fade.texture = tex
	bg_fade.modulate.a = 0.0
	var tw := create_tween()
	tw.tween_property(bg_fade, "modulate:a", 1.0, 0.6)
	tw.tween_callback(func():
		bg.texture = tex
		bg_fade.modulate.a = 0.0)
""", "GDScript"),
   ("Sprite fade-in", "At the end of `_on_show`, when a sprite is newly created, fade it in. Set `spr.modulate.a = 0.0` right after creating it and add:", """	create_tween().tween_property(spr, "modulate:a", 1.0, 0.3)
""", "GDScript", "Expression changes on an existing sprite swap instantly, which is usually what you want."),
   ("Music crossfade", "Add two `AudioStreamPlayer` nodes named `MusicA` and `MusicB` and an `SFX` player. Connect `VN.music` and `VN.sfx` in `_ready`:", """@onready var music_a: AudioStreamPlayer = $MusicA
@onready var music_b: AudioStreamPlayer = $MusicB
@onready var sfx_player: AudioStreamPlayer = $SFX
var current: AudioStreamPlayer

func _on_music(id: String) -> void:
	var path := "res://audio/%s.ogg" % id
	if not ResourceLoader.exists(path):
		return
	var nxt := music_b if current == music_a else music_a
	nxt.stream = load(path)
	nxt.volume_db = -40.0
	nxt.play()
	var tw := create_tween().set_parallel(true)
	tw.tween_property(nxt, "volume_db", 0.0, 1.5)
	if current:
		tw.tween_property(current, "volume_db", -40.0, 1.5)
	var old := current
	current = nxt
	await tw.finished
	if old:
		old.stop()

func _on_sfx(id: String) -> void:
	var path := "res://audio/%s.ogg" % id
	if ResourceLoader.exists(path):
		sfx_player.stream = load(path)
		sfx_player.play()
""", "GDScript", "Set the OGG files to **Loop** in the Import tab for music. In the story, `{\"music\": \"calm\"}` plays `res://audio/calm.ogg` and `{\"sfx\": \"door\"}` plays `door.ogg`."),
   ("A settings bus", "Put `MusicA` and `MusicB` on a `Music` audio bus and the SFX player on an `SFX` bus (Audio tab at the bottom). Then a volume slider calls `AudioServer.set_bus_volume_db(AudioServer.get_bus_index(\"Music\"), linear_to_db(value))`.")],
  fix=[("Music restarts on every load", "In `restore`, only emit `music` when it differs from the track that is already playing, or accept the restart."),
       ("Crossfade shows a flash", "Make sure `BackgroundFade` has the same size and stretch mode as `Background`.")],
  done="A finished visual novel engine. Next steps: a main menu, a gallery and an export. Also try [Ren'Py](/renpy-tutorials/) for comparison. Compare with the [Unity version](/unity-tutorials/visual-novel-transitions-and-audio/).")

G("visual-novel-main-menu-and-settings", "Visual novel in Godot 4, part 7: main menu, continue and settings", V, "Intermediate", 25,
  "A title screen with New game, Continue and Settings, and a text speed setting that is saved.",
  ["Switching from a menu scene to the game scene", "A Continue button that only appears when a save exists", "A settings autoload with ConfigFile"],
  [("A settings autoload", "Create `settings.gd`, add it as an Autoload named `Settings`. It stores text speed and volume and saves them:", """extends Node

const PATH := "user://settings.cfg"

var text_speed := 0.03        # seconds per character
var volume := 1.0
var load_slot := 0            # set by the menu before the game scene starts

func _ready() -> void:
	var c := ConfigFile.new()
	if c.load(PATH) == OK:
		text_speed = c.get_value("game", "text_speed", text_speed)
		volume = c.get_value("audio", "volume", volume)
	apply()

func save_settings() -> void:
	var c := ConfigFile.new()
	c.set_value("game", "text_speed", text_speed)
	c.set_value("audio", "volume", volume)
	c.save(PATH)

func apply() -> void:
	AudioServer.set_bus_volume_db(0, linear_to_db(maxf(volume, 0.0001)))
""", "GDScript", "Use `Settings.text_speed` in the typewriter from part 2: replace `line.length() * 0.03` with `line.length() * Settings.text_speed`."),
   ("The menu scene", "Make `menu.tscn` with a Control root, a title Label, and a VBoxContainer with buttons `New`, `Continue`, `Settings` and `Quit`. Attach:", """extends Control

@onready var continue_btn: Button = $Buttons/Continue
@onready var settings_panel: Control = $SettingsPanel

func _ready() -> void:
	continue_btn.visible = VN.has_slot(1)
	settings_panel.hide()

func _on_new_pressed() -> void:
	Settings.load_slot = 0
	get_tree().change_scene_to_file("res://main.tscn")

func _on_continue_pressed() -> void:
	Settings.load_slot = 1
	get_tree().change_scene_to_file("res://main.tscn")

func _on_settings_pressed() -> void:
	settings_panel.show()

func _on_quit_pressed() -> void:
	get_tree().quit()
""", "GDScript", "Connect each Button's `pressed` signal to its function in the Node tab. Set `menu.tscn` as the project's main scene."),
   ("Start the game from the menu", "In the UI script's `_ready` (part 2), load the save when asked, instead of always starting a new story:", """	if Settings.load_slot > 0 and VN.has_slot(Settings.load_slot):
		VN.load_slot(Settings.load_slot)
	else:
		VN.load_story("res://story.json")
""", "GDScript", "If loading a save, the story data must be loaded first. Make `load_slot` call `load_story` without starting (split `load_story` into `read_story` and `goto_scene(start)`), or call `read_story` before `load_slot`."),
   ("The settings panel", "Add an `HSlider` for text speed (min 0.005, max 0.08, step 0.005 — lower is faster) and one for volume (0–1). Connect `value_changed`:", """func _on_speed_changed(v: float) -> void:
	Settings.text_speed = v

func _on_volume_changed(v: float) -> void:
	Settings.volume = v
	Settings.apply()

func _on_close_pressed() -> void:
	Settings.save_settings()
	settings_panel.hide()
""", "GDScript")],
  fix=[("Continue loads a blank screen", "The runner's `data` was never read before `restore`. Make sure the story JSON is parsed before loading a save."),
       ("Settings reset every time", "`ConfigFile.save` needs a writable path, so use `user://`, not `res://`.")],
  done="A complete flow: title, game, settings. Compare with the [Unity version](/unity-tutorials/visual-novel-main-menu-and-settings/).")
