# Hollow Knight modding tutorials (PC, community Modding API). Based on the community Modding Docs and the Lumafly page.
S, CC, SC, RF, RL = "Start here", "Custom content", "Scripting", "Reference", "Release and share"

HK("how-hollow-knight-modding-works", "How Hollow Knight modding works: the Modding API explained", S, "Beginner", 8,
  "What the Modding API is, what a mod is made of, and what you need before you write code.",
  ["What the Modding API does", "What a mod is", "What you need to start"],
  [("The big picture", "Hollow Knight has no official mod support, so the community built a **Modding API**. It is a modified copy of the game's main code library that loads your mod files, gives them **hooks** to react to game events and lets them change what the game does. Players install the API and the mods with a mod installer."),
   ("What a mod is", "A mod is a **C# class library** (a `.dll` file) with one class that inherits from the API's `Mod` base class. The game loads the DLL at start, creates your class and calls its `Initialize` method."),
   ("What you need", "- A legitimate **PC** copy of the game (Steam, GOG or Humble). Console and Xbox Game Pass versions do not work for modding.\n- **Visual Studio Community** (or another C# editor) and **.NET Framework 4.7.2**.\n- The Modding API files.\n- Basic C#. If you are new, learn variables, classes and methods first."),
   ("Mac and Linux", "You can write mods on Windows, Linux or Mac, but the community docs have more complete Windows instructions. Expect to work out some paths yourself on other systems.")],
  fix=[("Can I mod the Switch or PlayStation version?", "No. Only the PC versions work with the Modding API.")],
  faq=[("Is it safe to mod Hollow Knight?", "Mods are community made. Back up your saves and only install mods from sources you trust.")],
  done="Next: [install the Modding API with Lumafly](/hollow-knight-modding/install-lumafly-and-the-modding-api/).")

HK("install-lumafly-and-the-modding-api", "Install Lumafly and the Hollow Knight Modding API", S, "Beginner", 10,
  "Use the Lumafly installer to add the Modding API and mods, and to switch between modded and vanilla.",
  ["What Lumafly does", "Install steps", "How to tell the API is loaded"],
  [("What Lumafly is", "**Lumafly** is a mod installer for Hollow Knight. It downloads the Modding API automatically, installs mods with their dependencies and lets you switch between modded and vanilla play."),
   ("Install", "1. Download the latest Lumafly. If it is a `.zip`, extract it first.\n2. Move it out of your Downloads folder.\n3. On Windows right-click it and choose **Run as Administrator**.\n4. Open the **Mods** tab, search and install mods.\n5. Open the **Info** tab and click **Launch Modded**."),
   ("Stay modded or go vanilla", "After you launch modded once, the game stays modded even if you start it without Lumafly, until you click **Launch Vanilla**."),
   ("Check it worked", "Installed mods are listed in the top-left corner of the title screen. You can toggle a mod on or off and update outdated ones with the orange update button."),
   ("Useful buttons", "Lumafly can open the **Mods** folder and the **Save Files** folder for you, so you do not have to hunt for them. Back up your saves before you start.")],
  fix=[("No mod list on the title screen", "The API did not load. Click Launch Modded from the Info tab and check the game version is supported.")],
  faq=[("Do I need Lumafly to make mods?", "You need the API. Lumafly is the easiest way to get it.")],
  done="Now [set up your coding workspace](/hollow-knight-modding/set-up-your-hollow-knight-mod-project/).")

HK("set-up-your-hollow-knight-mod-project", "Set up a Hollow Knight mod project in Visual Studio", S, "Beginner", 15,
  "Create a working folder, keep a vanilla backup and reference the game's libraries.",
  ["A safe folder layout", "Project references", "Why close the game before building"],
  [("Install tools", "Install **Visual Studio Community** and **.NET Framework 4.7.2**."),
   ("Folder layout", "Make a working folder named `Hollow Knight Mods`. Copy the game's `Managed` folder into it and rename the copy `Vanilla`, as a clean backup. Make an `Api` folder and copy in the files from the latest Modding API release.", """Hollow Knight Mods/
  Vanilla/        copy of the game's Managed folder
  Api/            Modding API files
  MyFirstMod/     your project
""", "text"),
   ("Create the project", "Make a **Class Library (.NET Framework 4.7.2)** project. The community docs also offer a Visual Studio project template for Hollow Knight 1.5 that does the repetitive setup. It is optional."),
   ("Add references", "Add references to the game's assemblies, such as `Assembly-CSharp.dll` from the API folder and Unity's `UnityEngine` libraries. The docs suggest editing the `.csproj` file so the paths are correct. The project will not compile until the references are right."),
   ("Building", "The template copies the built DLL into the game's mods folder when the build succeeds, but only if the game is **not running**. Close the game before each build.")],
  fix=[("Red squiggles on `Mod` or `ModHooks`", "The reference to the Modding API's `Assembly-CSharp.dll` is missing or points to the wrong file.")],
  faq=[("Can I use Rider or VS Code?", "Yes. Any C# editor works. You just need the same references.")],
  done="A project that compiles. Next: [write your first mod](/hollow-knight-modding/write-your-first-hollow-knight-mod/).")

HK("write-your-first-hollow-knight-mod", "Write your first Hollow Knight mod (C#)", S, "Beginner", 15,
  "A mod that logs a message when you press a key.",
  ["The Mod base class", "Initialize and hooks", "How to test it"],
  [("The class", "Create `MyFirstMod.cs`. The class extends `Mod`, passes a display name to the base constructor and returns a version string from `GetVersion`:", """using Modding;
using UnityEngine;

namespace MyFirstMod
{
    public class MyFirstMod : Mod
    {
        public MyFirstMod() : base("My First Mod") { }

        public override string GetVersion() => "1.0.0";

        public override void Initialize()
        {
            Log("Initializing");
            ModHooks.HeroUpdateHook += OnHeroUpdate;
        }

        private void OnHeroUpdate()
        {
            if (Input.GetKeyDown(KeyCode.O))
            {
                Log("O was pressed");
            }
        }
    }
}
""", "C#", "`Initialize` runs once after the game loads your mod. `ModHooks.HeroUpdateHook` runs every frame while the player exists, so the key check happens each frame. `Log` writes to the mod log."),
   ("Build and install", "Close the game, build the project and make sure the DLL ended up in the game's mods folder (Lumafly can open it for you)."),
   ("Test", "Start the game, load a save and press **O**. Open `modlog.txt` and look for the line `O was pressed`."),
   ("Next", "Learn what else you can listen to in [hooks explained](/hollow-knight-modding/modhooks-explained/).")],
  fix=[("My mod is not in the title screen list", "The DLL is in the wrong folder, the class does not inherit from `Mod`, or the build failed."),
       ("Nothing is logged", "You pressed the key outside a loaded save, or the log file you opened is old. Check the timestamp.")],
  faq=[("Do I need the GetVersion override?", "Yes, it supplies the version text the game shows next to your mod.")],
  done="A mod that reacts to the game. Keep going with [ModHooks](/hollow-knight-modding/modhooks-explained/).")

HK("modhooks-explained", "ModHooks explained: react to game events in Hollow Knight", SC, "Intermediate", 12,
  "The built-in hooks and when to use them.",
  ["What a hook is", "The most useful ModHooks", "Which hooks to avoid"],
  [("What a hook is", "A hook is an event the API raises at a set point in the game. You subscribe a method in `Initialize`, for example `ModHooks.HeroUpdateHook += OnHeroUpdate;`, and the game calls it."),
   ("Common hooks", "- **HeroUpdateHook**: every frame while the player exists.\n- **LanguageGetHook**: lets you change displayed text. It receives the `key`, `sheetTitle` and the original text and returns the text to show.\n- **FinishedLoadingModsHook**: runs after every mod's `Initialize`. Use it for code that depends on other mods.\n- **AfterTakeDamageHook**: runs after the invincibility checks and before damage applies. It receives the hazard type and the damage, and returns the damage to apply.\n- **BeforeAddHealthHook**: runs before health is added. It receives the amount and returns the new amount."),
   ("Example: half damage", "Return a smaller number from the damage hook:", """public override void Initialize()
{
    ModHooks.AfterTakeDamageHook += OnTakeDamage;
}

private int OnTakeDamage(int hazardType, int damageAmount)
{
    return damageAmount > 1 ? damageAmount / 2 : damageAmount;
}
""", "C#", "Check the signature in the docs for the API version you use. The shape above matches the documented description (hazard type and amount in, new amount out)."),
   ("Hooks to avoid", "The docs advise against `BeforeSceneLoadHook`, `SavegameLoadHook` and `NewGameHook`. They suggest `On.UIManager.StartNewGame` and `On.HeroController.Awake` instead. See [On hooks](/hollow-knight-modding/on-hooks-and-il-hooks/).")],
  fix=[("My hook never fires", "You subscribed outside `Initialize` or the method signature does not match the delegate.")],
  faq=[("Are all hooks listed in the docs?", "No. The ModHooks page says its list is not exhaustive. The Modding API source code is the full reference.")],
  done="You can react to damage, health and text. Next: [On hooks and IL hooks](/hollow-knight-modding/on-hooks-and-il-hooks/).")

HK("on-hooks-and-il-hooks", "On hooks and IL hooks in Hollow Knight mods", SC, "Advanced", 14,
  "Change almost any game method with MonoMod's On hooks, and when to reach for IL hooks.",
  ["What an On hook is", "A simple example", "When to use IL hooks"],
  [("Beyond ModHooks", "`ModHooks` only covers what the API authors exposed. **On hooks** (from MonoMod) let you wrap almost any game method. The API generates an `On` namespace that mirrors the game classes, such as `On.HeroController`."),
   ("An example", "Run your code when the hero is created, then call the original method:", """public override void Initialize()
{
    On.HeroController.Awake += OnHeroAwake;
}

private void OnHeroAwake(On.HeroController.orig_Awake orig, HeroController self)
{
    orig(self);                 // always run the original unless you mean to block it
    Log("Hero awake");
}
""", "C#", "The `orig` delegate is the original method. Forgetting to call it breaks the game feature you hooked."),
   ("IL hooks", "An **IL hook** edits the compiled instructions inside a method. It is more powerful and more fragile. Use it only when an On hook cannot do the job, for example to change one line in the middle of a large method. Use a decompiler such as ILSpy to read the game's code first."),
   ("Be kind to other mods", "Always call `orig` and avoid permanent changes you do not need, so your mod works alongside others.")],
  fix=[("Game feature stopped working", "You did not call `orig`.")],
  faq=[("Do I need to know IL?", "Not for On hooks. IL is for advanced edits.")],
  done="You can change game methods. See [save mod data](/hollow-knight-modding/save-mod-data-and-settings/).")

HK("save-mod-data-and-settings", "Save mod data and settings in a Hollow Knight mod", SC, "Intermediate", 12,
  "Keep options and per-save data in a mod.",
  ["Global vs local settings", "A settings class", "Pitfalls"],
  [("Two kinds of data", "- **Global settings** apply to the whole game install, such as options.\n- **Local settings** belong to one save file, such as which of your items the player found."),
   ("How it works", "A mod gives the API a plain C# class with public fields or properties and tells the API to save and load it. The community docs have a page called *Saving Mod Data* that shows the exact interfaces for your API version, so read it before copying code."),
   ("A settings class", "Keep it simple and serialisable:", """public class MySettings
{
    public bool Enabled = true;
    public int Bonus = 2;
}
""", "C#", "Use only simple types such as bool, int, float, string and lists of them."),
   ("Pitfalls", "- Never store Unity objects, only plain values.\n- Give new fields sensible defaults, because old save files will not have them.\n- Test with a fresh save and an old one.")],
  fix=[("Settings reset every launch", "The class was not registered with the API for saving.")],
  faq=[("Where is the data stored?", "Next to the game's save data. Lumafly can open the Save Files folder.")],
  done="Settings that persist. Next: [debug with logs](/hollow-knight-modding/logging-and-debugging-hollow-knight-mods/).")

HK("logging-and-debugging-hollow-knight-mods", "Logging and debugging Hollow Knight mods", SC, "Beginner", 8,
  "Use Log, the modlog file and a decompiler to find and fix bugs.",
  ["Writing log lines", "Reading modlog.txt", "Reading game code"],
  [("Log from your mod", "Inside a `Mod` class use `Log(\"message\")`. There are also warning and error versions, so use them to make important lines stand out."),
   ("Read the log", "The mod log file is `modlog.txt`. The Logging page in the community docs explains where to find it on your system. Open it after each test and read from the bottom."),
   ("Read the game code", "Use a decompiler such as **ILSpy** to open the game's `Assembly-CSharp.dll`. You can see method names, find what to hook and understand how the game works."),
   ("Debug tips", "- Log the values you are unsure about.\n- Change one thing at a time.\n- If a hook never fires, log inside it first to prove it is registered.")],
  fix=[("The log is empty", "The mod did not load. Check the title screen mod list.")],
  faq=[("Is there a debug mod?", "The community has debug mods for jumping to scenes and inspecting the game. Search Lumafly's mod list.")],
  done="A debugging routine. Read [fix common problems](/hollow-knight-modding/fix-common-hollow-knight-mod-problems/).")

HK("playmaker-fsms-in-hollow-knight", "Playmaker FSMs in Hollow Knight: what they are and how mods edit them", CC, "Advanced", 15,
  "Much of Hollow Knight's behaviour is in finite state machines. Learn the basics before you edit them.",
  ["What an FSM is", "How mods change them", "How to look at one"],
  [("State machines", "Hollow Knight uses the **Playmaker** Unity plugin. Many enemies, bosses and objects are driven by **FSMs** (finite state machines): a set of states with actions and transitions between them, such as *Idle* to *Attack* when the player is near."),
   ("Why it matters to modders", "If you want to change how a boss attacks or how a door opens, the logic is often inside its FSM rather than in normal C# code. Mods find the FSM on a game object and add, remove or change states, actions or variables."),
   ("Look first", "The community docs have *PlaymakerFSMs* and *FSM Viewer* pages. An FSM viewer shows the states and transitions of an object in the running game, so you can see exactly what to change."),
   ("Mind the dependencies", "Many modders use a helper library for FSM edits and item work. The docs have a page on *Dependency Mods*. Check it so your mod and players use the same library versions.")],
  fix=[("I changed an action and nothing happened", "You edited a copy of the FSM, or the object was recreated after your change.")],
  faq=[("Do I need Playmaker installed?", "No. The game already includes it, and mods work through the API.")],
  done="You know why FSMs matter. Combine with [preloading game objects](/hollow-knight-modding/preload-game-objects/).")

HK("preload-game-objects", "Preload game objects from other scenes in Hollow Knight mods", CC, "Advanced", 12,
  "Borrow an enemy, effect or object from a scene that is not loaded.",
  ["Why preloading is needed", "How it is requested", "Common problems"],
  [("The problem", "Objects only exist while their scene is loaded. To spawn a Vengefly in a different scene, you must ask the API to load that object ahead of time and keep a copy."),
   ("How it works", "A mod lists the scene and object path it wants in the API's preload list, and the API hands the objects to `Initialize` after startup. The *Preloading game objects* page in the community docs gives the exact signatures for your version."),
   ("Use the copy", "Instantiate your own copy when you need one and do not use the original. Keep the preloaded object inactive and out of the scene until you spawn."),
   ("Find the path", "The docs include a *Scene Dump* page. Use it to list the objects in each scene, so you can get the exact scene name and object path.")],
  fix=[("My preloaded object is null", "The scene name or object path is wrong. Dump the scene and copy the path.")],
  faq=[("Does preloading slow the game?", "It adds loading time at startup. Preload only what you need.")],
  done="You can reuse game objects. Next: [release your mod](/hollow-knight-modding/release-a-hollow-knight-mod/).")

HK("release-a-hollow-knight-mod", "Release a Hollow Knight mod so people can install it", RL, "Beginner", 10,
  "Version, document and share your mod so players can install it through Lumafly.",
  ["Prepare the release", "How mod installers find mods", "What to write in the readme"],
  [("Prepare", "Set `GetVersion` to your release number. Test on a clean install with only your mod and its dependencies. Check that it works with a new save and with an old save."),
   ("Distribution", "Lumafly installs mods listed in the community mod list. The community mod guidelines (see the Hollow Knight wiki) explain the rules and how to submit. Read them before you ask for a listing."),
   ("Readme", "State what the mod does, what it needs (dependencies and API version), how to configure it and how to report bugs. Credit anyone whose code or art you used."),
   ("Support", "Players will report problems with logs. Tell them how to find `modlog.txt` and ask them to paste it.")],
  fix=[], faq=[("Do I need to open source it?", "The community usually expects source to be available, but check the current guidelines.")],
  done="A shareable mod. Continue with [common problems](/hollow-knight-modding/fix-common-hollow-knight-mod-problems/).")

HK("fix-common-hollow-knight-mod-problems", "Fix common Hollow Knight modding problems", RF, "Beginner", 8,
  "What to check when a mod will not build, load or run.",
  ["A short checklist"],
  [("It will not build", "- References are missing or wrong.\n- Target is not .NET Framework 4.7.2.\n- The game is open, so the output DLL cannot be copied."),
   ("It does not load", "- The DLL is not in the game's mods folder.\n- No class inherits from `Mod`.\n- You are running the vanilla game instead of the modded one. Use Lumafly's Launch Modded."),
   ("It loads but does nothing", "- You did not subscribe to a hook in `Initialize`.\n- The hook signature is wrong.\n- Check `modlog.txt` for exceptions."),
   ("After a game or API update", "Mods built against an older API can break. Rebuild against the new files and test.")],
  fix=[], faq=[("Where do I ask for help?", "The Hollow Knight modding community channels listed on the wiki and in the modding docs.")],
  done="Back to [your first mod](/hollow-knight-modding/write-your-first-hollow-knight-mod/).")
