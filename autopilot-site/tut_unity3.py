# Unity 6 visual novel tutorials (track "Visual novels"). Slugs match tut_godot3.py.
V = "Visual novels"

U("visual-novel-script-parser", "Visual novel in Unity, part 1: a script format and runner", V, "Intermediate", 30,
  "Store a whole story as JSON and write a small runner that plays lines, backgrounds, sprites, choices and flags.",
  ["Why a visual novel should be data, not code", "A JSON story format that Unity's `JsonUtility` can read", "A runner that raises C# events for the UI"],
  [("Plan: data in, events out", "A visual novel is mostly text. Write the story as **data** (JSON) and write one small **runner** that reads it and tells the UI what to show through events. Over six parts you add the screen, choices, saving and polish on top. If you only want to write a story without coding an engine, [Ren'Py](/renpy-tutorials/make-your-first-visual-novel/) or Yarn Spinner and Ink for Unity are good choices; build your own when you want full control."),
   ("The story file", "Create `Assets/Resources/story.json`. `JsonUtility` needs fixed field names and arrays instead of dictionaries, so each command is one object with optional fields (empty means unused):", """{
  "start": "intro",
  "scenes": [
    { "id": "intro", "cmds": [
      { "bg": "room" },
      { "music": "calm" },
      { "show": "mara", "pos": "left", "expr": "happy" },
      { "who": "Mara", "text": "You made it! I was worried." },
      { "text": "She hands you a cup of tea." },
      { "choices": [
        { "text": "Thank her", "addVar": "trust", "addValue": 1, "jump": "thanks" },
        { "text": "Ignore her", "jump": "cold" }
      ] }
    ] },
    { "id": "thanks", "cmds": [
      { "who": "Mara", "text": "Anytime." },
      { "jump": "end" }
    ] },
    { "id": "cold", "cmds": [
      { "show": "mara", "pos": "left", "expr": "sad" },
      { "who": "Mara", "text": "Oh. Okay." },
      { "jump": "end" }
    ] },
    { "id": "end", "cmds": [ { "text": "THE END" } ] }
  ]
}
""", "JSON", "Keep an eye on the one big difference from the Godot version: a flat command type with every field present. If you prefer dictionaries and nicer JSON, install the Newtonsoft JSON package (`com.unity.nuget.newtonsoft-json`) and use `JsonConvert`."),
   ("The data classes", "Create `StoryData.cs`:", """using System;

[Serializable]
public class Choice
{
    public string text;
    public string jump;
    public string addVar;
    public int addValue;
    public string ifVar;
    public int ifAtLeast;
}

[Serializable]
public class Cmd
{
    public string who, text;
    public string bg, music, sfx;
    public string show, hide, pos, expr;
    public string jump;
    public string setVar; public int value;
    public string ifVar; public int ifAtLeast;
    public Choice[] choices;
}

[Serializable]
public class SceneData
{
    public string id;
    public Cmd[] cmds;
}

[Serializable]
public class Story
{
    public string start;
    public SceneData[] scenes;
}
""", "C#", "`JsonUtility` fills in missing numeric fields with `0` and missing strings with `null`, so test with `string.IsNullOrEmpty`."),
   ("The runner", "Create `VNRunner.cs` and put it on an empty GameObject called `VN`. It never touches the UI directly:", """using System;
using System.Collections.Generic;
using UnityEngine;

public class VNRunner : MonoBehaviour
{
    public static VNRunner I;

    public event Action<string, string> OnLine;
    public event Action<string> OnBackground, OnMusic, OnSfx, OnHide;
    public event Action<string, string, string> OnShow;
    public event Action<Choice[]> OnChoices;
    public event Action OnReset, OnFinished;

    public Dictionary<string, int> vars = new();
    public string sceneId; public int pc;
    public string stateBg, stateMusic, lastWho, lastText;
    public Dictionary<string, (string pos, string expr)> stateSprites = new();
    public Choice[] pending;

    Story story;
    readonly Dictionary<string, Cmd[]> scenes = new();

    void Awake()
    {
        I = this;
        story = JsonUtility.FromJson<Story>(Resources.Load<TextAsset>("story").text);
        foreach (var s in story.scenes) scenes[s.id] = s.cmds;
    }

    void Start() => GoTo(story.start);   // UI subscribes in OnEnable, which runs before Start

    public int Get(string key) => vars.TryGetValue(key, out var v) ? v : 0;
    static bool Has(string s) => !string.IsNullOrEmpty(s);

    public void GoTo(string id) { sceneId = id; pc = 0; Advance(); }

    public void Advance()
    {
        pending = null;
        var cmds = scenes[sceneId];
        while (pc < cmds.Length)
        {
            var c = cmds[pc++];
            if (Has(c.ifVar) && Get(c.ifVar) < c.ifAtLeast) continue;

            if (Has(c.bg)) { stateBg = c.bg; OnBackground?.Invoke(c.bg); }
            else if (Has(c.music)) { stateMusic = c.music; OnMusic?.Invoke(c.music); }
            else if (Has(c.sfx)) OnSfx?.Invoke(c.sfx);
            else if (Has(c.show))
            {
                string pos = Has(c.pos) ? c.pos : "center", expr = Has(c.expr) ? c.expr : "normal";
                stateSprites[c.show] = (pos, expr);
                OnShow?.Invoke(c.show, pos, expr);
            }
            else if (Has(c.hide)) { stateSprites.Remove(c.hide); OnHide?.Invoke(c.hide); }
            else if (Has(c.setVar)) vars[c.setVar] = c.value;
            else if (Has(c.jump)) { GoTo(c.jump); return; }
            else if (c.choices != null && c.choices.Length > 0) { pending = c.choices; OnChoices?.Invoke(pending); return; }
            else if (Has(c.text)) { lastWho = c.who ?? ""; lastText = c.text; OnLine?.Invoke(lastWho, lastText); return; }
        }
        OnFinished?.Invoke();
    }

    public void Choose(Choice o)
    {
        if (Has(o.addVar)) vars[o.addVar] = Get(o.addVar) + o.addValue;
        GoTo(o.jump);
    }

    public void RaiseReset() => OnReset?.Invoke();
}
""", "C#", "Note the `return` after `OnLine` and `OnChoices`: the runner stops and waits for the UI to call `Advance()` or `Choose()`. Events may be raised before anyone subscribed if you move `GoTo` into `Awake`, so keep it in `Start`.")],
  fix=[("`NullReferenceException` on `Resources.Load`", "The file must be inside a folder named `Resources` and named exactly `story` (the extension is not part of the name)."),
       ("Everything in `cmds` is null", "`JsonUtility` only fills public fields or `[SerializeField]` fields of `[Serializable]` classes, and it does not support dictionaries. Check the class and field names match the JSON.")],
  faq=[("Should I use Yarn Spinner or Ink instead?", "They are good packages with their own writing languages and editor support. Building your own, as in this series, gives you full control and teaches how they work."),
       ("Can I use ScriptableObjects instead of JSON?", "Yes, and designers like them. JSON is easier for writers working outside Unity and for translating a script.")],
  done="A runner that understands your story. Next: [the screen and UI](/unity-tutorials/visual-novel-scene-ui/). Compare with the [Godot version](/godot-tutorials/visual-novel-script-parser/).")

U("visual-novel-scene-ui", "Visual novel in Unity, part 2: backgrounds, sprites and a dialogue box", V, "Intermediate", 30,
  "Build the screen with Canvas and TextMeshPro: a background, character sprites at left, centre and right, and a typewriter dialogue box.",
  ["The Canvas layout", "Showing backgrounds and sprites from events", "A typewriter textbox you click to skip"],
  [("The Canvas", "Create a **UI → Canvas** and set its Canvas Scaler to **Scale With Screen Size**, reference resolution 1920×1080. Add under it:\n\n1. `Background` (Image, stretch to fill, **Preserve Aspect** on)\n2. `BackgroundFade` (Image, the same, on top, alpha 0)\n3. `Sprites` (empty RectTransform, stretch)\n4. `Box` (Image anchored to the bottom, about 280 px tall) with `Name` and `Body` (TextMeshPro - Text (UI))\n5. `Choices` (a panel with a **Vertical Layout Group** and **Content Size Fitter**, centred, inactive)\n\nImport sprites into `Assets/Resources/Art/` as **Sprite (2D and UI)**, named `bg_room`, `mara_happy` (character_expression). Turn **Raycast Target** off on every Image that is not a button."),
   ("The UI script", "Create `VNUI.cs` on the Canvas and drag the fields in. It subscribes in `OnEnable`, which runs before the runner's `Start`:", """using System.Collections;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.InputSystem;
using UnityEngine.UI;

public class VNUI : MonoBehaviour
{
    public Image background, backgroundFade;
    public RectTransform sprites;
    public TMP_Text nameText, body;
    public GameObject choicesPanel;

    readonly Dictionary<string, Image> shown = new();
    Coroutine typer;
    public bool typing;

    static float XFor(string pos) => pos == "left" ? 0.2f : pos == "right" ? 0.8f : 0.5f;

    void OnEnable()
    {
        var vn = VNRunner.I;
        vn.OnLine += ShowLine;
        vn.OnBackground += SetBackground;
        vn.OnShow += ShowSprite;
        vn.OnHide += HideSprite;
        vn.OnReset += ResetView;
    }

    void OnDisable()
    {
        var vn = VNRunner.I;
        if (vn == null) return;
        vn.OnLine -= ShowLine;
        vn.OnBackground -= SetBackground;
        vn.OnShow -= ShowSprite;
        vn.OnHide -= HideSprite;
        vn.OnReset -= ResetView;
    }

    void Update()
    {
        bool click = Mouse.current != null && Mouse.current.leftButton.wasPressedThisFrame
                     && !EventSystem.current.IsPointerOverGameObject();
        bool key = Keyboard.current != null && (Keyboard.current.spaceKey.wasPressedThisFrame || Keyboard.current.enterKey.wasPressedThisFrame);
        if (click || key) Next();
    }

    public void Next()
    {
        if (choicesPanel.activeSelf) return;
        if (typing) FinishTyping();
        else VNRunner.I.Advance();
    }

    void ShowLine(string who, string line)
    {
        nameText.text = who;
        nameText.gameObject.SetActive(who != "");
        body.text = line;
        if (typer != null) StopCoroutine(typer);
        typer = StartCoroutine(Type());
    }

    IEnumerator Type()
    {
        typing = true;
        body.maxVisibleCharacters = 0;
        body.ForceMeshUpdate();
        int total = body.textInfo.characterCount;
        for (int i = 1; i <= total; i++)
        {
            body.maxVisibleCharacters = i;
            yield return new WaitForSecondsRealtime(0.03f);
        }
        FinishTyping();
    }

    public void FinishTyping()
    {
        if (typer != null) StopCoroutine(typer);
        typer = null;
        body.maxVisibleCharacters = 99999;
        typing = false;
    }

    void SetBackground(string id) => background.sprite = Resources.Load<Sprite>("Art/bg_" + id);

    void ShowSprite(string id, string pos, string expr)
    {
        var spr = Resources.Load<Sprite>($"Art/{id}_{expr}");
        if (spr == null) { Debug.LogWarning($"Missing sprite Art/{id}_{expr}"); return; }
        if (!shown.TryGetValue(id, out var img))
        {
            var go = new GameObject(id, typeof(RectTransform), typeof(Image));
            go.transform.SetParent(sprites, false);
            img = go.GetComponent<Image>();
            img.raycastTarget = false;
            shown[id] = img;
        }
        img.sprite = spr;
        var rt = img.rectTransform;
        float k = 950f / spr.rect.height;            // sprite height in reference pixels
        rt.sizeDelta = spr.rect.size * k;
        rt.anchorMin = rt.anchorMax = new Vector2(XFor(pos), 0f);
        rt.pivot = new Vector2(0.5f, 0f);
        rt.anchoredPosition = Vector2.zero;
    }

    void HideSprite(string id)
    {
        if (shown.TryGetValue(id, out var img)) { Destroy(img.gameObject); shown.Remove(id); }
    }

    void ResetView()
    {
        foreach (var img in shown.Values) Destroy(img.gameObject);
        shown.Clear();
    }
}
""", "C#", "Press Play. Click or press Space to finish a line, then again for the next. The `IsPointerOverGameObject` check keeps clicks on choice buttons from also advancing the story.")],
  fix=[("Clicking a button also advances the story", "That is the `IsPointerOverGameObject` check's job. Make sure the scene has an **EventSystem** and that the button's Image has **Raycast Target** on."),
       ("`Keyboard.current` is always null", "Open Project Settings → Player → Active Input Handling and select **Input System Package** (or Both), then restart the editor."),
       ("Sprites look blurry", "Turn off compression on the sprite import settings, or use a higher Max Size.")],
  done="A screen that shows the story. Next: [choices and flags](/unity-tutorials/visual-novel-choices-and-flags/). Compare with the [Godot version](/godot-tutorials/visual-novel-scene-ui/).")

U("visual-novel-choices-and-flags", "Visual novel in Unity, part 3: choices, flags and conditions", V, "Intermediate", 25,
  "Instantiate choice buttons from a prefab, change variables, hide options until they are earned and branch to different endings.",
  ["A choice button prefab", "Variables and conditions in the JSON", "Endings that depend on flags"],
  [("Make a button prefab", "Create a **UI → Button - TextMeshPro**, set a minimum height of about 64 (add a **Layout Element**), style it and drag it into the Project window to make a prefab named `ChoiceButton`. Delete it from the scene."),
   ("Show the choices", "Add to `VNUI` a `public Button choicePrefab;` and a `public Transform choicesRoot;` (the panel's transform). Subscribe with `vn.OnChoices += ShowChoices;` in `OnEnable` and unsubscribe in `OnDisable`:", """void ShowChoices(Choice[] options)
{
    foreach (Transform t in choicesRoot) Destroy(t.gameObject);
    foreach (var opt in options)
    {
        if (!string.IsNullOrEmpty(opt.ifVar) && VNRunner.I.Get(opt.ifVar) < opt.ifAtLeast) continue;
        var b = Instantiate(choicePrefab, choicesRoot);
        b.GetComponentInChildren<TMP_Text>().text = opt.text;
        var captured = opt;                        // avoid closing over the loop variable
        b.onClick.AddListener(() =>
        {
            choicesPanel.SetActive(false);
            VNRunner.I.Choose(captured);
        });
    }
    choicesPanel.SetActive(true);
}
""", "C#", "In C# 5+ `foreach` variables are safe to capture, but copying keeps the intent clear."),
   ("Variables in the story", "A choice can have `addVar`/`addValue` to change a number, and `ifVar`/`ifAtLeast` to appear only when earned. A command can also have `ifVar` and `ifAtLeast`, so a chain of jumps picks an ending:", """{ "id": "cafe", "cmds": [
  { "who": "Mara", "text": "Want to walk home together?" },
  { "choices": [
    { "text": "Of course", "addVar": "trust", "addValue": 1, "jump": "walk" },
    { "text": "Share the secret", "ifVar": "trust", "ifAtLeast": 2, "jump": "secret" },
    { "text": "Maybe next time", "jump": "alone" }
  ] }
] },
{ "id": "decide", "cmds": [
  { "ifVar": "trust", "ifAtLeast": 3, "jump": "good_end" },
  { "ifVar": "trust", "ifAtLeast": 1, "jump": "okay_end" },
  { "jump": "bad_end" }
] }
""", "JSON", "In `decide`, each command is skipped unless its condition holds, so the first matching ending wins. Put the strictest condition first."),
   ("Flags", "For yes/no events use `setVar` and `value`: `{ \"setVar\": \"saved_cat\", \"value\": 1 }`, and test it with `ifVar: \"saved_cat\", ifAtLeast: 1`. Name flags by what happened (`saved_cat`), not by number."),
   ("Test fast", "Add a debug shortcut such as `if (Keyboard.current.f5Key.wasPressedThisFrame) { VNRunner.I.vars[\"trust\"] = 3; VNRunner.I.GoTo(\"decide\"); }` in `Update` inside `#if UNITY_EDITOR ... #endif` so it never ships.")],
  fix=[("The first command with an empty condition is skipped", "`ifAtLeast` defaults to 0, so `Get(var) < 0` is false and the command runs. Only set `ifVar` when you mean a condition."),
       ("Buttons stack up between choices", "Destroy the old children first, as in `ShowChoices` above.")],
  done="Branching with consequences. Next: [saving and loading](/unity-tutorials/visual-novel-save-and-load/). Compare with the [Godot version](/godot-tutorials/visual-novel-choices-and-flags/).")

U("visual-novel-save-and-load", "Visual novel in Unity, part 4: save and load slots", V, "Intermediate", 25,
  "Save the position in the story, variables and what is on screen to a JSON file and restore it.",
  ["What a visual novel save contains", "Writing JSON to `persistentDataPath`", "Restoring the screen, line and pending choices"],
  [("What to save", "The scene id, the command index, the variables, the background and music, the sprites on screen and the last line. `JsonUtility` cannot save dictionaries, so we store them as parallel arrays."),
   ("The save class", "", """using System;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

[Serializable]
public class SpriteState { public string id, pos, expr; }

[Serializable]
public class SaveData
{
    public string scene; public int pc;
    public string bg, music, who, text;
    public string[] varKeys; public int[] varVals;
    public SpriteState[] sprites;
    public Choice[] pending;
}

public static class SaveSystem
{
    static string PathFor(int slot) => Path.Combine(Application.persistentDataPath, $"save_{slot}.json");
    public static bool Has(int slot) => File.Exists(PathFor(slot));

    public static void Save(int slot)
    {
        var vn = VNRunner.I;
        var d = new SaveData
        {
            scene = vn.sceneId, pc = vn.pc, bg = vn.stateBg, music = vn.stateMusic,
            who = vn.lastWho, text = vn.lastText, pending = vn.pending,
        };
        d.varKeys = new List<string>(vn.vars.Keys).ToArray();
        d.varVals = new int[d.varKeys.Length];
        for (int i = 0; i < d.varKeys.Length; i++) d.varVals[i] = vn.vars[d.varKeys[i]];
        var list = new List<SpriteState>();
        foreach (var kv in vn.stateSprites) list.Add(new SpriteState { id = kv.Key, pos = kv.Value.pos, expr = kv.Value.expr });
        d.sprites = list.ToArray();
        File.WriteAllText(PathFor(slot), JsonUtility.ToJson(d));
    }

    public static void Load(int slot)
    {
        var d = JsonUtility.FromJson<SaveData>(File.ReadAllText(PathFor(slot)));
        VNRunner.I.Restore(d);
    }
}
""", "C#", "On WebGL `persistentDataPath` is backed by the browser's IndexedDB, and writes may need a short moment to flush. Test a WebGL build before promising web saves."),
   ("Restore in the runner", "Add to `VNRunner`:", """public void Restore(SaveData d)
{
    sceneId = d.scene; pc = d.pc;
    vars.Clear();
    for (int i = 0; i < d.varKeys.Length; i++) vars[d.varKeys[i]] = d.varVals[i];
    stateBg = d.bg; stateMusic = d.music; lastWho = d.who ?? ""; lastText = d.text;
    stateSprites.Clear();
    OnReset?.Invoke();
    if (Has(stateBg)) OnBackground?.Invoke(stateBg);
    if (Has(stateMusic)) OnMusic?.Invoke(stateMusic);
    foreach (var s in d.sprites)
    {
        stateSprites[s.id] = (s.pos, s.expr);
        OnShow?.Invoke(s.id, s.pos, s.expr);
    }
    pending = d.pending;
    if (pending != null && pending.Length > 0) OnChoices?.Invoke(pending);
    else OnLine?.Invoke(lastWho, lastText);
}
""", "C#"),
   ("Quick keys", "In `VNUI.Update`: **F1** saves slot 1 and **F2** loads it.", """if (Keyboard.current.f1Key.wasPressedThisFrame) SaveSystem.Save(1);
if (Keyboard.current.f2Key.wasPressedThisFrame && SaveSystem.Has(1)) SaveSystem.Load(1);
""", "C#", "Later, build a save screen with a grid of slot buttons. Capture a thumbnail with `ScreenCapture.CaptureScreenshotAsTexture()` and store a PNG next to the JSON.")],
  fix=[("Choices vanish after loading", "`pending` is only saved if you assign it, as above, and the UI must be subscribed to `OnChoices` (part 3)."),
       ("`JsonUtility` returns null `pending` for an empty array", "Check for `null` as well as `Length == 0`.")],
  done="Persistent progress. Next: [auto, skip and backlog](/unity-tutorials/visual-novel-auto-skip-backlog/). Compare with the [Godot version](/godot-tutorials/visual-novel-save-and-load/).")

U("visual-novel-auto-skip-backlog", "Visual novel in Unity, part 5: auto mode, skip and a text backlog", V, "Intermediate", 25,
  "Auto-advance, fast skip while a key is held and a scrolling history of past lines.",
  ["Auto mode that waits for the typewriter", "Skip while holding Ctrl", "A backlog panel with a ScrollRect"],
  [("Auto mode", "Add to `VNUI`:", """public bool autoMode;
Coroutine autoRoutine;

public void ToggleAuto() { autoMode = !autoMode; if (autoMode && !typing) StartAuto(); }

void StartAuto()
{
    if (autoRoutine != null) StopCoroutine(autoRoutine);
    autoRoutine = StartCoroutine(AutoAdvance());
}

IEnumerator AutoAdvance()
{
    yield return new WaitForSecondsRealtime(1f + body.text.Length * 0.04f);
    if (autoMode && !typing && !choicesPanel.activeSelf) VNRunner.I.Advance();
}
""", "C#", "Call `if (autoMode) StartAuto();` at the end of `FinishTyping`, and stop `autoRoutine` at the start of `ShowLine` so an old wait cannot skip a new line."),
   ("Skip and keys", "In `Update`, holding Ctrl fast-forwards by calling `Next()` each frame. **A** toggles auto and **B** toggles the backlog:", """var kb = Keyboard.current;
if (kb != null)
{
    if (kb.aKey.wasPressedThisFrame) ToggleAuto();
    if (kb.bKey.wasPressedThisFrame) ToggleBacklog();
    if (kb.ctrlKey.isPressed && !backlog.activeSelf) Next();
}
""", "C#", "A friendlier skip only fast-forwards text the player has already seen. Keep a `HashSet<string>` of `sceneId + \":\" + pc` and only skip lines in that set."),
   ("The backlog", "In the runner add `public List<(string who, string text)> history = new();` and add `history.Add((lastWho, lastText));` just before `OnLine?.Invoke`. In the UI, make a `Backlog` panel (inactive) with a **Scroll View** whose Content has a **Vertical Layout Group**, a **Content Size Fitter** (Vertical: Preferred Size) and one `TMP_Text` called `logText`:", """public GameObject backlog;
public TMP_Text logText;
public ScrollRect logScroll;

void ToggleBacklog()
{
    backlog.SetActive(!backlog.activeSelf);
    if (!backlog.activeSelf) return;
    var sb = new System.Text.StringBuilder();
    foreach (var (who, text) in VNRunner.I.history)
    {
        if (who != "") sb.Append("<b>").Append(who).Append("</b>\\n");
        sb.Append(text).Append("\\n\\n");
    }
    logText.text = sb.ToString();
    Canvas.ForceUpdateCanvases();
    logScroll.verticalNormalizedPosition = 0f;     // scroll to the newest line
}
""", "C#", "Enable **Rich Text** on the TMP text so `<b>` works. To keep the backlog across saves, add `history` to `SaveData` as arrays."),
   ("A hide-UI key", "Players like to see the art. Toggle the dialogue `Box` with **H** and show it again on any click.")],
  fix=[("Auto mode double-advances", "Stop the old auto routine at the start of `ShowLine`, and check `typing` before calling `Advance`."),
       ("The backlog opens at the top", "Call `Canvas.ForceUpdateCanvases()` before setting `verticalNormalizedPosition`, as above.")],
  done="A VN that feels modern. Last: [transitions and audio](/unity-tutorials/visual-novel-transitions-and-audio/). Compare with the [Godot version](/godot-tutorials/visual-novel-auto-skip-backlog/).")

U("visual-novel-transitions-and-audio", "Visual novel in Unity, part 6: fades, crossfades and music", V, "Intermediate", 25,
  "Cross-fade backgrounds, fade sprites in, crossfade music with two AudioSources and play sound effects from the story.",
  ["Background crossfade with two Images", "Sprite fade-in", "Music crossfade and sound effects"],
  [("Background crossfade", "Replace `SetBackground` in `VNUI`. The new image fades in on `backgroundFade`, then the real background takes over:", """void SetBackground(string id)
{
    var spr = Resources.Load<Sprite>("Art/bg_" + id);
    if (background.sprite == null) { background.sprite = spr; return; }
    StartCoroutine(Fade(spr));
}

IEnumerator Fade(Sprite spr)
{
    backgroundFade.sprite = spr;
    for (float t = 0; t < 0.6f; t += Time.unscaledDeltaTime)
    {
        backgroundFade.color = new Color(1, 1, 1, t / 0.6f);
        yield return null;
    }
    background.sprite = spr;
    backgroundFade.color = new Color(1, 1, 1, 0);
}
""", "C#", "Subscribe `VNRunner.I.OnMusic` and `OnSfx` in `OnEnable` as well, for the next steps."),
   ("Sprite fade-in", "When a sprite is newly created in `ShowSprite`, set its colour alpha to 0 and run a short fade:", """IEnumerator FadeIn(Image img)
{
    for (float t = 0; t < 0.3f; t += Time.unscaledDeltaTime)
    {
        img.color = new Color(1, 1, 1, t / 0.3f);
        yield return null;
    }
    img.color = Color.white;
}
""", "C#", "Start it with `StartCoroutine(FadeIn(img));` only when the sprite was just created. Expression changes on a shown sprite swap instantly."),
   ("Music crossfade", "Add two `AudioSource` components (Loop on, Play On Awake off) to a child object, plus a third for sound effects. Put OGG files in `Resources/Audio/`:", """public AudioSource musicA, musicB, sfxSource;
AudioSource current;

void PlayMusic(string id)
{
    var clip = Resources.Load<AudioClip>("Audio/" + id);
    if (clip == null) return;
    var next = current == musicA ? musicB : musicA;
    next.clip = clip; next.volume = 0f; next.Play();
    StartCoroutine(CrossFade(current, next));
    current = next;
}

IEnumerator CrossFade(AudioSource from, AudioSource to)
{
    for (float t = 0; t < 1.5f; t += Time.unscaledDeltaTime)
    {
        to.volume = t / 1.5f;
        if (from != null) from.volume = 1f - t / 1.5f;
        yield return null;
    }
    to.volume = 1f;
    if (from != null) from.Stop();
}

void PlaySfx(string id)
{
    var clip = Resources.Load<AudioClip>("Audio/" + id);
    if (clip != null) sfxSource.PlayOneShot(clip);
}
""", "C#", "In `OnEnable` add `vn.OnMusic += PlayMusic; vn.OnSfx += PlaySfx;` (and the matching `-=` in `OnDisable`). In the story, `{ \"music\": \"calm\" }` plays `Resources/Audio/calm`."),
   ("Volume settings", "Create an **Audio Mixer**, add `Music` and `SFX` groups and assign them to the AudioSources' Output. Expose each group's volume, then a UI Slider calls `mixer.SetFloat(\"MusicVol\", Mathf.Log10(Mathf.Max(0.0001f, v)) * 20f)`.")],
  fix=[("The new music starts at full volume for a split second", "Set `next.volume = 0f` before `Play()`, as above."),
       ("Crossfade stops when I pause the game", "Use `Time.unscaledDeltaTime` as shown so it ignores `Time.timeScale`.")],
  done="A finished visual novel engine. Next: a main menu and a build. Also try [Ren'Py](/renpy-tutorials/) for comparison. Compare with the [Godot version](/godot-tutorials/visual-novel-transitions-and-audio/).")

U("visual-novel-main-menu-and-settings", "Visual novel in Unity, part 7: main menu, continue and settings", V, "Intermediate", 25,
  "A title screen with New game, Continue and Settings, and a saved text speed setting.",
  ["Loading the game scene from a menu scene", "A Continue button that appears only when a save exists", "Settings with PlayerPrefs"],
  [("Settings", "Create a static class. `PlayerPrefs` is the easiest way to store small settings in every platform, including WebGL:", """using UnityEngine;

public static class Settings
{
    public static int LoadSlot;   // set by the menu before the game scene starts

    public static float TextSpeed
    {
        get => PlayerPrefs.GetFloat("text_speed", 0.03f);
        set => PlayerPrefs.SetFloat("text_speed", value);
    }

    public static float Volume
    {
        get => PlayerPrefs.GetFloat("volume", 1f);
        set { PlayerPrefs.SetFloat("volume", value); AudioListener.volume = value; }
    }

    public static void Save() => PlayerPrefs.Save();
}
""", "C#", "In the typewriter from part 2, replace `0.03f` with `Settings.TextSpeed`."),
   ("The menu scene", "Create `Menu` and `Game` scenes and add both to **File → Build Profiles → Scene List** (Menu first). In `Menu`, make a Canvas with buttons and a settings panel with two Sliders. Attach `MainMenu.cs`:", """using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

public class MainMenu : MonoBehaviour
{
    public Button continueButton;
    public GameObject settingsPanel;
    public Slider speedSlider, volumeSlider;

    void Start()
    {
        continueButton.gameObject.SetActive(SaveSystem.Has(1));
        settingsPanel.SetActive(false);
        speedSlider.minValue = 0.005f; speedSlider.maxValue = 0.08f;   // lower is faster
        speedSlider.value = Settings.TextSpeed;
        volumeSlider.value = Settings.Volume;
        AudioListener.volume = Settings.Volume;
        speedSlider.onValueChanged.AddListener(v => Settings.TextSpeed = v);
        volumeSlider.onValueChanged.AddListener(v => Settings.Volume = v);
    }

    public void NewGame() { Settings.LoadSlot = 0; SceneManager.LoadScene("Game"); }
    public void Continue() { Settings.LoadSlot = 1; SceneManager.LoadScene("Game"); }
    public void OpenSettings() => settingsPanel.SetActive(true);
    public void CloseSettings() { Settings.Save(); settingsPanel.SetActive(false); }
    public void Quit() => Application.Quit();
}
""", "C#", "Hook each Button's **On Click ()** to the matching method. `Application.Quit` does nothing in the editor and on WebGL, so hide the Quit button on WebGL."),
   ("Start from a save", "In `VNRunner`, change `Start` so it can load a save when the menu asked for one:", """void Start()
{
    if (Settings.LoadSlot > 0 && SaveSystem.Has(Settings.LoadSlot))
        SaveSystem.Load(Settings.LoadSlot);
    else
        GoTo(story.start);
}
""", "C#", "`Awake` has already read the story, so `Restore` can safely run in `Start`. The UI subscribes in `OnEnable`, which is before `Start`."),
   ("A quit-to-menu button", "Add a pause key (**Escape**) that opens a small panel with Save, Load and `SceneManager.LoadScene(\"Menu\")`. Call `SaveSystem.Save(1)` first so Continue works.")],
  fix=[("Continue loads a blank screen", "Make sure the `Game` scene has `VNRunner` and `VNUI` and that `story.json` is in `Resources`."),
       ("Scene not found", "Add both scenes to the Build Profiles scene list, with the exact names `Menu` and `Game`.")],
  done="A complete flow: title, game, settings. Compare with the [Godot version](/godot-tutorials/visual-novel-main-menu-and-settings/).")
