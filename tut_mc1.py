# Minecraft Java modding tutorials, part 1: start here and data packs. Version-sensitive facts are hedged.
S, DP = "Start here", "Data packs"
VN = "Minecraft changes file formats between versions, so check the [Minecraft Wiki pack format page](https://minecraft.wiki/w/Pack_format) for your version."

MC("minecraft-modding-explained", "Minecraft Java modding explained: data packs, resource packs, mods and plugins", S, "Beginner", 8,
  "Four ways to change Minecraft, what each can do and which to learn first.",
  ["The four ways to customise Minecraft", "What each one can and cannot change", "Which one to learn first"],
  [("The four ways", "- **Data packs** change game rules and content with JSON files and commands: recipes, loot, advancements, functions. No programming language needed.\n- **Resource packs** change how the game looks and sounds: textures, models, sounds, text.\n- **Mods** are Java programs loaded by a mod loader such as Fabric or NeoForge. They can change almost anything.\n- **Plugins** are Java programs that run on a server (Paper, Spigot) and change server behaviour. Players join with the normal game."),
   ("What each can do", "- Data packs cannot add new blocks with new behaviour, but they can add recipes, loot tables, structures, advancements, enchantments and command-driven systems.\n- Resource packs cannot change game rules.\n- Mods can add blocks, items, mobs, dimensions and new mechanics, but need Java and the right loader for your game version.\n- Plugins only work on servers and cannot add new client-side content on their own."),
   ("Which to start with", "Start with a [data pack](/minecraft-modding/make-your-first-minecraft-data-pack/) or a [resource pack](/minecraft-modding/make-your-first-resource-pack/). You can finish one in an hour, and you learn the folder and JSON habits that every later step uses. Then move to a [Fabric](/minecraft-modding/set-up-fabric-mod-development/) or [NeoForge](/minecraft-modding/set-up-neoforge-mod-development/) mod when you need new blocks or mechanics."),
   ("Java Edition only", "These tutorials are for **Java Edition**. Bedrock Edition uses different packs (add-ons) and is not covered here."),
   ("Versions", VN)],
  fix=[], faq=[("Do I need to know Java?", "Not for data packs and resource packs. You need Java for mods and plugins.")],
  done="Next: [your first data pack](/minecraft-modding/make-your-first-minecraft-data-pack/).")

MC("make-your-first-minecraft-data-pack", "Make your first Minecraft data pack (step by step)", DP, "Beginner", 15,
  "Create a data pack that runs a command from a function and load it in a world.",
  ["The minimum files a data pack needs", "How to install it in a world", "How to run your first function"],
  [("The folder", "A data pack is a folder (or `.zip`). The only required file is `pack.mcmeta`. Everything else goes in `data/<namespace>/`. Create this structure:", """my_first_pack/
  pack.mcmeta
  data/
    mypack/
      function/
        hello.mcfunction
""", "text", "`mypack` is your **namespace**. Use a short lowercase name so your files never clash with other packs."),
   ("pack.mcmeta", "This file tells the game what the pack is. The version fields change often, see the next tutorial. A recent form looks like this:", """{
  "pack": {
    "description": "My first data pack",
    "min_format": [88, 0],
    "max_format": [88, 0]
  }
}
""", "JSON", "The numbers above are the format of Minecraft 1.21.9. Look up the number for your version on the wiki. Older versions used a single `pack_format` integer instead."),
   ("A function", "Create `hello.mcfunction` and put one command per line, with no leading slash:", """say Hello from my data pack!
give @s minecraft:diamond 1
""", "text"),
   ("Install", "Copy the folder into `.minecraft/saves/<your world>/datapacks/`. Open the world, or type `/reload` if it was already open."),
   ("Run it", "Type `/function mypack:hello`. You should see the chat message and get a diamond. If the pack does not load, check the pack list with `/datapack list`."),
   ("What next", "Learn [mcfunction basics](/minecraft-modding/mcfunction-basics/) and then [run functions every tick](/minecraft-modding/run-functions-on-load-and-tick/).")],
  fix=[("The pack shows as incompatible", "The format numbers in `pack.mcmeta` do not match your version. The pack can still load in many cases, but fix the numbers to be safe."),
       ("Unknown function", "Check the path is `data/mypack/function/hello.mcfunction`. Before 1.21 the folder was named `functions`, now it is `function`.")],
  faq=[("Do I have to use a zip?", "No. A plain folder works while you develop. Zip it when you share it, with `pack.mcmeta` at the top level of the zip.")],
  done="Your first data pack. Check [what goes in the folders](/minecraft-modding/data-pack-folder-structure-reference/) next.")

MC("data-pack-pack-mcmeta-and-pack-format", "Data pack pack.mcmeta and pack_format explained", DP, "Beginner", 7,
  "What the version fields mean and how to find the right numbers for your Minecraft version.",
  ["What pack.mcmeta does", "pack_format vs min_format and max_format", "How to look up your number"],
  [("The file", "`pack.mcmeta` is the only required file in a data pack. It has a `pack` object with a `description` and version information."),
   ("Two styles", "Older versions use one integer:", """{
  "pack": {
    "pack_format": 48,
    "description": "My pack"
  }
}
""", "JSON", "48 was the data pack format of Minecraft 1.21. Newer versions (from 1.21.9 per the wiki) describe supported versions with `min_format` and `max_format`, which can include a minor number:"),
   ("The newer style", "The two fields give the range of game versions the pack supports:", """{
  "pack": {
    "description": "My pack",
    "min_format": [88, 0],
    "max_format": [88, 0]
  }
}
""", "JSON"),
   ("Find your number", VN + " The page has a table of every release and its data pack and resource pack numbers."),
   ("Data pack and resource pack numbers differ", "A data pack and a resource pack have their own format numbers for the same game version. Do not copy one into the other.")],
  fix=[("My pack is marked as made for an older or newer version", "Update the numbers to your version. It often still works, but game changes can break files.")],
  faq=[("Can one pack support several versions?", "Newer formats let you set a range, but file layouts change between versions, so test each one.")],
  done="Back to [your first data pack](/minecraft-modding/make-your-first-minecraft-data-pack/).")

MC("data-pack-folder-structure-reference", "Data pack folder structure reference", DP, "Beginner", 7,
  "What each folder inside data/<namespace> does.",
  ["The folders", "Namespaces", "Singular and plural folder names"],
  [("Namespace folders", "All content lives under `data/<namespace>/`. The `minecraft` namespace holds vanilla content, so files placed there **override** vanilla (for example `data/minecraft/loot_table/blocks/dirt.json`)."),
   ("Common folders", "- `function/`: command lists (`.mcfunction`).\n- `recipe/`: crafting, smelting and other recipes.\n- `loot_table/`: what blocks, mobs and chests drop.\n- `advancement/`: achievements and progress triggers.\n- `tags/`: groups of blocks, items, entities or functions.\n- `predicate/`: reusable conditions.\n- `worldgen/` and `structure/`: world generation content.\n- `enchantment/`: custom enchantments in recent versions."),
   ("Singular names", "Since Minecraft 1.21 the folders are **singular**: `function`, `recipe`, `loot_table`, `advancement`, and tag folders such as `tags/item`. Older versions used plural names such as `functions` and `recipes`. If your pack from an old tutorial does nothing, this is the first thing to check."),
   ("File names", "Use lowercase letters, numbers, underscores and hyphens. Spaces and capital letters are not allowed in resource locations.")],
  fix=[("A file is ignored", "Wrong folder name for your version, or an uppercase letter in the file name.")],
  faq=[("Can I put several namespaces in one pack?", "Yes. Each namespace gets its own folder under `data/`.")],
  done="Next: [mcfunction basics](/minecraft-modding/mcfunction-basics/).")

MC("mcfunction-basics", "mcfunction basics: write your first Minecraft functions", DP, "Beginner", 12,
  "Command files, how to run them and the commands you will use most.",
  ["What a function is", "How to run one", "Useful commands to combine"],
  [("What it is", "A function is a text file of commands, one per line, saved as `data/<namespace>/function/<name>.mcfunction`. Lines starting with `#` are comments. Do not put a `/` at the start of a line."),
   ("Example", "A function that gives a starter kit:", """# starter kit
give @s minecraft:iron_sword 1
give @s minecraft:bread 16
effect give @s minecraft:speed 30 1
tellraw @s {"text":"Good luck!","color":"gold"}
""", "text"),
   ("Run it", "Type `/function mypack:starter`. Run a function from another function with the same command."),
   ("execute", "`execute` changes who runs a command and where. For example, run a command as every player at their position:", """execute as @a at @s run particle minecraft:happy_villager ~ ~1 ~ 0.3 0.3 0.3 0 10
""", "text", "`as` changes the executor, `at` changes the position, `run` runs the command. Selectors such as `@a` (all players) and `@s` (the executor) are the core of most packs."),
   ("Debug", "If a line fails, the game prints which line and why. Run `/reload` after every edit. Test one function at a time.")],
  fix=[("It says unknown or incomplete command", "Check for a leading slash, a typo, or syntax that changed in your version. Use the in-game tab completion to see valid arguments.")],
  faq=[("Do commands change between versions?", "Yes, sometimes. The tab completion in chat always shows the current syntax.")],
  done="Next: [run functions on load and every tick](/minecraft-modding/run-functions-on-load-and-tick/).")

MC("run-functions-on-load-and-tick", "Run a function every tick or on load in a data pack", DP, "Intermediate", 10,
  "Use function tags so the game calls your code automatically.",
  ["The load and tick tags", "A repeating effect", "Performance"],
  [("Function tags", "The game runs every function listed in the `minecraft:load` tag when data packs load and every function in `minecraft:tick` **20 times a second**. Create both tag files in the `minecraft` namespace:", """data/minecraft/tags/function/load.json
{
  "values": ["mypack:load"]
}

data/minecraft/tags/function/tick.json
{
  "values": ["mypack:tick"]
}
""", "text", "These are two separate files. The folder is `tags/function` in recent versions (it was `tags/functions` before 1.21)."),
   ("Use them", "Put one-time setup in `load.mcfunction` and repeated checks in `tick.mcfunction`:", """# tick.mcfunction
execute as @a[nbt={OnGround:1b}] at @s run particle minecraft:cloud ~ ~ ~ 0.2 0 0.2 0 1
""", "text", "Keep tick functions short, since they run every game tick."),
   ("Performance", "A heavy tick function slows the game. Filter with selectors first (`@a[...]`) and avoid scanning every entity in the world each tick."),
   ("Check", "Run `/reload` and watch for the effect. `/datapack list` should show your pack enabled.")],
  fix=[("Load works but tick does not", "Check `tick.json` is in the right folder and lists the correct function id.")],
  faq=[("Can I use a delay?", "Yes, with the `schedule function` command or a scoreboard timer.")],
  done="Next: [scoreboards](/minecraft-modding/scoreboards-in-data-packs/).")

MC("scoreboards-in-data-packs", "Scoreboards in data packs: counters, timers and score checks", DP, "Intermediate", 14,
  "Store numbers on players and use them in conditions.",
  ["Create an objective", "Change and test scores", "A simple timer"],
  [("Objectives", "Create the objective once, in your load function:", """scoreboard objectives add kills dummy
scoreboard objectives add timer dummy
""", "text"),
   ("Change a score", "Set, add and read a score with `scoreboard players`:", """scoreboard players set @s timer 0
scoreboard players add @s timer 1
execute if score @s timer matches 100.. run say Five seconds passed
""", "text", "`100..` means 100 or more. At 20 ticks per second, 100 ticks is 5 seconds."),
   ("Count kills", "An objective of type `minecraft.killed:minecraft.zombie` goes up on its own:", """scoreboard objectives add zombies minecraft.killed:minecraft.zombie
""", "text"),
   ("Display it", "Show it on the sidebar with `scoreboard objectives setdisplay sidebar zombies`.")],
  fix=[("My score stays at 0", "The objective was not created, or you are checking a different player. Use `/scoreboard players list @s` to see values.")],
  faq=[("Do scores persist?", "Yes, they are saved with the world.")],
  done="Next: [custom recipes](/minecraft-modding/custom-crafting-recipes-data-pack/).")

MC("custom-crafting-recipes-data-pack", "Custom crafting recipes with a data pack (JSON examples)", DP, "Beginner", 12,
  "Add shaped, shapeless and smelting recipes.",
  ["Where recipes go", "A shaped recipe", "A shapeless recipe", "What changed between versions"],
  [("Location", "`data/<namespace>/recipe/<name>.json` (folder named `recipes` before 1.21). The file name becomes the recipe id."),
   ("Shaped recipe", "Eight iron ingots around a diamond make a diamond block in this example. The `pattern` rows use the letters from `key`:", """{
  "type": "minecraft:crafting_shaped",
  "category": "misc",
  "pattern": [
    "###",
    "#D#",
    "###"
  ],
  "key": {
    "#": "minecraft:iron_ingot",
    "D": "minecraft:diamond"
  },
  "result": {
    "id": "minecraft:diamond_block",
    "count": 1
  }
}
""", "JSON", "This is the recent format. In versions before 1.21.2 each ingredient was written as an object, for example `{ \"item\": \"minecraft:iron_ingot\" }`, and before 1.20.5 the result used `item` instead of `id`."),
   ("Shapeless recipe", "Order does not matter:", """{
  "type": "minecraft:crafting_shapeless",
  "category": "misc",
  "ingredients": ["minecraft:apple", "minecraft:gold_nugget"],
  "result": { "id": "minecraft:golden_apple", "count": 1 }
}
""", "JSON"),
   ("Smelting", "Furnace recipes use `minecraft:smelting` with `ingredient`, `result`, `experience` and `cookingtime` (in ticks). Check the wiki recipe page for the exact fields in your version."),
   ("Test", "Run `/reload`, then open a crafting table. Use `/recipe give @s *` to unlock all recipes in the recipe book while testing.")],
  fix=[("Recipe does not appear", "Check the JSON with the [JSON formatter](/json-formatter/), the folder name for your version and the ingredient style for your version."),
       ("Game says unknown item", "The id is misspelled. Use the form `minecraft:item_name`.")],
  faq=[("Can I remove a vanilla recipe?", "Place a recipe file with the same id in the `minecraft` namespace to override it. Removing needs a version-specific method, so check the wiki.")],
  done="Next: [loot tables](/minecraft-modding/custom-loot-tables-data-pack/).")

MC("custom-loot-tables-data-pack", "Custom loot tables with a data pack: change block and mob drops", DP, "Intermediate", 14,
  "Override what a block drops, or make loot for chests.",
  ["Where loot tables go", "A block loot table", "Using conditions"],
  [("Location", "`data/<namespace>/loot_table/...` (it was `loot_tables` before 1.21). Vanilla tables live in `data/minecraft/loot_table/`, for example `blocks/dirt.json`, so a file at the same path overrides it."),
   ("A block drop", "Make dirt drop a diamond:", """{
  "type": "minecraft:block",
  "pools": [
    {
      "rolls": 1,
      "entries": [
        { "type": "minecraft:item", "name": "minecraft:diamond" }
      ]
    }
  ]
}
""", "JSON", "Save it as `data/minecraft/loot_table/blocks/dirt.json`. A **pool** is one roll group, **rolls** is how many times it rolls and **entries** are the possible items."),
   ("Multiple items", "Add more entries with `weight` to make some more likely. Add `conditions` to require a tool, enchantment or random chance. The wiki loot table page lists all functions and conditions for your version."),
   ("Test", "`/reload` and break the block. Use `/loot give @s loot mypack:my_table` to test a loot table without breaking anything.")],
  fix=[("The vanilla drop did not change", "The file path must match exactly: `loot_table/blocks/dirt.json`. Check the folder is singular in your version.")],
  faq=[("Can I replace mob drops?", "Yes, mobs use `loot_table/entities/<mob>.json`.")],
  done="Next: [advancements](/minecraft-modding/custom-advancements-data-pack/).")

MC("custom-advancements-data-pack", "Custom advancements with a data pack", DP, "Intermediate", 14,
  "Make an advancement that triggers when a player gets an item, and run a function as a reward.",
  ["What an advancement has", "A full example", "Rewards"],
  [("The parts", "An advancement has a `display` (icon, title, description, frame), `criteria` (what must happen) and optionally `rewards`. The file goes in `data/<namespace>/advancement/<name>.json` (folder `advancements` before 1.21)."),
   ("Example", "This one is granted when a player has a diamond:", """{
  "display": {
    "icon": { "id": "minecraft:diamond" },
    "title": "Shiny!",
    "description": "Pick up a diamond",
    "frame": "task",
    "show_toast": true,
    "announce_to_chat": true
  },
  "criteria": {
    "got_diamond": {
      "trigger": "minecraft:inventory_changed",
      "conditions": {
        "items": [ { "items": "minecraft:diamond" } ]
      }
    }
  },
  "rewards": {
    "function": "mypack:reward"
  }
}
""", "JSON", "The icon used `item` instead of `id` before 1.20.5. The item condition format also changed across versions, so check the wiki advancement page for yours."),
   ("The reward", "Make `function/reward.mcfunction` with the commands to run, such as `give @s minecraft:cake`."),
   ("Test", "Run `/reload`. To grant it for testing use `/advancement grant @s only mypack:shiny` and to reset it `/advancement revoke @s everything`.")],
  fix=[("It never triggers", "The condition is wrong for your version. Try the simpler trigger `minecraft:tick` to confirm the file loads, then rebuild the condition.")],
  faq=[("Can advancements have parents?", "Yes, set `parent` to another advancement id to build a tree.")],
  done="Next: [tags](/minecraft-modding/data-pack-tags/).")

MC("data-pack-tags", "Data pack tags: group blocks, items and functions", DP, "Intermediate", 8,
  "Make your own tag and use it in commands, recipes and loot conditions.",
  ["What a tag is", "A custom item tag", "How to use it"],
  [("What it is", "A **tag** is a named list of blocks, items, entities or functions. Vanilla uses them everywhere, for example for logs, wool and swords."),
   ("Make a tag", "`data/mypack/tags/item/shiny.json` (the folder is singular, `item`, in recent versions):", """{
  "values": [
    "minecraft:diamond",
    "minecraft:emerald",
    "minecraft:gold_ingot"
  ]
}
""", "JSON"),
   ("Use it", "In commands refer to it with a `#`, for example `execute if items entity @s weapon.mainhand #mypack:shiny run say Shiny!`. In recipes an ingredient can be a tag, written as `#mypack:shiny`. Check the wiki for the form your version expects."),
   ("Extend a vanilla tag", "Put a file at the same path in the `minecraft` namespace and set `\"replace\": false` to add your values to the vanilla tag instead of replacing it.")],
  fix=[("My tag is empty in game", "A typo in one id can stop the whole tag. Validate it and check each id.")],
  faq=[("Can a tag contain another tag?", "Yes, write the other tag with a leading `#` in `values`.")],
  done="Next: [fix a data pack that is not working](/minecraft-modding/fix-minecraft-data-pack-not-working/).")

MC("fix-minecraft-data-pack-not-working", "Minecraft data pack not working: 10 things to check", DP, "Beginner", 8,
  "A checklist that finds most data pack problems.",
  ["The checks, in order"],
  [("Is it loaded?", "- Run `/datapack list`. Your pack should be listed as enabled.\n- `pack.mcmeta` must be in the top folder of the pack, not inside a sub-folder. A zip often contains an extra folder level by mistake."),
   ("Is the version right?", "- Check the numbers in `pack.mcmeta`.\n- Folder names became singular in 1.21 (`function`, `recipe`, `loot_table`, `advancement`).\n- Recipe and advancement JSON formats changed across 1.20.5, 1.21 and 1.21.2."),
   ("Is the JSON valid?", "- A trailing comma or a missing bracket breaks the file. Paste it into the [JSON formatter](/json-formatter/).\n- Resource locations must be lowercase."),
   ("Did it reload?", "- Run `/reload` after every change.\n- Some changes (such as world generation) need a new world."),
   ("Read the log", "The game log (`logs/latest.log`) names the file and the line that failed to load.")],
  fix=[], faq=[("Where is the log?", "In `.minecraft/logs/latest.log`. The launcher also has an option to open it.")],
  done="Back to [your first data pack](/minecraft-modding/make-your-first-minecraft-data-pack/).")
