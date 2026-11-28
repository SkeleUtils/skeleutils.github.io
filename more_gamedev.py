# Godot and Unity guides and game-dev tools. Loaded by generate.py after more_creative.py.
# Code targets Godot 4.x (GDScript) and Unity 2022 LTS / Unity 6 (C#). Engine APIs change, so each page links the official docs.
DOC_G = ("Godot documentation", "https://docs.godotengine.org/"); DOC_U = ("Unity Manual & Scripting API", "https://docs.unity3d.com/")
def pre(code): return "<pre style='overflow-x:auto;padding:12px;border:1px solid var(--bd);border-radius:8px'><code>%s</code></pre>" % esc(code.strip("\n"))
ENG_NOTE = ("<p>Code targets <b>Godot 4.x</b> (GDScript) and <b>Unity 2022 LTS / Unity 6</b> (C#). Engines change between versions, so check the official docs: "
            "<a href='%s' rel='noopener nofollow'>Godot</a> · <a href='%s' rel='noopener nofollow'>Unity</a>. Examples are minimal starting points, not production code.</p>") % (DOC_G[1], DOC_U[1])
RECIPES = [
 ("move-2d-character", "Move a 2D Character", "Top-down 8-direction movement from keyboard input.",
  """extends CharacterBody2D

@export var speed := 200.0

func _physics_process(_delta):
	var dir := Input.get_vector("ui_left", "ui_right", "ui_up", "ui_down")
	velocity = dir * speed
	move_and_slide()""",
  """using UnityEngine;

public class Move2D : MonoBehaviour
{
    [SerializeField] float speed = 5f;
    Rigidbody2D rb;
    Vector2 dir;

    void Awake() { rb = GetComponent<Rigidbody2D>(); }

    void Update()
    {
        dir = new Vector2(Input.GetAxisRaw("Horizontal"), Input.GetAxisRaw("Vertical")).normalized;
    }

    void FixedUpdate()
    {
        rb.MovePosition(rb.position + dir * speed * Time.fixedDeltaTime);
    }
}""",
  ["Godot: attach to a CharacterBody2D with a CollisionShape2D. <code>ui_left</code> etc. are built-in input actions; define your own in Project Settings → Input Map.", "Unity: this uses the older Input Manager (<code>Input.GetAxisRaw</code>). If your project uses the newer Input System package only, read input from an InputAction instead.", "Normalizing the direction stops diagonal movement from being faster."]),
 ("platformer-jump", "Make a Character Jump (2D Platformer)", "Gravity, jump and ground check for a side-view character.",
  """extends CharacterBody2D

@export var speed := 250.0
@export var jump_velocity := -400.0
var gravity: float = ProjectSettings.get_setting("physics/2d/default_gravity")

func _physics_process(delta):
	if not is_on_floor():
		velocity.y += gravity * delta
	if Input.is_action_just_pressed("ui_accept") and is_on_floor():
		velocity.y = jump_velocity
	velocity.x = Input.get_axis("ui_left", "ui_right") * speed
	move_and_slide()""",
  """using UnityEngine;

public class Jump2D : MonoBehaviour
{
    [SerializeField] float jumpForce = 7f;
    [SerializeField] Transform groundCheck;
    [SerializeField] float checkRadius = 0.2f;
    [SerializeField] LayerMask groundLayer;
    Rigidbody2D rb;

    void Awake() { rb = GetComponent<Rigidbody2D>(); }

    void Update()
    {
        bool grounded = Physics2D.OverlapCircle(groundCheck.position, checkRadius, groundLayer);
        if (grounded && Input.GetButtonDown("Jump"))
            rb.AddForce(Vector2.up * jumpForce, ForceMode2D.Impulse);
    }
}""",
  ["In Godot, up is negative Y in 2D, so the jump velocity is negative.", "Unity relies on its physics engine for gravity (Rigidbody2D gravity scale). Put ground objects on a layer and set <code>groundLayer</code> to it.", "Use the <a href='%s/jump-physics-calculator/'>jump physics calculator</a> to pick gravity and jump velocity from the jump height you want." % PREFIX]),
 ("shoot-projectile", "Shoot a Projectile", "Spawn a bullet at a muzzle position.",
  """extends Node2D

@export var bullet_scene: PackedScene

func shoot():
	var bullet = bullet_scene.instantiate()
	bullet.global_position = $Muzzle.global_position
	bullet.rotation = rotation
	get_tree().current_scene.add_child(bullet)""",
  """using UnityEngine;

public class Shooter : MonoBehaviour
{
    [SerializeField] GameObject bulletPrefab;
    [SerializeField] Transform muzzle;

    public void Shoot()
    {
        Instantiate(bulletPrefab, muzzle.position, muzzle.rotation);
    }
}""",
  ["Godot calls prefabs 'scenes': save the bullet as its own scene and assign it to the exported <code>PackedScene</code> slot.", "Give the bullet its own script that moves it forward and removes it (<code>queue_free()</code> in Godot, <code>Destroy(gameObject)</code> in Unity) after a lifetime or on impact."]),
 ("cooldown-timer", "Add a Cooldown or Delay", "Stop an action from repeating faster than a set interval.",
  """var can_shoot := true

func try_shoot():
	if not can_shoot:
		return
	can_shoot = false
	# ... fire here
	await get_tree().create_timer(0.5).timeout
	can_shoot = true""",
  """using UnityEngine;

public class Cooldown : MonoBehaviour
{
    [SerializeField] float cooldown = 0.5f;
    float nextAllowed;

    public void TryShoot()
    {
        if (Time.time < nextAllowed) return;
        nextAllowed = Time.time + cooldown;
        // ... fire here
    }
}""",
  ["Godot's <code>await</code> pauses just that function until the timer signal fires; the game keeps running.", "The Unity version compares against <code>Time.time</code>, which needs no coroutine. A coroutine with <code>yield return new WaitForSeconds(0.5f)</code> also works."]),
 ("health-system", "Build a Health System with Events", "Take damage and notify the UI or other scripts when health changes or the entity dies.",
  """extends Node

signal health_changed(new_health)
signal died

@export var max_health := 100
var health: int

func _ready():
	health = max_health

func take_damage(amount: int):
	health = max(health - amount, 0)
	health_changed.emit(health)
	if health == 0:
		died.emit()""",
  """using System;
using UnityEngine;

public class Health : MonoBehaviour
{
    [SerializeField] int maxHealth = 100;
    int health;

    public event Action<int> HealthChanged;
    public event Action Died;

    void Awake() { health = maxHealth; }

    public void TakeDamage(int amount)
    {
        health = Mathf.Max(health - amount, 0);
        HealthChanged?.Invoke(health);
        if (health == 0) Died?.Invoke();
    }
}""",
  ["Signals (Godot) and C# events (Unity) let the health bar listen without the health script knowing about the UI.", "In Godot, connect with <code>health_component.died.connect(_on_died)</code>; in Unity subscribe with <code>health.Died += OnDied;</code> and unsubscribe in <code>OnDisable</code>."]),
 ("change-scene", "Change or Load a Scene", "Switch levels or menus from code.",
  """func go_to_level_2():
	get_tree().change_scene_to_file("res://scenes/level_2.tscn")""",
  """using UnityEngine.SceneManagement;

public void GoToLevel2()
{
    SceneManager.LoadScene("Level2");
}""",
  ["Unity scenes must be added to the build settings (Build Profiles in Unity 6) before they can be loaded by name.", "Godot uses file paths starting with <code>res://</code>."]),
 ("play-sound", "Play a Sound Effect", "Trigger a sound from a script.",
  """# Add an AudioStreamPlayer child node and assign a stream in the Inspector.
func _on_hit():
	$AudioStreamPlayer.play()""",
  """using UnityEngine;

public class HitSound : MonoBehaviour
{
    [SerializeField] AudioSource source;
    [SerializeField] AudioClip hitClip;

    public void OnHit() { source.PlayOneShot(hitClip); }
}""",
  ["<code>PlayOneShot</code> lets overlapping sounds play without cutting each other off.", "Use the <a href='%s/audio-pitch-db-calculator/'>pitch and decibel calculator</a> to vary pitch or volume correctly." % PREFIX]),
 ("camera-follow", "Make the Camera Follow the Player", "Smooth following in 2D.",
  """# Easiest: make Camera2D a child of the player.
# For smoothing, enable "Position Smoothing" in the Camera2D Inspector,
# or do it in code:
extends Camera2D

@export var target: Node2D

func _process(_delta):
	if target:
		global_position = target.global_position""",
  """using UnityEngine;

public class CameraFollow : MonoBehaviour
{
    [SerializeField] Transform target;
    [SerializeField] float smooth = 5f;
    [SerializeField] Vector3 offset = new Vector3(0, 0, -10);

    void LateUpdate()
    {
        transform.position = Vector3.Lerp(transform.position, target.position + offset, smooth * Time.deltaTime);
    }
}""",
  ["Unity: moving the camera in <code>LateUpdate</code> runs after the player has moved, which avoids jitter. Unity's Cinemachine package offers ready-made follow cameras.", "Godot's Camera2D has built-in smoothing properties, so code is often unnecessary."]),
 ("look-at-mouse", "Rotate a Sprite Toward the Mouse", "Aim a turret or weapon at the cursor in 2D.",
  """func _process(_delta):
	look_at(get_global_mouse_position())""",
  """using UnityEngine;

public class LookAtMouse : MonoBehaviour
{
    void Update()
    {
        Vector3 mouse = Camera.main.ScreenToWorldPoint(Input.mousePosition);
        Vector2 dir = mouse - transform.position;
        float angle = Mathf.Atan2(dir.y, dir.x) * Mathf.Rad2Deg;
        transform.rotation = Quaternion.Euler(0, 0, angle);
    }
}""",
  ["Godot's <code>look_at</code> points the node's +X axis at the target. Rotate your sprite art to face right to match.", "Unity converts the angle from radians to degrees with <code>Mathf.Rad2Deg</code>."]),
 ("raycast-2d", "Cast a Ray (Line of Sight)", "Check what a line from one point hits.",
  """func check_ahead():
	var space := get_world_2d().direct_space_state
	var query := PhysicsRayQueryParameters2D.create(global_position, global_position + Vector2.RIGHT * 100)
	var hit := space.intersect_ray(query)
	if hit:
		print(hit.collider.name)""",
  """using UnityEngine;

public class RayCheck : MonoBehaviour
{
    void CheckAhead()
    {
        RaycastHit2D hit = Physics2D.Raycast(transform.position, Vector2.right, 100f);
        if (hit.collider != null)
            Debug.Log(hit.collider.name);
    }
}""",
  ["Godot raycasts must run during the physics step (<code>_physics_process</code>) for reliable results; a RayCast2D node is an alternative.", "Unity's ray starts inside the object's own collider unless you offset it or use a layer mask."]),
 ("save-load-json", "Save and Load Game Data as JSON", "Write a simple save file to the player's device.",
  """func save_game(data: Dictionary):
	var f := FileAccess.open("user://save.json", FileAccess.WRITE)
	f.store_string(JSON.stringify(data))

func load_game() -> Dictionary:
	if not FileAccess.file_exists("user://save.json"):
		return {}
	var f := FileAccess.open("user://save.json", FileAccess.READ)
	return JSON.parse_string(f.get_as_text())""",
  """using System.IO;
using UnityEngine;

[System.Serializable]
public class SaveData { public int level; public float hp; }

public static class SaveSystem
{
    static string Path_ => Path.Combine(Application.persistentDataPath, "save.json");

    public static void Save(SaveData d) { File.WriteAllText(Path_, JsonUtility.ToJson(d)); }

    public static SaveData Load()
    {
        return File.Exists(Path_) ? JsonUtility.FromJson<SaveData>(File.ReadAllText(Path_)) : new SaveData();
    }
}""",
  ["Godot's <code>user://</code> maps to a per-user writable folder; Unity's equivalent is <code>Application.persistentDataPath</code>.", "Plain JSON files are easy for players to edit. Do not store anything you need to keep secure in them."]),
 ("spawn-enemies", "Spawn Enemies Every Few Seconds", "Repeating spawner.",
  """# Add a Timer child node (Autostart on, Wait Time 2) and connect its timeout signal.
@export var enemy_scene: PackedScene

func _on_timer_timeout():
	var e = enemy_scene.instantiate()
	e.global_position = global_position
	get_tree().current_scene.add_child(e)""",
  """using UnityEngine;

public class Spawner : MonoBehaviour
{
    [SerializeField] GameObject enemyPrefab;
    [SerializeField] float interval = 2f;

    void Start() { InvokeRepeating(nameof(Spawn), 1f, interval); }

    void Spawn() { Instantiate(enemyPrefab, transform.position, Quaternion.identity); }
}""",
  ["Unity's <code>InvokeRepeating(method, firstDelay, interval)</code> is the quickest repeating call; coroutines give more control.", "Vary spawn positions with random offsets, and cap the number of live enemies."]),
 ("pause-game", "Pause the Game", "Freeze gameplay while a menu is open.",
  """func toggle_pause():
	get_tree().paused = not get_tree().paused
# Set the pause menu node's Process Mode to "When Paused" so it still works.""",
  """using UnityEngine;

public class PauseToggle : MonoBehaviour
{
    bool paused;

    public void TogglePause()
    {
        paused = !paused;
        Time.timeScale = paused ? 0f : 1f;
    }
}""",
  ["Unity: <code>Time.timeScale = 0</code> stops physics and anything using scaled time; UI and input still run, and audio keeps playing unless you pause it.", "Godot: nodes stop processing when the tree is paused unless their Process Mode says otherwise."]),
 ("singleton-global-manager", "Create a Global Manager (Singleton / Autoload)", "Keep one object that survives scene changes, such as a score or game manager.",
  """# Project Settings -> Globals (Autoload): add game_manager.gd with name "GameManager".
extends Node

var score := 0

func add_score(n: int):
	score += n

# Anywhere else:  GameManager.add_score(10)""",
  """using UnityEngine;

public class GameManager : MonoBehaviour
{
    public static GameManager Instance { get; private set; }
    public int Score { get; private set; }

    void Awake()
    {
        if (Instance != null && Instance != this) { Destroy(gameObject); return; }
        Instance = this;
        DontDestroyOnLoad(gameObject);
    }

    public void AddScore(int n) { Score += n; }
}""",
  ["Godot's Autoload does this for you: the script is loaded once and available globally by name.", "Use globals sparingly; too many make code hard to test."]),
 ("trigger-collision", "Detect a Trigger or Pickup", "Run code when the player touches an area, such as a coin.",
  """# Add an Area2D with a CollisionShape2D and connect body_entered.
func _on_body_entered(body):
	if body.is_in_group("player"):
		queue_free()""",
  """using UnityEngine;

public class Pickup : MonoBehaviour
{
    void OnTriggerEnter2D(Collider2D other)
    {
        if (other.CompareTag("Player"))
            Destroy(gameObject);
    }
}""",
  ["Unity: the collider must have <b>Is Trigger</b> ticked, and at least one of the two objects needs a Rigidbody2D.", "Godot groups (set in the Node dock) play the role of Unity tags."]),
]
RECIPE_LINKS = [("How to %s in Godot and Unity" % t[0].lower() + t[1:], "/godot-unity-%s/" % s) if False else ("%s in Godot & Unity" % t, "/godot-unity-%s/" % s) for s, t, _, _, _, _ in RECIPES]
for s, t, d, gd, un, notes in RECIPES:
    inner = ("<p>%s</p>" % esc(d) + ENG_NOTE + ad() + "<h2>Godot 4 (GDScript)</h2>" + pre(gd) + "<h2>Unity (C#)</h2>" + pre(un) +
             "<h2>Notes</h2><ul>%s</ul>" % "".join("<li>%s</li>" % n for n in notes) +
             "<p><a href='%s/unity-to-godot-cheat-sheet/'>Unity → Godot cheat sheet →</a> · <a href='%s/game-dev-tools/'>Game dev calculators →</a></p>" % (PREFIX, PREFIX))
    dpage("/godot-unity-%s/" % s, "%s – Godot & Unity Code Example" % t, "%s in Godot & Unity" % t, "%s Side-by-side GDScript and C# code." % d, inner,
          faq=[("How do I %s in Godot?" % t.lower(), "See the GDScript example above, written for Godot 4.x."), ("How do I %s in Unity?" % t.lower(), "See the C# example above, which works in Unity 2022 LTS and Unity 6.")])
# ---- Unity -> Godot concept mapping (hand-written, one rich page)
MAP = [("GameObject", "Node", "A Godot scene is a tree of nodes. Nodes have a type (Node2D, Sprite2D, CharacterBody2D) instead of a generic container plus components."),
       ("Component / MonoBehaviour", "Script attached to a node (or a child node)", "In Godot, behavior comes from the node's type plus an attached script, or from child nodes."),
       ("Prefab", "Scene (.tscn) / PackedScene", "Any scene can be instanced inside another. Use <code>instantiate()</code>."),
       ("Instantiate(prefab)", "<code>scene.instantiate()</code> then <code>add_child()</code>", "Instancing does not add the node to the tree until you call add_child."),
       ("Destroy(gameObject)", "<code>queue_free()</code>", "Frees the node safely at the end of the frame."),
       ("Update()", "<code>_process(delta)</code>", "Called every rendered frame; delta is passed in."),
       ("FixedUpdate()", "<code>_physics_process(delta)</code>", "Runs at the fixed physics rate."),
       ("Awake() / Start()", "<code>_init()</code> / <code>_ready()</code>", "_ready runs once when the node and its children are in the tree."),
       ("Time.deltaTime", "<code>delta</code> parameter", "Passed to _process and _physics_process."),
       ("[SerializeField] / public field", "<code>@export</code>", "Shows the variable in the Inspector."),
       ("GetComponent&lt;T&gt;()", "<code>$ChildName</code> or <code>get_node(path)</code>", "Godot finds children by path; <code>@onready var x = $Child</code> caches them."),
       ("Tag", "Group", "<code>add_to_group(\"enemy\")</code>, <code>is_in_group(\"enemy\")</code>."),
       ("Debug.Log", "<code>print()</code>", "Output appears in the editor's Output panel."),
       ("Coroutine (yield return)", "<code>await</code> and signals", "<code>await get_tree().create_timer(1.0).timeout</code>."),
       ("UnityEvent / C# event", "Signal", "Declare with <code>signal</code>, emit with <code>.emit()</code>, connect with <code>.connect()</code>."),
       ("ScriptableObject", "Resource", "Custom data containers saved as .tres files."),
       ("Singleton (DontDestroyOnLoad)", "Autoload", "Project Settings → Globals."),
       ("Rigidbody2D", "RigidBody2D or CharacterBody2D", "CharacterBody2D with move_and_slide suits player characters; RigidBody2D suits simulated objects."),
       ("Collider2D", "CollisionShape2D (child of the physics node)", "Needs a shape resource assigned."),
       ("OnTriggerEnter2D", "Area2D <code>body_entered</code> signal", "Connect the signal to a method."),
       ("AudioSource", "AudioStreamPlayer / AudioStreamPlayer2D", "Call <code>play()</code>."),
       ("Animator", "AnimationPlayer / AnimationTree", "AnimationTree adds state machines and blending."),
       ("Camera", "Camera2D / Camera3D", "Camera2D has built-in smoothing."),
       ("Canvas (UI)", "Control nodes (inside CanvasLayer if needed)", "Containers and anchors handle layout."),
       ("SceneManager.LoadScene", "<code>get_tree().change_scene_to_file()</code>", "Takes a res:// path."),
       ("Time.timeScale = 0", "<code>get_tree().paused = true</code>", "Set each node's Process Mode for what keeps running."),
       ("Application.persistentDataPath", "<code>user://</code>", "Per-user writable storage.")]
UG = [("Unity ↔ Godot cheat sheet", "/unity-to-godot-cheat-sheet/")]
dpage("/unity-to-godot-cheat-sheet/", "Unity to Godot Cheat Sheet – Equivalent Concepts & Functions", "Unity to Godot Cheat Sheet",
      "What each common Unity concept is called in Godot 4: nodes, scenes, signals, resources and more.",
      ad() + ENG_NOTE + tbl(["Unity", "Godot 4 equivalent", "Notes"], [(a, b, c) for a, b, c in MAP]) +
      "<p>Concepts are close but not identical. Godot favors small scenes composed together; Unity favors GameObjects with several components.</p>"
      "<h2>Code examples</h2><div class='links'>%s</div>" % "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in RECIPE_LINKS),
      faq=[("What is the Godot equivalent of a Unity prefab?", "A scene. Save any node tree as a scene and instance it with instantiate()."), ("What replaces Unity coroutines in Godot?", "The await keyword, usually combined with a timer or signal.")])
dpage("/unity-lifecycle-order/", "Unity MonoBehaviour Lifecycle Order (Awake, Start, Update, …)", "Unity MonoBehaviour Lifecycle Order",
      "The order in which Unity calls event functions on a script.",
      ad() + tbl(["Function", "When it runs"], [("Awake", "When the script instance loads, before any Start. Runs even if the component is disabled (the GameObject must be active)."), ("OnEnable", "Each time the component is enabled."),
      ("Start", "Before the first frame update, only if the component is enabled."), ("FixedUpdate", "At a fixed time step, possibly several times per frame; use for physics."), ("Update", "Once per frame."),
      ("LateUpdate", "Once per frame after all Update calls; good for cameras."), ("OnDisable", "When the component is disabled or destroyed."), ("OnDestroy", "When the object is destroyed.")]) +
      "<p>Source for the order and semantics: the Unity Manual's 'Order of execution for event functions' page at <a href='%s' rel='noopener nofollow'>docs.unity3d.com</a>.</p>" % DOC_U[1])
dpage("/godot-node-callbacks/", "Godot Node Callbacks – _init, _ready, _process, _physics_process", "Godot Node Callbacks",
      "The main virtual functions a Godot 4 node script can implement.",
      ad() + tbl(["Function", "When it runs"], [("_init()", "When the object is created, before it enters the scene tree."), ("_enter_tree()", "When the node enters the scene tree."), ("_ready()", "Once, when the node and all its children are ready."),
      ("_process(delta)", "Every rendered frame."), ("_physics_process(delta)", "At a fixed physics rate; use for movement and physics."), ("_input(event)", "When an input event reaches the node."),
      ("_exit_tree()", "When the node leaves the scene tree.")]) +
      "<p>See the official Godot documentation (<a href='%s' rel='noopener nofollow'>docs.godotengine.org</a>) for the full list and ordering rules.</p>" % DOC_G[1])
# ---- tools
GD2 = [("Jump Physics Calculator", "/jump-physics-calculator/"), ("Frame-Rate Independent Lerp Calculator", "/framerate-independent-lerp-calculator/"), ("Audio Pitch & Decibel Calculator", "/audio-pitch-db-calculator/"),
       ("Integer Pixel Scale Calculator", "/integer-scale-calculator/"), ("Weighted Loot Table Calculator", "/weighted-loot-table-calculator/"), ("Godot & Unity Color Converter", "/godot-unity-color-converter/"),
       ("Projectile Range Calculator", "/projectile-range-calculator/"), ("Tilemap Size Calculator", "/tilemap-size-calculator/")]
GD2_REL = _rel(GD2 + [("Unity to Godot Cheat Sheet", "/unity-to-godot-cheat-sheet/")])
CC("jump-physics-calculator", "Jump Physics Calculator (Gravity & Jump Velocity)", "Pick the jump height and time to the top; get the gravity and initial velocity that produce it.", [fld("h", "Jump height (units)", "number", 120), fld("t", "Time to reach the top (s)", "number", 0.4)],
   "var g=2*v.h/(v.t*v.t),v0=2*v.h/v.t;return '<div class=\"res\">gravity '+f(g)+' · jump velocity '+f(v0)+'</div><p>Units per second². Formulas: g = 2h ÷ t², v₀ = 2h ÷ t. In Godot 2D, use a negative jump velocity because Y points down. Total airtime on flat ground is about '+f(2*v.t)+' s.</p>'", GD2_REL)
CC("framerate-independent-lerp-calculator", "Frame-Rate Independent Lerp Calculator", "Convert a per-frame smoothing factor tuned at 60 FPS so it behaves the same at any frame rate.", [fld("a", "Factor per frame at 60 FPS (0–1)", "number", 0.1)],
   "if(!(v.a>0&&v.a<1))return '<p>Use a value between 0 and 1.</p>';var r='';[30,60,120,144,240].forEach(function(fp){r+='<tr><td>'+fp+' FPS</td><td>'+f(1-Math.pow(1-v.a,60/fp))+'</td></tr>'});return '<table><tr><th>Frame rate</th><th>Factor per frame</th></tr>'+r+'</table><p>Formula: 1 − (1 − a)^(60 ÷ fps). Or use 1 − exp(−k × dt) directly with a decay rate k.</p>'", GD2_REL)
CC("audio-pitch-db-calculator", "Audio Pitch (Semitones) & Decibel Calculator", "Convert semitones to a pitch scale and decibels to a linear volume.", [fld("s", "Semitones (±)", "number", 3), fld("db", "Decibels (dB)", "number", -6)],
   "return '<p>Pitch multiplier for '+f(v.s)+' semitones: <b>'+f(Math.pow(2,v.s/12))+'</b> (pitch_scale in Godot, AudioSource.pitch in Unity).</p><p>Linear volume for '+f(v.db)+' dB: <b>'+f(Math.pow(10,v.db/20))+'</b> (−6 dB is about half amplitude).</p>'", GD2_REL,
   extra="<p>Formulas: pitch = 2^(semitones ÷ 12); linear = 10^(dB ÷ 20). Changing pitch this way also changes playback speed.</p>")
CC("integer-scale-calculator", "Integer Pixel Scale Calculator", "Largest whole-number scale for a pixel-art game on a given screen.", [fld("bw", "Game width (px)", "number", 320), fld("bh", "Game height (px)", "number", 180), fld("sw", "Screen width (px)", "number", 1920), fld("sh", "Screen height (px)", "number", 1080)],
   "var s=Math.max(1,Math.floor(Math.min(v.sw/v.bw,v.sh/v.bh)));var w=v.bw*s,h=v.bh*s;return '<div class=\"res\">'+s+'× scale</div><p>Output '+w+' × '+h+' px · border '+Math.max(0,v.sw-w)+' px horizontal, '+Math.max(0,v.sh-h)+' px vertical.</p>'", GD2_REL)
CC("weighted-loot-table-calculator", "Weighted Loot Table Calculator", "Enter one item per line as name,weight to see each item's drop chance.", [fld("t", "Items", "textarea", "Common,70\nUncommon,20\nRare,8\nLegendary,2")],
   "var L=(v.t||'').split(/\\n/).map(function(l){var p=l.split(',');return[p[0].trim(),parseFloat(p[1])]}).filter(function(x){return x[0]&&x[1]>0});var s=L.reduce(function(a,x){return a+x[1]},0);if(!s)return '<p>Add lines like Rare,8</p>';return '<table><tr><th>Item</th><th>Weight</th><th>Chance</th></tr>'+L.map(function(x){return '<tr><td>'+x[0].replace(/</g,'&lt;')+'</td><td>'+x[1]+'</td><td>'+f(x[1]/s*100)+'%</td></tr>'}).join('')+'</table><p>Total weight '+f(s)+'. Chance = weight ÷ total weight.</p>'", GD2_REL)
CC("godot-unity-color-converter", "Godot & Unity Color Converter", "Convert a HEX color to code for Godot (Color) and Unity (Color / Color32).", [fld("c", "Color", "color", "#3b82f6")],
   "var n=parseInt(v.c.slice(1),16),r=n>>16&255,g=n>>8&255,b=n&255;function q(x){return (x/255).toFixed(3)}return '<div style=\"height:40px;border-radius:8px;background:'+v.c+'\"></div><p>Godot: <code>Color(\"'+v.c+'\")</code> or <code>Color('+q(r)+', '+q(g)+', '+q(b)+')</code> (0–1 floats) or <code>Color8('+r+', '+g+', '+b+')</code></p><p>Unity: <code>new Color32('+r+', '+g+', '+b+', 255)</code> or <code>new Color('+q(r)+'f, '+q(g)+'f, '+q(b)+'f)</code></p>'", GD2_REL)
CC("projectile-range-calculator", "Projectile Range Calculator", "Range, peak height and flight time of a projectile launched from ground level.", [fld("v", "Launch speed", "number", 20), fld("a", "Angle (degrees)", "number", 45), fld("g", "Gravity", "number", 9.81)],
   "var th=v.a*Math.PI/180,R=v.v*v.v*Math.sin(2*th)/v.g,H=Math.pow(v.v*Math.sin(th),2)/(2*v.g),T=2*v.v*Math.sin(th)/v.g;return '<div class=\"res\">range '+f(R)+'</div><p>Peak height <b>'+f(H)+'</b> · flight time <b>'+f(T)+' s</b></p><p>Ignores air drag. Range = v² sin(2θ) ÷ g.</p>'", GD2_REL)
CC("tilemap-size-calculator", "Tilemap Size Calculator", "Pixel size of a tile map and how many tiles fit on screen.", [fld("mw", "Map width (tiles)", "number", 100), fld("mh", "Map height (tiles)", "number", 60), fld("ts", "Tile size (px)", "number", 16), fld("vw", "Screen width (px)", "number", 1280), fld("vh", "Screen height (px)", "number", 720)],
   "return '<div class=\"res\">'+(v.mw*v.ts)+' × '+(v.mh*v.ts)+' px</div><p>'+f(v.mw*v.mh)+' tiles. On screen: <b>'+f(v.vw/v.ts)+' × '+f(v.vh/v.ts)+'</b> tiles.</p>'", GD2_REL)
# ---- resources (links are to well-known official/community sites; not fetched at build time)
RES = [("Godot Engine (official)", "https://godotengine.org/", "Download the engine and read release news."), ("Godot documentation", "https://docs.godotengine.org/", "Official manual and class reference."),
       ("Unity Manual & Scripting API", "https://docs.unity3d.com/", "Official Unity documentation."), ("Unity Learn", "https://learn.unity.com/", "Official tutorials and courses."),
       ("itch.io", "https://itch.io/", "Indie game marketplace with free and paid assets and game jams."), ("OpenGameArt", "https://opengameart.org/", "Community art and audio; licenses vary per asset, so check each one."),
       ("Kenney", "https://kenney.nl/", "Game asset packs by Kenney; check the license listed on each pack."), ("Freesound", "https://freesound.org/", "Sound effects; licenses vary per sound.")]
dpage("/game-dev-resources/", "Game Development Resources – Godot, Unity, Free Assets & Learning", "Game Development Resources",
      "A short list of official documentation and asset sites for game developers.", ad() +
      "<div class='box'><ul>%s</ul><p>Links go to the sites' home pages and are not checked automatically. Always read the license of any asset before using it in a project you will release or sell.</p></div>" % "".join("<li><a href='%s' rel='noopener nofollow'>%s</a>: %s</li>" % (u, esc(n), esc(d)) for n, u, d in RES) +
      "<h2>Guides</h2><div class='links'>%s</div>" % "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in RECIPE_LINKS + UG + [("Unity lifecycle order", "/unity-lifecycle-order/"), ("Godot node callbacks", "/godot-node-callbacks/")]))
GDEV_LINKS_T.extend(GD2 + UG + [("Unity MonoBehaviour Lifecycle Order", "/unity-lifecycle-order/"), ("Godot Node Callbacks", "/godot-node-callbacks/"), ("Game Development Resources", "/game-dev-resources/")] + RECIPE_LINKS)
GD_HUB = ("<h2>Calculators</h2><div class='links'>%s</div><h2>Godot & Unity guides</h2><div class='links'>%s</div>" % (
    "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in GDEV_LINKS_T[:9] + GD2), "".join('<a href="%s%s">%s</a>' % (PREFIX, p, esc(t)) for t, p in UG + RECIPE_LINKS + [("Unity lifecycle order", "/unity-lifecycle-order/"), ("Godot node callbacks", "/godot-node-callbacks/"), ("Game dev resources", "/game-dev-resources/")])))
dpage("/game-dev-tools/", "Game Development Tools & Godot/Unity Guides – DPS, XP, Jump Physics", "Game Dev Tools & Godot/Unity Guides", "Calculators and code guides for game designers and developers.", GD_HUB + ad())
urls[:] = list(dict.fromkeys(urls))
popular.extend(GD2[:1] + UG)
