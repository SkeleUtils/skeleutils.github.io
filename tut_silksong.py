# Hollow Knight: Silksong modding tutorials (PC, BepInEx). Based on community guides; hedged where tools change.
S, CC, SC, RF, RL = "Start here", "Custom content", "Scripting", "Reference", "Release and share"

SK("how-silksong-modding-works", "How Silksong modding works: BepInEx plugins explained", S, "Beginner", 8,
  "What BepInEx is, what a plugin is and which tools you need.",
  ["What BepInEx does", "What a plugin is", "What you need"],
  [("The loader", "Silksong mods are loaded by **BepInEx**, a general mod loader for Unity games. It starts before the game, loads plugin DLLs from the `BepInEx/plugins` folder and bundles **HarmonyX**, a library that patches game methods at runtime. The Silksong community publishes a BepInEx pack prepared for the game."),
   ("A plugin", "A mod is a **C# plugin**: a class that inherits from `BaseUnityPlugin`. Because that class is a Unity `MonoBehaviour`, you can use Unity events such as `Awake` and `Update`."),
   ("What you need", "- A PC copy of Silksong.\n- The **.NET SDK**.\n- A code editor.\n- **dnSpy** or a similar decompiler to read the game's code.\n- A mod manager such as Cogfly or r2modman for installing."),
   ("A moving target", "Silksong is new, so tools and templates are still changing. If a step here differs from what you see, trust the tool's own page and tell me which step to update.")],
  fix=[], faq=[("Is Silksong modding the same as Hollow Knight modding?", "No. Hollow Knight uses its own Modding API. Silksong uses BepInEx plugins and Harmony patches.")],
  done="Next: [install BepInEx and a mod manager](/silksong-modding/install-bepinex-and-mods-for-silksong/).")

SK("install-bepinex-and-mods-for-silksong", "Install BepInEx and mods for Silksong (Windows, Linux, Mac)", S, "Beginner", 12,
  "Use a mod manager or install BepInEx by hand.",
  ["Mod managers", "Manual install", "Where files go"],
  [("Easiest: a mod manager", "- **Cogfly** (Windows and Linux): download the installer, create a profile and install mods from it. On Windows, unblock the downloaded file in its Properties first.\n- **r2modman**: pick Silksong, choose the Steam option, make a profile and use *Start Modded*.\n- **Gib** (Mac): a command line installer for BepInEx on macOS. Follow its own page for the current command."),
   ("Manual on Windows", "Open the game folder (Steam, Manage, Browse local files, the folder containing `Hollow Knight Silksong.exe`). Copy the **contents** of the BepInEx pack folder into it, not the folder itself. Launch the game once and quit, so BepInEx creates its folders. Put plugin `.dll` files in `BepInEx/plugins`."),
   ("Mac notes", "Manual install on Apple Silicon can fail. A Mac install needs the BepInEx launch script edited for the Silksong app and run through Rosetta, and a config change from `Type = Application` to `Type = GameObject` in `BepInEx/config/BepInEx.cfg`. Use the Mac installer first and read its page."),
   ("Save locations", "On Windows saves are in `AppData\\LocalLow\\Team Cherry\\Hollow Knight Silksong`. **Back up your saves before modding.**")],
  fix=[("No BepInEx folders appear", "You copied the pack folder instead of its contents, or you did not run the game once."),
       ("Mods do nothing", "Plugins must be in `BepInEx/plugins` and match the BepInEx version the pack provides.")],
  faq=[("Will game updates break mods?", "Often yes. After a patch, wait for plugin authors to update or rebuild your own.")],
  done="BepInEx installed. Next: [make your first plugin with the template](/silksong-modding/create-a-silksong-plugin-with-the-template/).")

SK("create-a-silksong-plugin-with-the-template", "Create a Silksong plugin with the dotnet template", S, "Beginner", 15,
  "Generate a ready-to-build project and point it at your game folder.",
  ["Install the template", "Create the project", "Set the game path"],
  [("The template", "The Silksong modding community publishes a `dotnet` project template. Install the .NET SDK, then install the template package. The package name is `Silksong.Modding.Templates`, so check its GitHub or NuGet page for the current command.", """dotnet new install Silksong.Modding.Templates
""", "text", "Use the install command on the template's own page if it differs."),
   ("Create the project", "In an empty folder run the template. The guide I used passes your name, usually your GitHub username:", """dotnet new silksongplugin --username yourname
""", "text"),
   ("Point to the game", "Open `SilksongPath.props` and set `SilksongFolder` to your Silksong game root. This is how the project finds the game's DLLs to compile against."),
   ("Build", "Run `dotnet build`. The compiled plugin is copied to `BepInEx/plugins` automatically."),
   ("Where to look next", "The generated `...Plugin.cs` is your starting file. Read [the plugin class](/silksong-modding/the-silksong-plugin-class-explained/).")],
  fix=[("Build cannot find game DLLs", "`SilksongFolder` is wrong. It must be the folder with the game executable.")],
  faq=[("Do I have to use the template?", "No, but it sets up references and the BepInEx plugin boilerplate for you.")],
  done="A buildable project.")

SK("the-silksong-plugin-class-explained", "The Silksong plugin class explained: BaseUnityPlugin and Awake", S, "Beginner", 10,
  "What each part of the generated plugin does.",
  ["The plugin attribute", "Awake and logging", "Unity events in a plugin"],
  [("A minimal plugin", "The generated file is a class that inherits `BaseUnityPlugin`. Plain BepInEx uses this shape:", """using BepInEx;

[BepInPlugin("com.yourname.myplugin", "My Plugin", "1.0.0")]
public class Plugin : BaseUnityPlugin
{
    private void Awake()
    {
        Logger.LogInfo("Plugin is loaded!");
    }
}
""", "C#", "The Silksong template may use an auto-plugin attribute that fills in the id for you, but the idea is the same."),
   ("The plugin attribute", "The attribute is required. Without it BepInEx ignores the class. It takes a **GUID** (unique, reverse-domain style), a name and a version (semver). Do not change the GUID after you release."),
   ("Awake", "`Awake` runs when BepInEx loads your plugin. Put one-time setup there, such as applying Harmony patches and reading config."),
   ("Unity events", "Because the class is a `MonoBehaviour` you can also add `Update` and other Unity methods. Keep them cheap, since they run every frame."),
   ("See the log", "Run the game and look in the BepInEx console or log file for your message.")],
  fix=[("Nothing is logged", "The DLL is not in `plugins` or the attribute is missing.")],
  faq=[("Why does the GUID matter?", "BepInEx uses it to tell plugins apart and name config files.")],
  done="Next: [patch the game with Harmony](/silksong-modding/harmony-patches-for-silksong/).")

SK("harmony-patches-for-silksong", "Harmony patches for Silksong: change game behaviour", SC, "Intermediate", 15,
  "Use a prefix patch to change what a game method returns.",
  ["What Harmony does", "A prefix patch", "Applying patches"],
  [("What it does", "**Harmony** (HarmonyX in BepInEx) changes a game method at runtime without editing the game files. A **prefix** runs before the original method and can skip it. A **postfix** runs after."),
   ("A prefix example", "This patch makes a getter always return true. It follows a known example that made a map feature work without the tool equipped. Method and class names come from decompiling the game, so check yours:", """using HarmonyLib;

[HarmonyPatch(typeof(ToolItem), nameof(ToolItem.IsEquipped), MethodType.Getter)]
class AlwaysEquippedPatch
{
    static bool Prefix(ToolItem __instance, ref bool __result)
    {
        if (__instance == Gameplay.CompassTool)
        {
            __result = true;
            return false;   // skip the original
        }
        return true;        // run the original
    }
}
""", "C#", "Returning `false` from a prefix skips the original method. `__result` is the value the caller will receive."),
   ("Apply the patches", "In `Awake` call `new Harmony(\"your.guid\").PatchAll();`. It finds every class with a `HarmonyPatch` attribute in your plugin.", """private void Awake()
{
    new Harmony("com.yourname.myplugin").PatchAll();
}
""", "C#"),
   ("Find what to patch", "Open the game's `Assembly-CSharp.dll` in **dnSpy** and search for the feature. Find the method that decides the behaviour, then patch it.")],
  fix=[("My patch does nothing", "The method name or class is wrong, or the method is called from elsewhere. Log inside the prefix to prove it runs."),
       ("The game breaks", "You returned false without setting `__result` or the needed state.")],
  faq=[("Prefix or postfix?", "Use a prefix to replace behaviour and a postfix to adjust the result after the original ran.")],
  done="You can change the game. Add an option with [config entries](/silksong-modding/add-config-options-to-a-silksong-plugin/).")

SK("add-config-options-to-a-silksong-plugin", "Add config options to a Silksong plugin", SC, "Beginner", 10,
  "Let players switch your mod's features on and off.",
  ["ConfigEntry", "Where the file is saved", "Read it in a patch"],
  [("Bind an option", "Use `Config.Bind` in `Awake`. It creates the setting and a `.cfg` file with a description:", """private static ConfigEntry<bool> enabled;

private void Awake()
{
    enabled = Config.Bind("General", "Enabled", true, "Turn the mod on or off");
    new Harmony("com.yourname.myplugin").PatchAll();
}
""", "C#"),
   ("The config file", "BepInEx writes `BepInEx/config/<your GUID>.cfg` on the first run. Players can edit it. The **BepInEx Configuration Manager** plugin gives an in-game menu (commonly opened with **F5**)."),
   ("Check it in a patch", "Read `enabled.Value` inside your patch so changes apply live. The example in the previous tutorial does not check it, so add `if (!Plugin.enabled.Value) return true;` at the top of the prefix."),
   ("Check the GUID", "If you rename the GUID, the config file name changes too. Open the folder and confirm the filename.")],
  fix=[("My config file is missing", "Run the game once with the plugin loaded.")],
  faq=[("Can I add sliders?", "Yes, bind a number with an acceptable range. See the BepInEx docs.")],
  done="Player-friendly options. Next: [read the game code with dnSpy](/silksong-modding/read-silksong-code-with-dnspy/).")

SK("read-silksong-code-with-dnspy", "Read Silksong's code with dnSpy to find what to patch", SC, "Intermediate", 12,
  "A repeatable way to go from 'I want to change X' to 'patch this method'.",
  ["Open the game assembly", "Search and follow calls", "Plan the patch"],
  [("Open the assembly", "Open `Assembly-CSharp.dll` from the game's `Data/Managed` folder in dnSpy (or ILSpy). This is where Team Cherry's own code lives."),
   ("Search", "Use search for words from what you see in game: item names, tool names, UI labels. Class and method names are usually readable."),
   ("Follow the calls", "Right-click a method and use *Analyze* to see what calls it. Walk up the chain until you find the one decision method, such as `IsEquipped`, that controls the feature."),
   ("Plan", "Decide if you need a prefix, a postfix or to change a value. Keep patches small and log inside them while you test."),
   ("Be respectful", "Decompiling is for learning and making compatible mods. Do not redistribute the game's code or assets.")],
  fix=[("I cannot find it", "Search for the item or tool id as a string, then follow where that string is used.")],
  faq=[("Is dnSpy the only option?", "No. ILSpy and other decompilers work too.")],
  done="Back to [Harmony patches](/silksong-modding/harmony-patches-for-silksong/).")

SK("package-and-share-a-silksong-mod", "Package and share a Silksong mod", RL, "Beginner", 8,
  "Zip your plugin so mod managers and players can install it.",
  ["What to include", "Where to share", "Readme"],
  [("What to include", "A plugin that is only a `.dll` goes in `BepInEx/plugins`. If you ship extra files (assets, config), keep the folder structure so the manager can copy them. Add a readme, an icon and a version number."),
   ("Where to share", "Mod managers like r2modman read from Thunderstore, so uploading there makes your mod installable in one click. Read the site's package format and rules for the exact file names it needs."),
   ("Readme", "Explain what the mod does, what it needs and the game version you tested. Say how to report bugs and ask for the BepInEx log."),
   ("Version carefully", "Raise the version for every release. Game updates often break plugins, so update the version and note the game version supported.")],
  fix=[], faq=[("Do I need a mod manager listing?", "No, a zip with install steps works, but a listing is much easier for players.")],
  done="A shareable mod. Next [fix common problems](/silksong-modding/fix-common-silksong-modding-problems/).")

SK("fix-common-silksong-modding-problems", "Fix common Silksong modding problems", RF, "Beginner", 8,
  "What to check when BepInEx or your plugin does not work.",
  ["A short checklist"],
  [("BepInEx does not start", "- You copied the pack folder instead of its contents.\n- On Mac, the run script and config need the changes in the install tutorial.\n- Launch through your mod manager's modded start button."),
   ("The plugin does not load", "- The DLL is not in `BepInEx/plugins`.\n- The class does not inherit `BaseUnityPlugin` or has no plugin attribute.\n- Read the BepInEx log for the exact error."),
   ("A patch does nothing", "- Wrong class or method name.\n- A different method makes the decision.\n- Log inside the patch."),
   ("After a game update", "Plugins may need to be rebuilt. Check the author's page or rebuild against the new game files."),
   ("Always", "Back up your saves.")],
  fix=[], faq=[("Where do I get help?", "The Silksong modding community channels listed with the tools you installed.")],
  done="Back to [your first plugin](/silksong-modding/create-a-silksong-plugin-with-the-template/).")
