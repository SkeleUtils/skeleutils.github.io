# Minecraft Java modding tutorials, part 2: resource packs, Fabric, NeoForge, Paper plugins and releasing.
RP, MD, SP, RL2, RF2 = "Resource packs", "Mod development", "Server plugins", "Release and share", "Reference"
VN2 = "Minecraft changes between versions, so confirm the numbers on the [Minecraft Wiki pack format page](https://minecraft.wiki/w/Pack_format)."

MC("make-your-first-resource-pack", "Make your first Minecraft resource pack (retexture a block)", RP, "Beginner", 15,
  "Replace one texture and load the pack in game.",
  ["The files a resource pack needs", "How to replace a vanilla texture", "How to load and reload it"],
  [("The folder", "A resource pack is a folder or zip with `pack.mcmeta` and an `assets` folder:", """my_pack/
  pack.mcmeta
  pack.png               optional 128x128 icon
  assets/
    minecraft/
      textures/
        block/
          dirt.png       your new texture
""", "text"),
   ("pack.mcmeta", "The description and the pack format. Resource packs have their own format numbers. " + VN2, """{
  "pack": {
    "description": "My first resource pack",
    "min_format": 69,
    "max_format": 69
  }
}
""", "JSON", "The number 69 is only a placeholder. Older versions used `pack_format` with one number. Use the value from the wiki table for your game version."),
   ("Replace a texture", "A texture with the same path as a vanilla one **replaces** it. Block textures are normally 16 x 16 PNG files. Name and place `dirt.png` exactly as shown above. To get the vanilla files to edit, open the game's client jar (it is a zip) and look in `assets/minecraft/textures`."),
   ("Install", "Copy the pack folder into `.minecraft/resourcepacks/`, or open Options, Resource Packs, then **Open Pack Folder**. Move your pack to the right-hand list."),
   ("Reload", "Press **F3 + T** in game to reload textures after you edit them.")],
  fix=[("The pack does not appear in the list", "`pack.mcmeta` is missing, is not at the top level, or has a JSON error."),
       ("My texture did not change", "The path or file name differs from the vanilla one, or the file is not a real PNG.")],
  faq=[("What size should textures be?", "Vanilla uses 16 x 16 for blocks. Higher resolution packs such as 32 x 32 or 64 x 64 work if every texture is scaled the same way.")],
  done="Next: [textures and folder structure](/minecraft-modding/resource-pack-textures-and-folder-structure/).")

MC("resource-pack-textures-and-folder-structure", "Resource pack folder structure: textures, models, sounds and lang", RP, "Beginner", 8,
  "Where each type of asset goes in a resource pack.",
  ["The main folders", "Names and sizes", "Animated textures"],
  [("Folders", "Everything is under `assets/<namespace>/`. Use `minecraft` to change vanilla things:\n\n- `textures/block`, `textures/item`, `textures/entity`, `textures/gui`: images.\n- `models/block`, `models/item`: 3D shapes in JSON.\n- `sounds/` and `sounds.json`: audio (OGG) and the file that names each sound event.\n- `lang/en_us.json`: text and names.\n- `shaders/` and `font/`: advanced visuals and fonts."),
   ("File rules", "Lowercase names with no spaces. Textures are PNG. Sounds must be **OGG Vorbis**. Keep block textures square."),
   ("Animated textures", "A tall PNG made of stacked frames plus a `.png.mcmeta` file next to it animates a block. Example for `water_still.png.mcmeta`:", """{
  "animation": {
    "frametime": 2
  }
}
""", "JSON", "The image height must be a multiple of its width. Each square is one frame."),
   ("Use a reference", "Look at the vanilla assets in the game's jar to copy file names exactly.")],
  fix=[("The animation does not play", "The image is not made of equal square frames.")],
  faq=[("Can I mix several packs?", "Yes. Packs higher in the list override lower ones file by file.")],
  done="Next: [custom item models](/minecraft-modding/custom-item-models-resource-pack/).")

MC("custom-item-models-resource-pack", "Custom item models in a resource pack", RP, "Advanced", 15,
  "Give an item a custom look. The method changed in recent versions.",
  ["How item models work", "A model file", "What changed in 1.21.4"],
  [("Models", "A model is JSON that says which texture to draw on which shape. Item models live in `assets/<namespace>/models/item/`. A flat item model uses the built-in `item/generated` parent:", """{
  "parent": "minecraft:item/generated",
  "textures": {
    "layer0": "minecraft:item/my_sword"
  }
}
""", "JSON", "Save the PNG as `assets/minecraft/textures/item/my_sword.png`."),
   ("Connecting model to item", "In older versions you changed an item's model by overriding its model file and adding `overrides` keyed by `custom_model_data`. From **Minecraft 1.21.4** a separate item definition is used. It lives in `assets/<namespace>/items/<item>.json` and points at a model. Because this changed, follow the wiki page for item model definitions for your version before you copy any example."),
   ("Choose by name or data", "A common workflow gives an item a custom name or data value (done with a command or a data pack) and the resource pack picks a different model for it."),
   ("Test", "Use `/give @s minecraft:stick` then your data approach. Reload with **F3 + T** and check the Minecraft log for model errors.")],
  fix=[("The item is purple and black", "The texture or model path is wrong. Check the log for the missing path.")],
  faq=[("Can I add new items this way?", "No. A resource pack only changes how existing items look. New items need a mod.")],
  done="Next: [custom sounds](/minecraft-modding/custom-sounds-resource-pack/).")

MC("custom-sounds-resource-pack", "Custom sounds in a Minecraft resource pack", RP, "Intermediate", 12,
  "Add or replace a sound with sounds.json and an OGG file.",
  ["Prepare the audio", "Write sounds.json", "Play it"],
  [("Audio", "Export your sound as **OGG Vorbis**, mono for sounds that should have a position in the world. Save it in `assets/mypack/sounds/`, for example `ding.ogg`."),
   ("sounds.json", "Create `assets/mypack/sounds.json` to give the sound an event name:", """{
  "my.ding": {
    "sounds": ["mypack:ding"],
    "subtitle": "Ding"
  }
}
""", "JSON", "`mypack:ding` points at `assets/mypack/sounds/ding.ogg`, without the extension."),
   ("Play it", "Use the command `/playsound mypack:my.ding master @s`. A data pack function can play it automatically."),
   ("Replace a vanilla sound", "Use the namespace `minecraft` and the vanilla event name, then list your file. See the wiki sounds.json page for the vanilla names."),
   ("Reload", "Press **F3 + T**.")],
  fix=[("No sound", "Wrong file path or the file is not OGG Vorbis. Convert it with a free tool such as Audacity.")],
  faq=[("Is there a size limit?", "No fixed limit, but big files slow loading and downloads.")],
  done="Next: [fix a resource pack that is not working](/minecraft-modding/fix-minecraft-resource-pack-not-working/).")

MC("fix-minecraft-resource-pack-not-working", "Minecraft resource pack not working or not showing: fix", RP, "Beginner", 7,
  "Why a pack does not appear, shows as incompatible or does not change anything.",
  ["The checks, in order"],
  [("It does not appear", "- `pack.mcmeta` must be at the top level of the folder or zip. A common mistake is a zip that contains one extra folder.\n- The file must be valid JSON. Check it with the [JSON formatter](/json-formatter/).\n- The pack must be in `.minecraft/resourcepacks`."),
   ("It shows as made for another version", "Update the format numbers. The pack usually still works, but textures that were renamed in newer versions will be missing."),
   ("It loads but nothing changes", "- File paths must match the vanilla ones exactly.\n- Packs higher in the list win. Move yours to the top.\n- Reload with **F3 + T**."),
   ("Purple and black squares", "A texture or model is missing. The log names the path."),
   ("Check the log", "`.minecraft/logs/latest.log` lists errors for each failed asset.")],
  fix=[], faq=[("Does the same pack work on every version?", "Not always. Names and folders change, so keep one pack per major version.")],
  done="Back to [your first resource pack](/minecraft-modding/make-your-first-resource-pack/).")

MC("fabric-vs-neoforge-vs-forge", "Fabric vs NeoForge vs Forge: which Minecraft mod loader to use", MD, "Beginner", 8,
  "A plain comparison so you can pick a loader before you start coding.",
  ["What a mod loader is", "How the loaders differ", "How to choose"],
  [("What a loader does", "A **mod loader** adds the hooks and tools a mod needs to run inside Minecraft. A mod is built for one loader and one Minecraft version."),
   ("The main options", "- **Fabric**: lightweight and quick to update to new Minecraft versions. Popular for smaller mods and technical packs.\n- **NeoForge**: a modern fork of Forge with a large mod ecosystem. Strong choice for big content mods.\n- **Forge**: the original loader, still used for older versions."),
   ("How to choose", "- Want the fastest path to new Minecraft versions? **Fabric**.\n- Want to use big existing libraries and content mods? **NeoForge**.\n- Writing for an old version? Check which loader its community uses.\n\nBoth Fabric and NeoForge are written in Java and look similar at the start."),
   ("Tools", "You need a **JDK** (the Java version depends on the Minecraft version; check the docs), a build tool called Gradle (included in the project templates) and an IDE such as IntelliJ IDEA."),
   ("Next", "Set up [Fabric](/minecraft-modding/set-up-fabric-mod-development/) or [NeoForge](/minecraft-modding/set-up-neoforge-mod-development/).")],
  fix=[], faq=[("Can one mod work on both?", "Not directly. Some projects use a multi-loader setup that shares code, which is more advanced.")],
  done="Pick one loader and stay with it for your first mod.")

MC("set-up-fabric-mod-development", "Set up Fabric mod development for Minecraft (JDK, IntelliJ, template)", MD, "Beginner", 20,
  "Install the tools and generate a Fabric mod project that runs the game.",
  ["What to install", "How to generate the project", "How to run the game from your IDE"],
  [("Install", "1. A **JDK** of the version your Minecraft version needs. The Fabric docs state the required version for each game version; recent versions need a newer JDK than older ones, so check before you download.\n2. **IntelliJ IDEA Community Edition** (free) with the **Minecraft Development** plugin.\n3. Git is optional but useful."),
   ("Generate the project", "Use the **Fabric template mod generator** linked from the Fabric website's Develop section. Enter a mod name, mod id (lowercase) and package name, pick your Minecraft version and download the zip. Extract it and open the folder in IntelliJ as a Gradle project."),
   ("Wait for the first sync", "Gradle downloads Minecraft, mappings or sources and libraries. The first time can take many minutes. Do not close the IDE."),
   ("The files you get", "- `fabric.mod.json`: mod id, name, version, entry points.\n- `build.gradle` and `gradle.properties`: build settings and the Minecraft and loader versions.\n- `src/main/java/...`: your code, including a class that implements `ModInitializer`."),
   ("Run the game", "Use the generated **Minecraft Client** run configuration, or run `gradlew runClient` in a terminal. A development copy of the game opens with your mod loaded."),
   ("Next", "Write [your first Fabric mod](/minecraft-modding/first-fabric-mod/).")],
  fix=[("Gradle says the JDK is wrong", "Set the project JDK in IntelliJ to the version the template requires."),
       ("The sync fails with a network error", "Retry on a stable connection. The downloads are large.")],
  faq=[("How much disk space do I need?", "Plan for several gigabytes for the Gradle cache and game files.")],
  done="A project that runs. Continue with [your first Fabric mod](/minecraft-modding/first-fabric-mod/).")

MC("first-fabric-mod", "Your first Fabric mod: the ModInitializer class explained", MD, "Beginner", 12,
  "Read the generated entry point and log a message when the game starts.",
  ["The entry point", "fabric.mod.json", "How to see your log message"],
  [("The class", "The template creates a class like this. The names will differ in your project:", """package com.example.mymod;

import net.fabricmc.api.ModInitializer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class MyMod implements ModInitializer {
    public static final String MOD_ID = "mymod";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);

    @Override
    public void onInitialize() {
        LOGGER.info("Hello Fabric world!");
    }
}
""", "Java", "`onInitialize` runs once when the game starts. Put your registration code here."),
   ("fabric.mod.json", "This file tells Fabric about the mod. The `entrypoints` section names the class above under `main`. If you rename the class or package, update the entry point too."),
   ("Run and look for the log", "Run the client and look for `Hello Fabric world!` in the console. You can also check the Mods screen if you installed a mod menu mod."),
   ("What to learn next", "Registering **items** and **blocks** is the next step. The Fabric docs have a page for each, with code that matches your Minecraft version. APIs for registering items changed in recent versions, so copy from the docs for your exact version, not from older videos."),
   ("Version warning", "Class and method names in Minecraft's code are not stable between versions. When something does not compile after an update, read the loader's update notes.")],
  fix=[("Mod does not load", "The entry point in `fabric.mod.json` does not match your class name and package."),
       ("Cannot find symbol", "An import is missing, or you are copying code from a different Minecraft version.")],
  faq=[("Do I need to understand Mixins now?", "No. Mixins change Minecraft's own code and are an advanced topic.")],
  done="Next: [add an item in a mod](/minecraft-modding/add-an-item-to-a-minecraft-mod/).")

MC("set-up-neoforge-mod-development", "Set up NeoForge mod development for Minecraft (Java, IntelliJ, mod generator)", MD, "Beginner", 20,
  "Install the tools, generate a NeoForge project and run the client.",
  ["What to install", "The mod generator", "Run, build and test"],
  [("Install", "NeoForge's documentation for the latest Minecraft version (26.1) requires a **64-bit Java 25 JDK**. Microsoft's OpenJDK 25 builds are officially supported. Check your version with `java -version`. Older Minecraft versions need older Java, so check the docs for yours. **IntelliJ IDEA** or **Eclipse** are the supported IDEs."),
   ("Generate the project", "Use the **NeoForge Mod Generator** on the NeoForged website. Enter your mod name, optional mod id, package name, the Minecraft version and pick a Gradle plugin (**ModDevGradle** or **NeoGradle**). Download the zip, extract it and import it into your IDE."),
   ("First sync", "The first Gradle sync downloads and decompiles Minecraft and NeoForge, and the docs warn it can take up to an hour. Let it finish."),
   ("Settings you will change", "- `gradle.properties`: mod name, `mod_id`, `mod_version`.\n- `build.gradle` and `settings.gradle`: build settings.\n- `src/main/java`: your code."),
   ("Run and build", "- `gradlew runClient` launches the game from `runs/client`.\n- `gradlew runServer` runs a dev server. It stops at first launch until you set `eula=true` in `eula.txt`, and you set `online-mode=false` in `server.properties` so the dev player can join.\n- `gradlew build` produces the mod JAR in `build/libs`.")],
  fix=[("The wrong Java version error", "Set the project and Gradle JDK to the version in the docs."),
       ("Cannot join my dev server", "Set `online-mode=false` in `server.properties` for the dev server.")],
  faq=[("ModDevGradle or NeoGradle?", "Both work. ModDevGradle is the simpler choice for most new mods. Read the docs for the difference.")],
  done="Next: [your first NeoForge mod](/minecraft-modding/first-neoforge-mod/).")

MC("first-neoforge-mod", "Your first NeoForge mod: the @Mod class explained", MD, "Beginner", 12,
  "Read the entry point NeoForge generates and log a message at startup.",
  ["The @Mod class", "How the mod id connects files", "How to test"],
  [("The class", "NeoForge marks the main class with `@Mod` and a mod id. The constructor receives the mod event bus, where you register things. Example shape (names differ in your project and version):", """@Mod(MyMod.MODID)
public class MyMod {
    public static final String MODID = "mymod";
    private static final Logger LOGGER = LogUtils.getLogger();

    public MyMod(IEventBus modEventBus, ModContainer modContainer) {
        modEventBus.addListener(this::commonSetup);
    }

    private void commonSetup(FMLCommonSetupEvent event) {
        LOGGER.info("Hello from {}!", MODID);
    }
}
""", "Java", "This is the style used by recent NeoForge versions. The generator writes the exact class for your version, so start from it instead of this snippet."),
   ("The mod id", "The id in `@Mod`, in `gradle.properties` as `mod_id` and in the mod's metadata file must match. A mismatch is the most common reason a new mod does not load."),
   ("Registries", "NeoForge uses `DeferredRegister` to add items, blocks and other things. You create a register for your mod id, declare entries and attach it to the mod event bus. The exact API depends on your version, so use the NeoForge docs page on registries for your version."),
   ("Test", "Run `gradlew runClient` and look for your log line in the console.")],
  fix=[("Mod not found", "The mod id differs between the annotation and the metadata or `gradle.properties`.")],
  faq=[("What is the event bus?", "A channel where the game announces things like setup and registration. You subscribe with listeners.")],
  done="Next: [add an item](/minecraft-modding/add-an-item-to-a-minecraft-mod/).")

MC("add-an-item-to-a-minecraft-mod", "Add a custom item to a Minecraft mod: the four parts", MD, "Intermediate", 15,
  "The code, model, texture and name every new item needs, on Fabric and NeoForge.",
  ["The four parts of an item", "Where each file goes", "Why version matters"],
  [("The four parts", "Every new item needs four things:\n\n1. **Registration in code** so the game knows the item exists.\n2. **A model** (JSON) that says how it looks.\n3. **A texture** (PNG).\n4. **A name** in the language file (`en_us.json`)."),
   ("File locations", """src/main/resources/assets/mymod/
  lang/en_us.json
  models/item/my_item.json
  textures/item/my_item.png
""", "text", "The model and texture use the same patterns as a [resource pack](/minecraft-modding/resource-pack-textures-and-folder-structure/). In recent versions an item definition file in `assets/<modid>/items/` is also needed. Check the docs for your version."),
   ("The language file", "This gives the item its display name:", """{
  "item.mymod.my_item": "My Item"
}
""", "JSON"),
   ("Registration", "On **Fabric** you register the item in `onInitialize` through the item registry. On **NeoForge** you add it to a `DeferredRegister.Items`. The method signatures changed in recent Minecraft versions (items now need their registry key in their settings), so copy the code from the Fabric or NeoForge docs page for your version and then change only the names."),
   ("Make it appear in a menu", "Add the item to a creative tab so you can pick it up in game. Otherwise use `/give @s mymod:my_item`.")],
  fix=[("The item shows as purple and black", "Model or texture path is wrong."),
       ("The name shows as item.mymod.my_item", "The language file key is wrong or the file is missing.")],
  faq=[("Do items need a recipe?", "No, but a data pack style recipe file in `data/mymod/recipe/` lets players craft it.")],
  done="You can add content. Next: [build and release the mod](/minecraft-modding/build-and-publish-a-minecraft-mod/).")

MC("fix-minecraft-mod-gradle-and-build-errors", "Fix Gradle and build errors in Minecraft mod projects", RF2, "Intermediate", 10,
  "The usual reasons a mod project does not sync, compile or run.",
  ["Java and Gradle problems", "Compile errors after updating", "Run errors"],
  [("Java and Gradle", "- The project JDK must be the version the template needs. In IntelliJ check **Project Structure** and **Gradle JVM**.\n- Delete a corrupt Gradle cache folder only as a last resort.\n- Make sure you are online for the first sync. The downloads are large."),
   ("Compile errors", "- **Cannot find symbol**: an import is missing or you copied code from another Minecraft version.\n- After updating the Minecraft version, class and method names often change. Read the loader's update notes.\n- Make sure the dependencies in `build.gradle` match the game version."),
   ("Run errors", "- Mod id mismatch between code, `gradle.properties` and metadata.\n- A missing texture shows as purple and black. Read the log for the path.\n- Crash reports are in the `crash-reports` folder. Read the first lines, which name the failing class."),
   ("Ask for help", "When you ask on a community Discord, include the loader, Minecraft version, the exact error text and your `build.gradle`.")],
  fix=[], faq=[("Is the first build always slow?", "Yes. After that, builds are much faster.")],
  done="Back to [your first mod](/minecraft-modding/first-fabric-mod/).")

MC("make-a-paper-server-plugin", "Make a Minecraft server plugin with Paper (Java)", SP, "Intermediate", 20,
  "Create a plugin that logs on startup and welcomes players.",
  ["What a plugin is", "The plugin.yml file", "The main class", "Test on a local server"],
  [("What a plugin is", "A plugin is a Java program that runs on a **Paper** server (a fast, widely used server software). Players join with the normal game, so they do not install anything. Plugins use the Paper API and cannot add new client-side content on their own."),
   ("Project", "Create a Gradle or Maven project with the Paper API as a dependency, using the setup steps in the Paper docs. Use the Java version that your Paper version requires."),
   ("plugin.yml", "Put this file in `src/main/resources/`:", """name: MyPlugin
version: 1.0.0
main: com.example.myplugin.MyPlugin
api-version: '1.21'
""", "text", "Set `api-version` to your Minecraft version. Paper also supports a newer `paper-plugin.yml` format, see the docs."),
   ("The class", "Extend `JavaPlugin` and override `onEnable`:", """package com.example.myplugin;

import org.bukkit.plugin.java.JavaPlugin;

public class MyPlugin extends JavaPlugin {
    @Override
    public void onEnable() {
        getLogger().info("MyPlugin enabled");
    }
}
""", "Java"),
   ("Test", "Build the jar, copy it into the server's `plugins` folder, start the server and watch the console for your message.")],
  fix=[("Plugin not loading", "`main` in `plugin.yml` must match the full class name. Check the server log for the exact error.")],
  faq=[("Is a plugin the same as a mod?", "No. A plugin runs only on a server and uses the Paper API. A mod uses a mod loader on the client and server.")],
  done="Next: [events and commands](/minecraft-modding/paper-plugin-events-and-commands/).")

MC("paper-plugin-events-and-commands", "Paper plugin events and commands: welcome message and a /hello command", SP, "Intermediate", 18,
  "Listen for a player joining and add a simple command.",
  ["Listening for events", "Registering a command", "Common mistakes"],
  [("A listener", "Create a class that implements `Listener`. A method marked `@EventHandler` is called when its event happens:", """import net.kyori.adventure.text.Component;
import org.bukkit.event.EventHandler;
import org.bukkit.event.Listener;
import org.bukkit.event.player.PlayerJoinEvent;

public class JoinListener implements Listener {
    @EventHandler
    public void onJoin(PlayerJoinEvent event) {
        event.getPlayer().sendMessage(Component.text("Welcome to the server!"));
    }
}
""", "Java"),
   ("Register it", "In `onEnable`: `getServer().getPluginManager().registerEvents(new JoinListener(), this);`"),
   ("A command", "Declare it in `plugin.yml`, then set its executor in `onEnable`:", """commands:
  hello:
    description: Says hello
    usage: /hello
""", "text", "In Java, `getCommand(\"hello\").setExecutor((sender, command, label, args) -> { sender.sendMessage(\"Hello!\"); return true; });`. Newer Paper versions also offer a Brigadier based command API, so check the docs for your version."),
   ("Common mistakes", "- Forgetting to register the listener.\n- Not declaring the command in `plugin.yml`.\n- Doing slow work (like web requests) on the main server thread.")],
  fix=[("The event never fires", "The listener was not registered, or the method is missing `@EventHandler`.")],
  faq=[("Can I use colors in messages?", "Yes, with the Adventure `Component` API that Paper uses.")],
  done="A working plugin. Next: [package and publish](/minecraft-modding/build-and-publish-a-minecraft-mod/).")

MC("build-and-publish-a-minecraft-mod", "Build and publish a Minecraft mod, data pack or resource pack", RL2, "Beginner", 10,
  "Package your work and share it so players can install it.",
  ["Build the file", "Where to publish", "What to write on the page"],
  [("Build", "- **Mod**: run `gradlew build` and take the JAR from `build/libs` (use the one without `-sources` or `-dev` in its name).\n- **Data pack and resource pack**: zip the folder so `pack.mcmeta` is at the top level of the zip."),
   ("Where to publish", "**Modrinth** and **CurseForge** are the main places for mods, data packs and resource packs, and launchers can install from them. Read each site's rules and make sure your pack or mod is your own work or properly credited."),
   ("The page", "Say which **Minecraft version** and **loader** it supports, what it does, how to install it, and any dependencies. Add screenshots. Credit anyone whose assets you used."),
   ("Versioning", "Give each upload a version number and the game version it was tested on. Keep separate files for different Minecraft versions."),
   ("Licence", "Choose a licence that says what others may do with your work. Respect Minecraft's own usage guidelines when you publish.")],
  fix=[], faq=[("Is there a review process?", "Both big sites review new projects. Follow their content rules to avoid delays.")],
  done="Now keep learning with the [Fabric](/minecraft-modding/set-up-fabric-mod-development/) or [data pack](/minecraft-modding/make-your-first-minecraft-data-pack/) guides.")
