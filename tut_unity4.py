# Unity 6 specific tutorials: errors, effects, AI, mobile, performance. Loaded after the core series.
FX, FIX, CS, TD = "Visual effects and feel", "Fix and optimise", "Core systems", "3D"

U("fix-common-unity-errors", "Fix common Unity errors: NullReference, missing script, CS0246 and more", FIX, "Beginner", 15,
  "The Unity console errors beginners hit most, what each one means and how to fix it.",
  ["How to read a console error", "The fixes for the ten most common errors"],
  [("Read the error", "Click the red message in the **Console**. The first line is the error type, and the line under it shows the script and line number, like `PlayerController.cs:23`. Double-click it to jump to that line. Fix the **first** error first, since later ones are often caused by it. Compile errors (red `CSxxxx`) stop the game from entering Play mode."),
   ("NullReferenceException: Object reference not set", "Something on that line is `null`. Common causes: a field you forgot to drag in the Inspector, `GetComponent` returning nothing because the component is not on that object, or an object that was destroyed. Check each thing on the line:", """public Rigidbody2D rb;          // drag the object into this slot in the Inspector

void Awake()
{
    if (rb == null) rb = GetComponent<Rigidbody2D>();
    if (rb == null) Debug.LogError("No Rigidbody2D on " + name, this);
}
""", "C#", "`Debug.LogError(msg, this)` highlights the object in the Hierarchy when you click the message."),
   ("The other usual suspects", "- **CS0246: type or namespace could not be found**: a missing `using` line (`using UnityEngine.UI;`, `using TMPro;`, `using UnityEngine.InputSystem;`) or a package that is not installed.\n- **CS1002: ; expected** / **CS1513: } expected**: a missing semicolon or brace on or just above the line.\n- **The associated script cannot be loaded** / **script class cannot be found**: the file name and class name must match exactly, including capital letters, and the class must inherit from `MonoBehaviour`.\n- **The referenced script on this Behaviour is missing**: a component points to a deleted script. Remove the empty component or restore the script.\n- **MissingReferenceException**: you used an object that was destroyed. Check for `null` before use, or stop the code that still references it.\n- **MissingComponentException**: `GetComponent` result used without checking, or `[RequireComponent]` not set.\n- **IndexOutOfRangeException**: a list or array index is larger than its length. Check `Length` or `Count`.\n- **InvalidOperationException: You are trying to read Input using the UnityEngine.Input class**: your project uses the new Input System. Either switch **Project Settings → Player → Active Input Handling** to *Both*, or use the Input System API as in the [controls tutorial](/unity-tutorials/input-system-controls/).\n- **Can't add script component because the class cannot be found**: there is a compile error somewhere else. Fix the red errors first."),
   ("When the editor behaves oddly", "Save everything, close Unity and delete the project's `Library` folder. Unity rebuilds it on the next open (it takes a few minutes). It fixes most stuck-import and strange compile situations. Never delete `Assets`, `Packages` or `ProjectSettings`.")],
  fix=[("The error is gone but the problem is still there", "Warnings in yellow can matter too. Clear the Console, press Play again and read the first new message."),
       ("Errors appear only in a build", "Check the Player log, or build a Development Build and enable **Script Debugging** and the on-screen console.")],
  done="A faster debugging loop. For the Godot equivalents, see [fix common Godot errors](/godot-tutorials/fix-common-godot-errors/).")

U("navmesh-agent-pathfinding", "Pathfinding in Unity: NavMesh agents that chase and patrol", TD, "Intermediate", 25,
  "Bake a NavMesh and make enemies walk around obstacles to chase the player or patrol waypoints.",
  ["Installing AI Navigation and baking a NavMesh", "A NavMeshAgent that chases", "A patrol route with waypoints"],
  [("Set up the NavMesh", "Open **Window → Package Manager** and make sure **AI Navigation** is installed (it usually is in 3D templates). On your floor object add **Add Component → NavMesh Surface**, set it to collect *Render Meshes* or *Physics Colliders*, and click **Bake**. A blue overlay shows where agents can walk. Mark walls and crates as static obstacles by adding a **NavMesh Modifier** or by making them part of the baked geometry."),
   ("A chasing agent", "Add a **NavMesh Agent** component to your enemy and this script:", """using UnityEngine;
using UnityEngine.AI;

[RequireComponent(typeof(NavMeshAgent))]
public class ChaseAgent : MonoBehaviour
{
    public Transform target;
    public float repathInterval = 0.2f;

    NavMeshAgent agent;
    float timer;

    void Awake() => agent = GetComponent<NavMeshAgent>();

    void Update()
    {
        timer -= Time.deltaTime;
        if (timer <= 0f && target != null)
        {
            agent.SetDestination(target.position);
            timer = repathInterval;
        }
    }
}
""", "C#", "Re-pathing every frame is wasteful, so it updates five times a second. Speed, turning and stopping distance are on the agent component."),
   ("Patrol waypoints", "Create empty objects as waypoints, drag them into an array and move to the next when you arrive:", """using UnityEngine;
using UnityEngine.AI;

public class PatrolAgent : MonoBehaviour
{
    public Transform[] points;
    NavMeshAgent agent;
    int index;

    void Awake() => agent = GetComponent<NavMeshAgent>();
    void Start() { if (points.Length > 0) agent.SetDestination(points[0].position); }

    void Update()
    {
        if (agent.pathPending || points.Length == 0) return;
        if (agent.remainingDistance <= agent.stoppingDistance + 0.1f)
        {
            index = (index + 1) % points.Length;
            agent.SetDestination(points[index].position);
        }
    }
}
""", "C#", "Combine both scripts with a [state machine](/unity-tutorials/state-machine/): patrol until the player is seen, then chase."),
   ("2D games", "The built-in NavMesh is 3D. For 2D top-down games, either use the community NavMeshPlus package, or use a grid and A* algorithm of your own. The ideas are the same: a walkable area, a destination and a path.")],
  fix=[("`SetDestination` can only be called on an active agent that has been placed on a NavMesh", "The agent is not standing on the baked area. Move it so it touches the blue overlay, or bake again after moving geometry."),
       ("Agents walk through walls", "The walls are not part of the NavMesh bake. Mark them static or add a NavMesh Modifier set to *Not Walkable*, then re-bake.")],
  done="Smarter enemies. Related: [enemy chase AI](/unity-tutorials/enemy-chase-ai/).")

U("particle-system-effects", "Particle System effects: hits, dust, coins and explosions", FX, "Beginner", 20,
  "Create effects with the built-in Particle System and trigger them from scripts.",
  ["The modules that matter", "A hit-spark prefab", "Spawning effects from code"],
  [("Create and tweak one", "Right-click in the Hierarchy → **Effects → Particle System**. In the Inspector, the sections you use most: **Main** (duration, start lifetime, speed, size, colour, gravity), **Emission** (rate over time, or *Bursts* for one-shot effects), **Shape** (cone, circle, box), **Color over Lifetime** (fade out to transparent) and **Size over Lifetime**. For a hit spark: Duration 0.3, Looping off, Start Lifetime 0.3, Start Speed 5, Start Size 0.15, Emission rate 0 with one Burst of 12 at time 0, Shape: Circle, and Color over Lifetime fading to alpha 0."),
   ("Make it a prefab that cleans itself up", "Set **Main → Stop Action** to *Destroy* so the object removes itself when it ends. Drag the object into the Project window to make it a prefab. For 2D sprites, set the Renderer's **Material** to *Sprites-Default* and choose a **Sorting Layer**, otherwise it can hide behind your sprites."),
   ("Spawn from code", "", """using UnityEngine;

public class Health : MonoBehaviour
{
    public ParticleSystem hitEffect;
    public int hp = 3;

    public void TakeDamage(int amount, Vector3 hitPoint)
    {
        hp -= amount;
        if (hitEffect != null) Instantiate(hitEffect, hitPoint, Quaternion.identity);
        if (hp <= 0) Destroy(gameObject);
    }
}
""", "C#", "For effects that fire often (bullets, footsteps), reuse one with `ps.Play()` or use [object pooling](/unity-tutorials/object-pooling/)."),
   ("Change settings at runtime", "Modules are structs, so you must store them in a variable before changing them:", """var ps = GetComponent<ParticleSystem>();
var main = ps.main;
main.startColor = Color.red;
var emission = ps.emission;
emission.rateOverTime = 40f;
""", "C#")],
  fix=[("Nothing is visible in a 2D game", "Check the sorting layer and the material. The default particle material may be pink or hidden behind sprites."),
       ("It plays once and never again", "Call `ps.Stop(); ps.Play();` or `ps.Emit(count)` for repeated bursts on the same system.")],
  done="Effects with little work. Next: [screen shake and hit stop](/unity-tutorials/screen-shake-and-hit-stop/).")

U("coroutines-timers-and-awaitable", "Coroutines, timers and Awaitable in Unity", CS, "Intermediate", 20,
  "Wait, repeat and sequence things over time without cluttering Update.",
  ["Coroutines with `WaitForSeconds`", "`Invoke` and `InvokeRepeating`", "`async Awaitable` in Unity 6"],
  [("Coroutines", "A coroutine is a method that can pause with `yield return`. Start it with `StartCoroutine` and stop it with `StopCoroutine`:", """using System.Collections;
using UnityEngine;

public class Powerup : MonoBehaviour
{
    public float duration = 5f;

    public void Activate(PlayerMovement p) => StartCoroutine(Boost(p));

    IEnumerator Boost(PlayerMovement p)
    {
        p.speed *= 2f;
        yield return new WaitForSeconds(duration);
        p.speed /= 2f;
    }
}
""", "C#", "Other `yield` options: `null` (next frame), `WaitForSecondsRealtime` (ignores `timeScale`), `WaitUntil(() => condition)` and `WaitForFixedUpdate`. A coroutine stops if its object is disabled or destroyed."),
   ("Invoke", "For simple delays, `Invoke` is shorter:", """void Start()
{
    Invoke(nameof(Spawn), 2f);                 // once, after 2 seconds
    InvokeRepeating(nameof(Spawn), 1f, 3f);    // after 1 s, then every 3 s
}

void Spawn() { /* ... */ }
""", "C#", "Cancel with `CancelInvoke()`. Use `nameof` so a rename does not break it."),
   ("Awaitable in Unity 6", "Unity 6 adds `Awaitable`, so you can use `async/await` in MonoBehaviours without threading problems:", """using UnityEngine;

public class Intro : MonoBehaviour
{
    async Awaitable Start()
    {
        Debug.Log("Ready");
        await Awaitable.WaitForSecondsAsync(2f);
        Debug.Log("Go!");
        await Awaitable.NextFrameAsync();
    }
}
""", "C#", "Pass the object's `destroyCancellationToken` to calls if the code must stop when the object is destroyed: `await Awaitable.WaitForSecondsAsync(2f, destroyCancellationToken);`.")],
  fix=[("My coroutine never runs", "The method must return `IEnumerator` and you must call it with `StartCoroutine(Name())`, not as a plain method call."),
       ("My coroutine stops when I hide the object", "Disabling a GameObject stops its coroutines. Run it on a manager object that stays active.")],
  done="Timed gameplay without Update spaghetti. Related: [juice and easing](/unity-tutorials/tweening-and-juice/).")

U("physics-layers-and-collision-matrix", "Physics layers, the collision matrix and LayerMask in Unity", CS, "Intermediate", 20,
  "Control what collides with what, and write raycasts and overlap checks that only hit what you want.",
  ["Creating layers", "The Layer Collision Matrix", "LayerMask in raycasts and overlap checks"],
  [("Create layers", "Select any object, open the **Layer** dropdown at the top of the Inspector and choose **Add Layer**. Add layers like `Player`, `Enemy`, `Ground`, `PlayerBullet`, `Pickup`, then assign them to objects (and children if you ask)."),
   ("The collision matrix", "Open **Project Settings → Physics 2D** (or **Physics** for 3D) and scroll to the **Layer Collision Matrix**. Untick pairs that should pass through each other, for example `PlayerBullet` with `Player`, or `Enemy` with `Enemy`. This is cheaper and cleaner than checking tags in `OnCollisionEnter`."),
   ("LayerMask checks", "Expose a `LayerMask` in the Inspector and use it in physics queries:", """using UnityEngine;

public class GroundCheck : MonoBehaviour
{
    public LayerMask groundMask;
    public float radius = 0.15f;

    public bool IsGrounded => Physics2D.OverlapCircle(transform.position, radius, groundMask);

    void OnDrawGizmosSelected()
    {
        Gizmos.color = Color.yellow;
        Gizmos.DrawWireSphere(transform.position, radius);
    }
}
""", "C#", "For 3D use `Physics.CheckSphere(pos, radius, mask)` and `Physics.Raycast(origin, dir, out hit, dist, mask)`."),
   ("Set a layer from code", "", """gameObject.layer = LayerMask.NameToLayer("PlayerBullet");

// is object's layer inside a mask?
bool inMask = (mask.value & (1 << other.gameObject.layer)) != 0;
""", "C#")],
  fix=[("My raycast hits myself", "Put the player on its own layer and leave that layer out of the mask, or start the ray just outside the collider."),
       ("The mask does not seem to work", "In 2D use `Physics2D` calls with 2D colliders, and in 3D `Physics` with 3D colliders. They never mix.")],
  done="Predictable collisions. Related: the Godot version is [physics layers and masks](/godot-tutorials/physics-layers-and-masks/).")

U("procedural-dungeon-generation", "Procedural dungeon generation in Unity with a random walk and Tilemap", CS, "Intermediate", 25,
  "Generate a cave or dungeon floor by random walking and paint it on a Tilemap, with walls around it.",
  ["A random-walk generator", "Painting floor and wall tiles", "Making it repeatable with a seed"],
  [("The idea", "Start at a point, move one step in a random direction, mark the tile as floor and repeat a few hundred times. The result is a connected, cave-like area. Add walls on every empty tile next to a floor tile."),
   ("The generator", "Create a Tilemap (**2D Object → Tilemap → Rectangular**) with a `floor` and a `wall` Tile asset and attach:", """using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Tilemaps;

public class DungeonGenerator : MonoBehaviour
{
    public Tilemap map;
    public TileBase floorTile, wallTile;
    public int steps = 600;
    public int seed = 0;

    static readonly Vector2Int[] Dirs = { Vector2Int.up, Vector2Int.down, Vector2Int.left, Vector2Int.right };

    void Start() => Generate();

    [ContextMenu("Generate")]
    public void Generate()
    {
        map.ClearAllTiles();
        var rng = new System.Random(seed == 0 ? System.Environment.TickCount : seed);
        var floors = new HashSet<Vector2Int>();
        var pos = Vector2Int.zero;

        for (int i = 0; i < steps; i++)
        {
            floors.Add(pos);
            pos += Dirs[rng.Next(Dirs.Length)];
        }

        foreach (var f in floors) map.SetTile((Vector3Int)f, floorTile);

        foreach (var f in floors)
            foreach (var d in Dirs)
            {
                var n = f + d;
                if (!floors.Contains(n)) map.SetTile((Vector3Int)n, wallTile);
            }
    }
}
""", "C#", "Add a `TilemapCollider2D` to the wall layer (use a separate Tilemap for walls) so the player collides with them. Run it from the component's context menu in the editor to preview."),
   ("Improve it", "- **Rooms:** place a few rectangles first, then connect their centres with random walks.\n- **Spawn points:** put the player at the start position and the exit at the farthest tile from it.\n- **Seeds:** share a seed value so players can replay a favourite dungeon.\n\nTo design dungeons by hand, try the free [level editor with dungeon mode](/level-editor/) and import its output.")],
  fix=[("Walls appear on top of the floor", "Walls are placed only where there is no floor. If you draw them on the same tilemap, set walls last as above. Use a second Tilemap for physics."),
       ("The dungeon is a long line", "Four-direction random walks can wander. Increase steps, or restart from a random existing floor tile occasionally.")],
  done="Endless levels. Compare with the [Godot version](/godot-tutorials/procedural-dungeon-generation/).")

U("mobile-touch-controls-unity", "Mobile touch controls in Unity: on-screen joystick and buttons", CS, "Intermediate", 20,
  "Add a virtual joystick and jump button using the Input System's on-screen controls.",
  ["On-Screen Stick and On-Screen Button", "Binding them to your existing actions", "Only showing them on touch devices"],
  [("Make the controls", "In your Canvas, add a **UI → Image** called `Stick` (a circle) as a child of a larger `StickBase`. On `Stick` add the **On-Screen Stick** component. Set its **Control Path** to `<Gamepad>/leftStick` and **Movement Range** to about 60. For the jump button, make a UI Button (or Image) and add **On-Screen Button** with Control Path `<Gamepad>/buttonSouth`."),
   ("Bind your actions", "Your Input Action asset needs bindings for those paths. In the *Move* action add a Gamepad **Left Stick** binding, and in *Jump* a Gamepad **Button South** binding. The scripts that read `Move` and `Jump` from the [controls tutorial](/unity-tutorials/input-system-controls/) work unchanged, because the on-screen controls act like a gamepad."),
   ("Only on phones", "Hide them in the editor and on desktop:", """using UnityEngine;

public class ShowOnTouch : MonoBehaviour
{
    void Start()
    {
        bool touch = Application.isMobilePlatform || UnityEngine.InputSystem.Touchscreen.current != null;
        gameObject.SetActive(touch);
    }
}
""", "C#", "Test in the editor with **Window → Analysis → Input Debugger** or the Device Simulator (**Game view → Simulator**)."),
   ("Make it comfortable", "Place the stick at least a thumb's width from the screen edge, make buttons 100+ pixels, and keep the safe area in mind on phones with notches by using `Screen.safeArea`. Test on a real device.")],
  fix=[("The stick does not move the player", "Check the Control Path spelling and that the Move action is enabled and has a Gamepad binding."),
       ("Taps go through the UI", "Turn **Raycast Target** off on decorative images and keep it on the stick and buttons.")],
  done="A playable mobile layout. Compare with the [Godot version](/godot-tutorials/mobile-touch-controls/).")

U("shader-graph-sprite-flash", "Shader Graph for beginners: a hit flash shader for sprites", FX, "Intermediate", 25,
  "Build a Shader Graph that flashes a sprite white when hit, then control it from a script.",
  ["Creating a Sprite Unlit Shader Graph", "A Flash amount property", "Driving it with MaterialPropertyBlock"],
  [("Create the graph", "You need the Universal Render Pipeline (the 2D URP template has it). Right-click in Project → **Create → Shader Graph → URP → Sprite Unlit Shader Graph** and name it `SpriteFlash`. Double-click to open it. In the **Blackboard** (+) add a **Texture2D** property named `MainTex` and set its **Reference** to `_MainTex` (important for sprites). Add a **Float** property `Flash` with Reference `_Flash`, range 0 to 1."),
   ("Connect the nodes", "Drag `MainTex` into the graph and add a **Sample Texture 2D** node. Add a **Lerp** node: `A` = the sampled RGB, `B` = white (a Color node set to white), `T` = the `Flash` property. Connect Lerp's output to **Base Color** and the sample's **A** output to **Alpha** on the Fragment block. Save the asset. Right-click the graph → **Create → Material** and assign it to your SpriteRenderer."),
   ("Control it", "A `MaterialPropertyBlock` changes a value without creating a new material per object:", """using System.Collections;
using UnityEngine;

public class HitFlash : MonoBehaviour
{
    static readonly int FlashId = Shader.PropertyToID("_Flash");
    SpriteRenderer sr;
    MaterialPropertyBlock mpb;

    void Awake() { sr = GetComponent<SpriteRenderer>(); mpb = new MaterialPropertyBlock(); }

    public void Flash() { StopAllCoroutines(); StartCoroutine(Run()); }

    IEnumerator Run()
    {
        for (float t = 0; t < 0.15f; t += Time.deltaTime)
        {
            Set(1f - t / 0.15f);
            yield return null;
        }
        Set(0f);
    }

    void Set(float v)
    {
        sr.GetPropertyBlock(mpb);
        mpb.SetFloat(FlashId, v);
        sr.SetPropertyBlock(mpb);
    }
}
""", "C#", "Call `GetComponent<HitFlash>().Flash()` in your damage code. Use the same graph for a dissolve or an outline later.")],
  fix=[("The sprite turns invisible or white", "`MainTex` must have reference `_MainTex`, and the Alpha output must be connected, or SpriteRenderer cannot pass its texture in."),
       ("Shader Graph does not exist in the Create menu", "Install the Shader Graph package, and use a Universal Render Pipeline project.")],
  done="Your first custom shader. Compare with the [Godot shader tutorial](/godot-tutorials/first-canvas-item-shader/).")

U("urp-2d-lights", "2D lights in Unity URP: torches, shadows and a dark mood", FX, "Intermediate", 20,
  "Use the 2D Renderer for lit sprites: global light, point lights, shadows and a flickering torch.",
  ["The 2D Renderer and lit materials", "Point lights and shadow casters", "A flickering torch script"],
  [("Set up", "Use the **Universal 2D** template, or add a 2D Renderer to your URP asset. Sprites must use the **Sprite-Lit-Default** material to receive light. Add **Light → Global Light 2D** and lower its intensity (try 0.15) to make the scene dark."),
   ("Point lights and shadows", "Add **Light → Point Light 2D** for torches and lamps. Set colour, **Radius** and **Intensity**. Tick **Shadows → Enabled** and add a **Shadow Caster 2D** component (or **Composite Shadow Caster** with a Tilemap) to walls so they block light."),
   ("Flicker", "", """using UnityEngine;
using UnityEngine.Rendering.Universal;

[RequireComponent(typeof(Light2D))]
public class TorchFlicker : MonoBehaviour
{
    public float baseIntensity = 1.2f, amount = 0.25f, speed = 6f;
    Light2D lamp;
    float seed;

    void Awake() { lamp = GetComponent<Light2D>(); seed = Random.value * 100f; }

    void Update()
    {
        float n = Mathf.PerlinNoise(seed, Time.time * speed);
        lamp.intensity = baseIntensity + (n - 0.5f) * 2f * amount;
    }
}
""", "C#", "Perlin noise gives smooth flicker. Keep light counts low on mobile, since each light costs fill rate.")],
  fix=[("Sprites ignore the lights", "They use an unlit material. Switch to *Sprite-Lit-Default* or a Lit Shader Graph."),
       ("Shadows look wrong", "Shadow Casters need a closed shape. Use a Composite Shadow Caster with a Composite Collider on Tilemaps.")],
  done="Atmosphere with a few lights. Compare with the [Godot version](/godot-tutorials/2d-lights-and-shadows/).")

U("pixel-perfect-camera-unity", "Pixel-art setup in Unity: sharp sprites and the Pixel Perfect Camera", FX, "Beginner", 15,
  "Import settings and camera settings so pixel art stays crisp at any resolution.",
  ["Sprite import settings", "The Pixel Perfect Camera component", "Avoiding shimmer when scrolling"],
  [("Import settings", "Select your sprite sheets and set: **Pixels Per Unit** to your tile size (16 or 32), **Filter Mode: Point (no filter)**, **Compression: None**. Click Apply. Use the same PPU on every sprite so everything stays on one grid."),
   ("Pixel Perfect Camera", "On your Main Camera add **Pixel Perfect Camera** (the Universal RP version). Set **Assets Pixels Per Unit** to match, **Reference Resolution** to something like 320×180, and **Upscale Render Texture** on, so the game renders small and scales up with whole-number multipliers. Set the Game view to *Free Aspect* or a 16:9 size to preview."),
   ("Stop the shimmer", "Moving at fractional pixel positions makes pixels crawl. Cinemachine users add the **Cinemachine Pixel Perfect** extension. For your own movement, round the camera position to the pixel grid in `LateUpdate`:", """void LateUpdate()
{
    const float ppu = 16f;
    var p = transform.position;
    transform.position = new Vector3(Mathf.Round(p.x * ppu) / ppu, Mathf.Round(p.y * ppu) / ppu, p.z);
}
""", "C#", "Put this on the camera only if you are not using a follow script that overrides it; run the follow first, then the rounding.")],
  fix=[("Sprites look blurry", "Check the sprite's Filter Mode is Point and the Pixel Perfect Camera's PPU equals the sprites' PPU."),
       ("Black bars appear", "Pixel perfect scaling keeps whole-number zoom, so the leftover space is empty. Use *Crop Frame* options, or pick a reference resolution that fits your target ratio.")],
  done="Crisp retro visuals. Compare with the [Godot version](/godot-tutorials/pixel-perfect-setup/).")

U("screen-shake-and-hit-stop", "Screen shake and hit stop in Unity", FX, "Beginner", 15,
  "Two cheap tricks that make hits feel heavy: camera shake and a brief freeze.",
  ["A shake coroutine with no packages", "Hit stop with `Time.timeScale`", "Cinemachine Impulse"],
  [("Shake", "Attach to the camera (or the object Cinemachine controls, if you do not use an offset):", """using System.Collections;
using UnityEngine;

public class ScreenShake : MonoBehaviour
{
    public static ScreenShake I;
    void Awake() => I = this;

    public void Shake(float strength = 0.2f, float time = 0.2f) => StartCoroutine(Run(strength, time));

    IEnumerator Run(float strength, float time)
    {
        Vector3 origin = transform.localPosition;
        for (float t = 0; t < time; t += Time.unscaledDeltaTime)
        {
            float fade = 1f - t / time;
            transform.localPosition = origin + (Vector3)(Random.insideUnitCircle * strength * fade);
            yield return null;
        }
        transform.localPosition = origin;
    }
}
""", "C#", "Call `ScreenShake.I.Shake(0.3f, 0.25f)` when the player takes damage or something explodes."),
   ("Hit stop", "Freeze the game for a few frames when a strong hit lands. It must wait in **real** time, because scaled time stops at `timeScale` 0:", """using System.Collections;
using UnityEngine;

public class HitStopper : MonoBehaviour
{
    public void Do(float seconds = 0.06f) => StartCoroutine(Run(seconds));

    IEnumerator Run(float seconds)
    {
        Time.timeScale = 0f;
        yield return new WaitForSecondsRealtime(seconds);
        Time.timeScale = 1f;
    }
}
""", "C#", "Call `FindFirstObjectByType<HitStopper>().Do()` or keep a reference. If you use Cinemachine 3, `CinemachineImpulseSource.GenerateImpulse()` plus a `CinemachineImpulseListener` on the camera gives a professional shake without code.")],
  fix=[("The game stays frozen", "`WaitForSeconds` uses scaled time and never finishes at `timeScale` 0. Use `WaitForSecondsRealtime`."),
       ("The camera drifts after shaking", "Always restore the original position at the end, as above.")],
  done="Hits that feel good. Compare with the [Godot version](/godot-tutorials/screen-shake-and-hit-stop/).")

U("profiler-and-performance-basics", "Unity Profiler basics: find and fix lag", FIX, "Intermediate", 20,
  "Use the Profiler to find what is slow, and fix the five most common causes.",
  ["Opening the Profiler and reading it", "The common performance mistakes", "Profile a real device"],
  [("Open the Profiler", "**Window → Analysis → Profiler**. Press Play and watch the **CPU Usage** graph. Click a spike, then set the lower panel to **Hierarchy** and sort by **Time ms** to see which method used the most time. Aim for under 16.6 ms per frame for 60 fps. Check **Self ms** to see the cost of the method itself, not its children."),
   ("The usual suspects", "- **Calling `GetComponent`, `Find` or `FindObjectOfType` every frame.** Cache the result in `Awake`.\n- **Creating garbage every frame** (string concatenation, `new` lists, LINQ in `Update`). Reuse lists and use `StringBuilder`.\n- **`Instantiate` and `Destroy` in a loop.** Use [pooling](/unity-tutorials/object-pooling/).\n- **Too many active physics objects or colliders.** Use simple colliders and [layers](/unity-tutorials/physics-layers-and-collision-matrix/).\n- **`Debug.Log` in hot paths.** It is slow, especially in builds.\n- **Too many draw calls.** Use sprite atlases and share materials.", """// Before: slow
void Update() { GetComponent<Rigidbody2D>().linearVelocity = dir * speed; }

// After: cached
Rigidbody2D rb;
void Awake() => rb = GetComponent<Rigidbody2D>();
void Update() => rb.linearVelocity = dir * speed;
""", "C#", "In Unity 6 `Rigidbody2D.velocity` was renamed to `linearVelocity`."),
   ("Profile a build", "The editor adds overhead. Make a **Development Build** with **Autoconnect Profiler** ticked and the Profiler connects when you run it. On Android, connect the device by USB. Always test on the weakest device you want to support.")],
  fix=[("Spikes every few seconds", "That is usually garbage collection. Look for allocations in the **GC Alloc** column and remove them."),
       ("The editor feels slow but builds are fine", "Turn off Gizmos, close extra Inspector windows and avoid Deep Profile unless you need it.")],
  done="Smoother games. Compare with the [Godot version](/godot-tutorials/profiler-and-performance-basics/).")

U("unity-git-and-gitignore", "Use Git with Unity: the right .gitignore and settings", FIX, "Beginner", 15,
  "Back up your project with Git without committing gigabytes of generated files.",
  ["Project settings that make Git work", "A `.gitignore` for Unity", "Large files with Git LFS"],
  [("Project settings", "In **Project Settings → Editor**, set **Version Control Mode** to *Visible Meta Files* and **Asset Serialization Mode** to *Force Text*. Unity then stores readable files and `.meta` files that Git can track. Always commit the `.meta` files, or references between assets break."),
   ("The .gitignore", "Create a `.gitignore` at the project root:", """# Unity generated
[Ll]ibrary/
[Tt]emp/
[Oo]bj/
[Bb]uild/
[Bb]uilds/
[Ll]ogs/
[Uu]ser[Ss]ettings/
[Mm]emoryCaptures/

# IDE
.vs/
.idea/
.vscode/
*.csproj
*.sln
*.suo
*.user

# Builds
*.apk
*.aab
*.unitypackage
""", "gitignore", "Commit `Assets/`, `Packages/` and `ProjectSettings/`. Everything else can be rebuilt."),
   ("Large files", "Textures, audio and models make repositories huge. Install **Git LFS** and track them:", """git lfs install
git lfs track "*.psd" "*.png" "*.wav" "*.fbx"
git add .gitattributes
git add .
git commit -m "Initial commit"
""", "bash", "GitHub gives each account limited LFS storage, so check the current limits. For a solo 2D project without huge files, plain Git is usually fine."),
   ("Avoid merge pain", "Scenes and prefabs are text files that conflict easily when two people edit them. Split big scenes into prefabs, commit often and tell your team before editing a shared scene.")],
  fix=[("Git shows thousands of changed files", "The `Library` folder was not ignored. Add it to `.gitignore` and run `git rm -r --cached Library`."),
       ("Missing references after cloning", "The `.meta` files were not committed. Add them and commit again.")],
  done="Safe backups. Compare with the [Godot version](/godot-tutorials/godot-git-and-gitignore/).")
